"""PV mode: propose, then verify. One Qwen process does everything (no Kev, no DeBERTa, no reloads).

  1. MiniLM groups the requirements by topic (doc_llm.topic_groups: at most 16 per group, border overlap).
  2. BRIEF     Qwen writes 2-3 sentences on what the system is, plus key terms (context for every later prompt).
  3. PROPOSE   Qwen reads each group K times (1 greedy + K-1 sampled) and lists every pair that COULD conflict
               (high recall; doubtful cases included). Near-identical sentences (word similarity >= 0.6) are
               added as candidates too, since a requirement written twice with one change is common.
  4. VERIFY    every candidate pair, asked in both orders: Qwen must first try to describe ONE system behaviour
               that satisfies both. Only if it finds none is it a conflict. This targets the most common false
               alarm: compatible options ("place ships horizontally" vs "vertically").
  5. The text rules (text_rules.pair_rules: operator/modality flip, only-list, duplicates, opposite conditions,
     both-forbid, narrower copy) run on the candidates (no model).
Every raw answer is saved, so report_pv.py can apply different decision rules without asking Qwen again.
Output: runs/<dataset>/pv.json
Usage:  python pipeline/propose_verify.py promise-p10 [K]      (nothing else may hold the GPU memory)
"""
import json
import os
import re
import sys
import time
from itertools import combinations

from alice import VARIANT, word_similarity
from candidates import sentence_vectors
from common import QWEN, dataset_arg, limit_mlx_memory, load, out_dir, pair_key, save
from doc_llm import topic_groups
from rule_candidates import rule_pairs
from text_rules import pair_rules

BATCH = 6
ONE_GROUP = 40           # documents up to this size are read as one group (Qwen handles 40 short lines)
GROUP = 24               # larger documents: topic groups of at most this many requirements
TEMP = 0.7

BRIEF = """Here are the requirements of one software system.
In 2-3 sentences, say what the system is, who uses it and its main objects. Then list up to 8 key terms that
mean the same or include each other (for example "chat messages: text chat and voice chat").
Plain text, at most 120 words.

{listing}"""

PROPOSE = """Context: {brief}

Below is a numbered list of related requirements from this system.
List every pair that COULD conflict, including doubtful cases:
- one forbids or prevents what the other demands or allows
- different values, states or actions for the same thing in the same situation
- "only", "always", "anywhere", "at any time", "each", "every" versus an exception or an extra case
- a limit versus a rule that goes beyond it (for example "one per turn" versus "another one after a hit")
Reply with JSON only: [{{"a": 1, "b": 4, "clash": "what one demands vs what the other forbids"}}], or [].

{listing}"""

VERIFY = """Context: {brief}

R1: {a}
R2: {b}

Read R1 and R2 literally, the way a tester checks them. Can one system pass a literal test of R1 AND a literal
test of R2?
A witness is ONE system behaviour that passes both tests exactly as written. NOT allowed in a witness: inventing
exceptions, user groups, modes, copies or storage the text does not mention; reinterpreting a word; obeying a
requirement only partly or "in spirit".
Allowed: offering both options when neither says "only"; a stricter limit that also meets the other; situations the
text itself keeps apart (different conditions that cannot happen at the same time).
If there is no such witness, it is a conflict. If R1 and R2 are about different subjects, it is never a conflict.
Examples (from other systems):
- "Passwords must have at least 8 characters" / "Passwords must have at least 12 characters": witness = require
  12 or more characters, which passes both. No conflict (one is stricter).
- "Logs must be kept for at least 7 days" / "Logs are deleted after 30 days": witness = keep logs 30 days, then
  delete. No conflict.
- "The report page loads within 3 seconds" / "Users can export reports as PDF": different subjects. No conflict.
- "Uploaded files are stored unencrypted for speed" / "All stored files must be encrypted": no witness, an upload
  cannot be both unencrypted and encrypted when stored. Conflict.
- "Only managers may approve refunds" / "Support agents approve refunds under 20 EUR": no witness, the agents'
  approvals break "only managers". Conflict.
Reply with JSON only:
{{"same_subject": true/false, "witness": "a behaviour that satisfies both, or null",
  "conflict": true/false, "why": "one short sentence"}}"""


# Variant with the guardrails of the four-view detector (github.com/a0707komi-tech/four-view-requirement-conflict-
# detection, prompts/_shared_core.txt): no loopholes from assumed splits, divergent prescriptions count.
VERIFY_V2 = """Context: {brief}

R1: {a}
R2: {b}

Read R1 and R2 literally, the way a tester checks them. Do they conflict?
First check: are they about the same thing (the same capability, data item, state, limit or situation)? If they are
about different subjects, it is never a conflict.
If they are about the same thing, they CONFLICT when any of these holds:
- impossible together: no single system can pass a literal test of both;
- inconsistent: they prescribe different things for the same thing, e.g. different values, limits, frequencies,
  states or actors ("only X" vs Y doing it), even if you could imagine a design that somehow reconciles them;
- interference: obeying one would block or undermine the other in the same situation.
They do NOT conflict when one behaviour passes both exactly as written: offering both options when neither says
"only"; a stricter limit that also meets the other; situations the TEXT itself keeps apart (different conditions
that cannot happen at the same time).
Guardrails: never resolve a pair by assuming a split the text does not state (different components, modes, user
groups, times, copies or scopes). Do not rewrite bounds, negations or modal words. Do not call it a conflict only
because one requirement is badly worded.
Examples (from other systems):
- "Passwords must have at least 8 characters" / "Passwords must have at least 12 characters": 12 or more passes
  both. No conflict (one is stricter).
- "Logs must be kept for at least 7 days" / "Logs are deleted after 30 days": keep 30 days, then delete. No conflict.
- "The report page loads within 3 seconds" / "Users can export reports as PDF": different subjects. No conflict.
- "Backups run every night" / "Backups run once a week": different frequencies for the same backups. Conflict.
- "Only managers may approve refunds" / "Support agents approve refunds under 20 EUR": the agents' approvals break
  "only managers". Conflict (do not assume the agents are managers).
Reply with JSON only:
{{"same_subject": true/false, "witness": "a behaviour that satisfies both as written, or null",
  "conflict": true/false, "why": "one short sentence"}}"""


MARK = re.compile(r"\b(only|never|not|no|none|prevent|prevents|forbid|forbidden|cannot|can't|except|unless|"
                  r"stop|stops|disallow|deny|denied|exclusively|restricted|prohibit|prohibited|without)\b", re.I)
FREQ = re.compile(r"\b(daily|weekly|monthly|yearly|annually|hourly|every \w+|once (?:a|per|every) \w+|"
                  r"\d+(?:\.\d+)?\s*(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?|times|%|percent)?)\b", re.I)


# wider "restriction" rule: tested on dev (uav, small, promise-p2, broker) and rejected: +1 real conflict for
# 4 false alarms. RESTRICT_K = 0 switches it off; 4 / 0.45 is the tested setting.
RESTRICT_K, RESTRICT_SIM = 0, 0.45


def neighbour_pairs(reqs, vectors, k=2):
    """Extra candidates (no model call): each requirement's k most similar requirements (MiniLM), when one of the
    two has a restriction word (only, never, prevent, ...) or the two state different frequencies or numbers.
    Catches pairs Qwen did not list or that fell into different topic groups. Chosen on the dev files (uav, small,
    promise-p2, broker): real conflicts among the candidates 46/51 -> 49/51, for about 0.2 extra pairs per
    requirement.
    Plus a wider "restriction" rule: exactly one of the two has a restriction word, one is among the other's
    RESTRICT_K most similar, cosine >= RESTRICT_SIM ("Only the seller agent shall mark it sold" vs "the system
    marks it sold automatically")."""
    sims = (vectors @ vectors.T).clone()
    sims.fill_diagonal_(-1)
    freq = [{m.group(0).lower() for m in FREQ.finditer(r["text"])} for r in reqs]
    marked = [bool(MARK.search(r["text"])) for r in reqs]
    out = set()
    for i in range(len(reqs)):
        for j in sims[i].topk(min(k, len(reqs) - 1)).indices.tolist():
            if marked[i] or marked[j] or (freq[i] and freq[j] and freq[i] != freq[j]):
                out.add(pair_key(reqs[i]["id"], reqs[j]["id"]))
        for j in (sims[i].topk(min(RESTRICT_K, len(reqs) - 1)).indices.tolist() if RESTRICT_K else []):
            if marked[i] != marked[j] and sims[i, j] >= RESTRICT_SIM:
                out.add(pair_key(reqs[i]["id"], reqs[j]["id"]))
    return out


def objects(text):
    """Every {...} JSON object in an answer, read one by one (Qwen sometimes breaks the list around them)."""
    out = []
    for m in re.finditer(r"\{[^{}]*\}", text.split("</think>")[-1]):
        try:
            out.append(json.loads(m.group(0)))
        except json.JSONDecodeError:
            pass
    return out


def verdict(text):
    for o in objects(text):
        if "conflict" in o:
            witness = o.get("witness")
            if isinstance(witness, str) and witness.strip().lower() in ("", "null", "none", "n/a"):
                witness = None
            return {"conflict": o.get("conflict") is True, "witness": witness,
                    "same_subject": o.get("same_subject") is not False, "why": str(o.get("why", ""))[:200]}
    return None


def main():
    ds = dataset_arg()
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 3       # readings per topic group
    run = out_dir(ds)
    reqs = load(run / "requirements.json")
    text = {r["id"]: r["text"] for r in reqs}
    timing = {}
    t0 = time.time()
    vectors = sentence_vectors([r["text"] for r in reqs])
    groups = [list(range(len(reqs)))] if len(reqs) <= ONE_GROUP else topic_groups(vectors, GROUP)
    timing["groups"] = round(time.time() - t0, 1)
    print(f"pv: {len(reqs)} requirements in {len(groups)} topic groups {sorted(len(g) for g in groups)}", flush=True)

    import mlx.core as mx
    from mlx_lm import batch_generate, load as load_model
    from mlx_lm.sample_utils import make_sampler
    limit_mlx_memory(8.0)
    mx.random.seed(0)
    t = time.time()
    model, tok = load_model(QWEN)
    timing["load"] = round(time.time() - t, 1)

    def enc(prompt):
        return tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                       tokenize=True, enable_thinking=False)

    def run_batches(prompts, max_tokens, temp=0.0):
        outs = []
        for i in range(0, len(prompts), BATCH):
            outs += batch_generate(model, tok, [enc(p) for p in prompts[i:i + BATCH]], max_tokens=max_tokens,
                                   sampler=make_sampler(temp=temp)).texts
        return outs

    # 2. brief
    t = time.time()
    listing = "\n".join(f"- {r['text']}" for r in reqs)
    brief = run_batches([BRIEF.format(listing=listing)], 220)[0].split("</think>")[-1].strip()
    timing["brief"] = round(time.time() - t, 1)
    print(f"pv: brief ({timing['brief']}s): {brief[:160]}...", flush=True)

    # 3. propose: each group K times (sample 0 greedy, the others sampled)
    t = time.time()
    prompts, owners = [], []
    for g in groups:
        listing = "\n".join(f"{n}: {text[reqs[i]['id']]}" for n, i in enumerate(g, start=1))
        for s in range(K):
            prompts.append(PROPOSE.format(brief=brief, listing=listing))
            owners.append((g, s))
    outs = run_batches([p for p, (_, s) in zip(prompts, owners) if s == 0], 600)
    if K > 1:
        outs_s = run_batches([p for p, (_, s) in zip(prompts, owners) if s > 0], 600, TEMP)
    proposed = {}            # pair -> {"samples": [..], "clash": first reason}
    it0, its = iter(outs), iter(outs_s if K > 1 else [])
    for g, s in owners:
        out = next(it0) if s == 0 else next(its)
        for o in objects(out):
            try:
                a, b = int(o["a"]), int(o["b"])
            except (KeyError, TypeError, ValueError):
                continue
            if 1 <= a <= len(g) and 1 <= b <= len(g) and a != b:
                k = pair_key(reqs[g[a - 1]]["id"], reqs[g[b - 1]]["id"])
                p = proposed.setdefault(k, {"samples": set(), "clash": str(o.get("clash", ""))[:200]})
                p["samples"].add(s)
    timing["propose"] = round(time.time() - t, 1)
    variants = {pair_key(x["id"], y["id"]) for x, y in combinations(reqs, 2)
                if word_similarity(x["text"], y["text"]) >= VARIANT}
    neighbours = neighbour_pairs(reqs, vectors)
    rule = rule_pairs(reqs)                          # "only X" vs another actor, different numbers for the same thing
    cands = sorted(set(proposed) | variants | neighbours | set(rule))
    print(f"pv: proposed {len(proposed)} pairs in {timing['propose']}s, + {len(variants - set(proposed))} "
          f"near-identical -> {len(cands)} to verify", flush=True)

    # 4. verify, both orders
    t = time.time()
    vp = [VERIFY.format(brief=brief, a=text[a], b=text[b]) for a, b in cands] + \
         [VERIFY.format(brief=brief, a=text[b], b=text[a]) for a, b in cands]
    vouts = run_batches(vp, 220) if os.environ.get("PV_VERIFY", "1") == "1" else [""] * len(vp)   # 0: propose only
    timing["verify"] = round(time.time() - t, 1)

    # 5. text rules + save everything
    results = []
    for n, (a, b) in enumerate(cands):
        rules = pair_rules(text[a], text[b])
        p = proposed.get((a, b))
        results.append({"a": a, "b": b, "proposed_in": sorted(p["samples"]) if p else [],
                        "neighbour": (a, b) in neighbours, "rule": rule.get((a, b)),
                        "clash": p["clash"] if p else None, "variant": (a, b) in variants, "rules": rules,
                        "verify_ab": verdict(vouts[n]), "verify_ba": verdict(vouts[n + len(cands)]),
                        "raw_ab": vouts[n][-400:], "raw_ba": vouts[n + len(cands)][-400:]})
    timing["total_model"] = round(time.time() - t0, 1)
    save(run / "pv.json", {"model": "Qwen3.5-9B", "K": K, "temp": TEMP, "brief": brief, "timing": timing,
                           "groups": [[reqs[i]["id"] for i in g] for g in groups], "results": results})
    yes = sum(bool(r["verify_ab"] and r["verify_ab"]["conflict"] and r["verify_ba"] and r["verify_ba"]["conflict"])
              for r in results)
    print(f"pv: verified {len(cands)} pairs in {timing['verify']}s; {yes} conflict in both orders | {timing}")


if __name__ == "__main__":
    main()
