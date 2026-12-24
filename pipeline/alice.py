"""Step 7, Judge 1: our ALICE check. Kev answers small questions inspired by Gärtner's ALICE method for every
pair that could be a contradiction, and a score decides.

Gärtner (TU Berlin PhD thesis, 2024) splits "is this a contradiction?" into small questions. Here Kev answers
them as probabilities. All questions go in ONE Kev request per pair, asked in both orders and averaged.

Which pairs are checked (everything else stays "no contradiction"):
  - pairs the router marked as contradiction or sent to Qwen   (the neural branch)
  - pairs a Prolog rule flagged                                (the logic branch)
  - pairs Qwen found when reading whole topic groups (doc_llm.py, if it ran)   (the topic-group branch)
  - "variants": two sentences that are mostly the same words  (word similarity >= 0.6); a requirement written
    twice with one detail changed is the most common contradiction in real specifications.

The score, per pair:
  same      P(both are about the same thing)                                       ALICE Q1
  clash     P(demands opposite) + P(demands different) + P(one narrower)           ALICE Q3 + Q4 + Q2
  copy      P(one is a copy of the other with one detail changed)                  (Markup AI: one-word flips)
  score = same * max(clash, copy)          report.py: >= 0.40 contradiction, 0.25 - 0.40 "worth a look"
Type (as in ALICE): kind = contradictory (opposite) / contrary (different) / subaltern (narrower);
situation = simplex (no condition) / idem (same situation) / alius (different situations that can co-occur).
Conditions are found by grammar (if/when/while/unless...), as Gärtner did. The "when" answer only names the
situation and is not part of the score (leaving it out scored better).
Output: runs/<dataset>/alice.json  (answers are reused when the step runs again on the same dataset)
Usage:  python pipeline/alice.py uav      (Kev server running; router.py and prolog_check.py first)
"""
import difflib
import re
import time
from concurrent.futures import ThreadPoolExecutor

import httpx

from common import KEV_URL, dataset_arg, load, out_dir, pair_key, save, texts

PARALLEL = 4
VARIANT = 0.6                 # word similarity from which two sentences count as versions of the same requirement
QUESTION_VERSION = 2          # change when QUESTIONS change, so saved answers are not reused
QUESTIONS = {
    "same": {"type": "noul",
             "instructions": "Do requirement A and requirement B set rules for the same thing (the same "
                             "component, data, feature, user action or process), even if they demand different "
                             "details for it?",
             "criteria": {"true": "yes, both are about the same thing",
                          "false": "no, they are about different things"}},
    "demand": {"type": "choice",
               "instructions": "Compare what requirement A demands with what requirement B demands.",
               "criteria": {
                   "opposite": "one requires or allows something that the other forbids, does not allow or "
                               "excludes (for example: must be encrypted vs must not be encrypted; anyone may "
                               "edit vs only admins may edit)",
                   "different": "they demand different values, amounts, methods, scopes or behaviour for the same "
                                "thing, so a system cannot follow both exactly (for example: daily vs weekly; all "
                                "users vs some users; with a PIN vs without a PIN)",
                   "narrower": "one is the same demand with an extra condition, a stricter limit or a smaller "
                               "scope than the other",
                   "compatible": "they demand the same thing, or separate things that can both be done (for "
                                 "example: export to PDF, and also export to CSV)"}},
    "copy": {"type": "noul",
             "instructions": "Is one of them a copy of the other with one detail changed (a word, number, scope, "
                             "condition or 'only')?",
             "criteria": {"true": "yes, the same requirement written twice with one detail changed",
                          "false": "no, they are different requirements"}},
    "when": {"type": "choice",
             "instructions": "In which situations do requirement A and requirement B apply?",
             "criteria": {
                 "same": "both always apply, or both apply in the same situation",
                 "overlapping": "they apply in different situations that can happen at the same time",
                 "separate": "they apply in different situations that can never happen at the same time"}},
}
# ALICE Q5 "is there a condition?", by grammar. Time phrases ("after 90 days") are not conditions.
CONDITION = re.compile(r"\b(if|when|whenever|while|unless|as soon as|in case|provided that|in the event)\b", re.I)


def word_similarity(a, b):
    words = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    return difflib.SequenceMatcher(None, words(a), words(b)).ratio()


def ask(client, a, b):
    body = {"state": f"Requirement A: {a}\nRequirement B: {b}", "model": "kev-latest", "questions": QUESTIONS}
    r = client.post(KEV_URL, json=body, timeout=300)
    r.raise_for_status()
    ans = r.json()["answers"]
    return {q: ans[q]["noul"] if QUESTIONS[q]["type"] == "noul" else ans[q]["probabilities"] for q in QUESTIONS}


def average(x, y):
    """Average the answers of the two orders (a probability, or a dict of option probabilities)."""
    return {q: (x[q] + y[q]) / 2 if isinstance(x[q], float) else {k: (x[q][k] + y[q][k]) / 2 for k in x[q]}
            for q in x}


def tree(ans, conditional):
    """-> (score, kind, situation). conditional: at least one sentence has a condition clause."""
    d, w = ans["demand"], ans["when"]
    score = ans["same"] * max(d["opposite"] + d["different"] + d["narrower"], ans["copy"])
    kinds = {"contradictory": d["opposite"], "contrary": d["different"], "subaltern": d["narrower"]}
    if not conditional:
        situation = "simplex"
    else:
        situation = "alius" if w["overlapping"] > w["same"] else "idem"
    return round(score, 4), max(kinds, key=kinds.get), situation


def pairs_to_check(run, text):
    """{pair: why it is checked}"""
    why = {}
    for d in load(run / "route.json")["decisions"]:
        if d["decision"] != "fine":
            why.setdefault(pair_key(d["a"], d["b"]), []).append(f"router: {d['decision']}")
    prolog = run / "prolog.json"
    for c in (load(prolog)["conflicts"] if prolog.exists() else []):
        why.setdefault(pair_key(c["a"], c["b"]), []).append("prolog")
    groups = run / "doc_llm.json"
    for p in (load(groups)["pairs"] if groups.exists() else []):
        why.setdefault(pair_key(p["a"], p["b"]), []).append("topic group")
    for p in load(run / "candidates.json"):
        if word_similarity(text[p["a"]], text[p["b"]]) >= VARIANT:
            why.setdefault(pair_key(p["a"], p["b"]), []).append("variant")
    return why


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    text = texts(run)
    why = pairs_to_check(run, text)
    pairs = sorted(why)
    save(run / "checked.json", pairs)    # the pairs both judges look at
    old = run / "alice.json"         # answers from an earlier run of this step: only new pairs go to Kev
    cache = {(r["a"], r["b"]): r for r in load(old)["results"]
             if r.get("questions") == QUESTION_VERSION} if old.exists() else {}
    ask_pairs = [p for p in pairs if p not in cache]
    print(f"ALICE: checking {len(pairs)} pairs ({len(ask_pairs)} new) with Kev (both orders)", flush=True)
    t0 = time.time()
    jobs = [(text[a], text[b]) for a, b in ask_pairs] + [(text[b], text[a]) for a, b in ask_pairs]
    out = []
    with httpx.Client(limits=httpx.Limits(max_connections=PARALLEL)) as client, ThreadPoolExecutor(PARALLEL) as pool:
        for n, f in enumerate([pool.submit(ask, client, x, y) for x, y in jobs], start=1):
            out.append(f.result())
            if n % 20 == 0 or n == len(jobs):
                print(f"ALICE: {n}/{len(jobs)} Kev answers", flush=True)
    fresh = {p: average(out[n], out[n + len(ask_pairs)]) for n, p in enumerate(ask_pairs)}

    results = []
    for a, b in pairs:
        ans = fresh.get((a, b)) or {q: cache[(a, b)][q] for q in QUESTIONS}
        sim = word_similarity(text[a], text[b])
        conditional = bool(CONDITION.search(text[a]) or CONDITION.search(text[b]))
        score, kind, situation = tree(ans, conditional)
        results.append({"a": a, "b": b, "why_checked": why[(a, b)], "word_similarity": round(sim, 3),
                        "questions": QUESTION_VERSION, "variant": sim >= VARIANT, "conditional": conditional,
                        "score": score, "kind": kind, "situation": situation,
                        **{q: round(v, 4) if isinstance(v, float) else {k: round(x, 4) for k, x in v.items()}
                           for q, v in ans.items()}})
    secs = round(time.time() - t0, 1)
    save(run / "alice.json", {"model": "Kev-4B", "seconds": secs, "calls": len(jobs), "variant": VARIANT,
                              "results": results})
    print(f"ALICE: {len(pairs)} pairs, {len(jobs)} Kev calls ({len(pairs) - len(ask_pairs)} reused) in {secs}s")


if __name__ == "__main__":
    main()
