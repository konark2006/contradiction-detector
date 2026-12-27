"""Step 1 of the latest pipeline: Qwen reads the requirements and proposes pairs that could conflict.

  1. Topic groups   MiniLM (a small sentence model) puts requirements about the same topic together.
                    Documents of up to 40 requirements are read as one group.
  2. Brief          Qwen writes 2-3 sentences on what the system is (context for every later question).
  3. Propose        Qwen reads each group K times (once carefully, K-1 times with some randomness) and lists every
                    pair that COULD conflict. More readings catch more pairs.
  4. More pairs     added without a model: near-identical sentences, each requirement's 2 most similar neighbours
                    (when one has "only / never / not ..." or they give different numbers), and the rule candidates
                    (rule_candidates.py).
  5. Verify         (only when Qwen is also the verifier) each pair in both orders with the VERIFY question.
                    In the latest pipeline PV_VERIFY=0 is set and gpt-oss verifies instead (tools/reverify.py).
  6. Text rules     (text_rules.pair_rules) run on every candidate.
Every raw answer is saved, so the report can apply different decision rules without asking Qwen again.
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

BATCH = 6                # prompts Qwen answers at the same time
ONE_GROUP = 40           # documents up to this size are read as one group (Qwen handles 40 short lines)
GROUP = 24               # larger documents: topic groups of at most this many requirements
TEMP = 0.7               # randomness of the extra readings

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


def neighbour_pairs(reqs, vectors, k=2):
    """Extra candidates (no model): each requirement with its k most similar requirements (MiniLM), when one of
    the two has a restriction word (only, never, prevent, ...) or the two give different numbers or frequencies.
    This catches pairs Qwen did not list or that fell into different topic groups.
    Chosen on the dev files: real conflicts among the candidates 46/51 -> 49/51, for ~0.2 extra pairs per requirement.
    (A wider rule, "exactly one has a restriction word and they are similar", was tested and rejected: +1 real
    conflict for 4 false alarms.)"""
    similarity = (vectors @ vectors.T).clone()
    similarity.fill_diagonal_(-1)                                  # a requirement is not its own neighbour
    numbers = [{m.group(0).lower() for m in FREQ.finditer(r["text"])} for r in reqs]
    restricted = [bool(MARK.search(r["text"])) for r in reqs]
    found = set()
    for i in range(len(reqs)):
        closest = similarity[i].topk(min(k, len(reqs) - 1)).indices.tolist()
        for j in closest:
            different_numbers = numbers[i] and numbers[j] and numbers[i] != numbers[j]
            if restricted[i] or restricted[j] or different_numbers:
                found.add(pair_key(reqs[i]["id"], reqs[j]["id"]))
    return found


def objects(text):
    """Every {...} JSON object in a model answer, read one by one (Qwen sometimes breaks the list around them).
    Anything before </think> (the model's thinking) is ignored."""
    found = []
    answer = text.split("</think>")[-1]
    for match in re.finditer(r"\{[^{}]*\}", answer):
        try:
            found.append(json.loads(match.group(0)))
        except json.JSONDecodeError:
            pass
    return found


def verdict(text):
    """Read a verifier answer: {"conflict", "witness", "same_subject", "why"}, or None if there is no answer."""
    for obj in objects(text):
        if "conflict" not in obj:
            continue
        witness = obj.get("witness")
        if isinstance(witness, str) and witness.strip().lower() in ("", "null", "none", "n/a"):
            witness = None
        return {"conflict": obj.get("conflict") is True,
                "witness": witness,
                "same_subject": obj.get("same_subject") is not False,
                "why": str(obj.get("why", ""))[:200]}
    return None


class Qwen:
    """Qwen3.5-9B on the Mac GPU (MLX). ask(prompts) answers a list of prompts, BATCH at a time."""

    def __init__(self):
        import mlx.core as mx
        from mlx_lm import load as load_model
        limit_mlx_memory(8.0)
        mx.random.seed(0)
        self.model, self.tokenizer = load_model(QWEN)

    def ask(self, prompts, max_tokens, temp=0.0):
        from mlx_lm import batch_generate
        from mlx_lm.sample_utils import make_sampler
        answers = []
        for i in range(0, len(prompts), BATCH):
            batch = [self.encode(p) for p in prompts[i:i + BATCH]]
            answers += batch_generate(self.model, self.tokenizer, batch, max_tokens=max_tokens,
                                      sampler=make_sampler(temp=temp)).texts
        return answers

    def encode(self, prompt):
        return self.tokenizer.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                                  tokenize=True, enable_thinking=False)


def numbered_listing(reqs, group):
    """The requirements of one group as a numbered list: "1: The system shall ..." """
    return "\n".join(f"{n}: {reqs[i]['text']}" for n, i in enumerate(group, start=1))


def propose(qwen, reqs, groups, brief, K):
    """Qwen reads every group K times. Returns {(id_a, id_b): {"samples": {reading numbers}, "clash": reason}}."""
    jobs = []                                 # (group, reading number, prompt)
    for group in groups:
        prompt = PROPOSE.format(brief=brief, listing=numbered_listing(reqs, group))
        for reading in range(K):
            jobs.append((group, reading, prompt))
    careful = qwen.ask([p for g, s, p in jobs if s == 0], 600)               # reading 0: no randomness
    random_readings = qwen.ask([p for g, s, p in jobs if s > 0], 600, TEMP) if K > 1 else []
    careful, random_readings = iter(careful), iter(random_readings)

    proposed = {}
    for group, reading, _ in jobs:
        answer = next(careful) if reading == 0 else next(random_readings)
        for obj in objects(answer):
            try:
                a, b = int(obj["a"]), int(obj["b"])
            except (KeyError, TypeError, ValueError):
                continue
            if 1 <= a <= len(group) and 1 <= b <= len(group) and a != b:
                key = pair_key(reqs[group[a - 1]]["id"], reqs[group[b - 1]]["id"])
                if key not in proposed:
                    proposed[key] = {"samples": set(), "clash": str(obj.get("clash", ""))[:200]}
                proposed[key]["samples"].add(reading)
    return proposed


def main():
    ds = dataset_arg()
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 3       # readings per topic group
    run = out_dir(ds)
    reqs = load(run / "requirements.json")
    text = {r["id"]: r["text"] for r in reqs}
    timing = {}
    t_start = time.time()

    # 1. topic groups
    vectors = sentence_vectors([r["text"] for r in reqs])
    if len(reqs) <= ONE_GROUP:
        groups = [list(range(len(reqs)))]
    else:
        groups = topic_groups(vectors, GROUP)
    timing["groups"] = round(time.time() - t_start, 1)
    print(f"pv: {len(reqs)} requirements in {len(groups)} topic groups {sorted(len(g) for g in groups)}", flush=True)

    t = time.time()
    qwen = Qwen()
    timing["load"] = round(time.time() - t, 1)

    # 2. brief
    t = time.time()
    listing = "\n".join(f"- {r['text']}" for r in reqs)
    brief = qwen.ask([BRIEF.format(listing=listing)], 220)[0].split("</think>")[-1].strip()
    timing["brief"] = round(time.time() - t, 1)
    print(f"pv: brief ({timing['brief']}s): {brief[:160]}...", flush=True)

    # 3. propose
    t = time.time()
    proposed = propose(qwen, reqs, groups, brief, K)
    timing["propose"] = round(time.time() - t, 1)

    # 4. more pairs without a model
    variants = set()
    for x, y in combinations(reqs, 2):
        if word_similarity(x["text"], y["text"]) >= VARIANT:
            variants.add(pair_key(x["id"], y["id"]))
    neighbours = neighbour_pairs(reqs, vectors)
    rule = rule_pairs(reqs)
    candidates = sorted(set(proposed) | variants | neighbours | set(rule))
    print(f"pv: proposed {len(proposed)} pairs in {timing['propose']}s, + {len(variants - set(proposed))} "
          f"near-identical -> {len(candidates)} to verify", flush=True)

    # 5. verify in both orders (skipped with PV_VERIFY=0: gpt-oss verifies later)
    t = time.time()
    if os.environ.get("PV_VERIFY", "1") == "1":
        prompts = [VERIFY.format(brief=brief, a=text[a], b=text[b]) for a, b in candidates]
        prompts += [VERIFY.format(brief=brief, a=text[b], b=text[a]) for a, b in candidates]
        answers = qwen.ask(prompts, 220)
    else:
        answers = [""] * (2 * len(candidates))
    timing["verify"] = round(time.time() - t, 1)

    # 6. text rules + save everything
    results = []
    for n, (a, b) in enumerate(candidates):
        answer_ab, answer_ba = answers[n], answers[n + len(candidates)]
        p = proposed.get((a, b))
        results.append({"a": a, "b": b,
                        "proposed_in": sorted(p["samples"]) if p else [],
                        "neighbour": (a, b) in neighbours,
                        "rule": rule.get((a, b)),
                        "clash": p["clash"] if p else None,
                        "variant": (a, b) in variants,
                        "rules": pair_rules(text[a], text[b]),
                        "verify_ab": verdict(answer_ab), "verify_ba": verdict(answer_ba),
                        "raw_ab": answer_ab[-400:], "raw_ba": answer_ba[-400:]})
    timing["total_model"] = round(time.time() - t_start, 1)
    save(run / "pv.json", {"model": "Qwen3.5-9B", "K": K, "temp": TEMP, "brief": brief, "timing": timing,
                           "groups": [[reqs[i]["id"] for i in g] for g in groups], "results": results})
    both = sum(bool(r["verify_ab"] and r["verify_ab"]["conflict"] and r["verify_ba"] and r["verify_ba"]["conflict"])
               for r in results)
    print(f"pv: verified {len(candidates)} pairs in {timing['verify']}s; {both} conflict in both orders | {timing}")


if __name__ == "__main__":
    main()
