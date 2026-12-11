"""Step 4: Kev-4B screens the candidate pairs DeBERTa did not clear.

Kev gets both requirements as its "state" and one multiple-choice question (the definitions are in common.py).
To save time it skips
  - pairs DeBERTa clearly cleared (p_contra < 0.2): on our data about half the pairs, and no real contradiction;
  - pairs whose fact cards share neither the subject nor an object word (prolog_check.same_topic).
Every pair is asked as (A,B); the other order (B,A) only when the first answer is not clear-cut
(0.05 < p_contra < 0.95), and then the two are averaged. 4 requests are sent at once.
Needs the Kev server (port 8009).
Output: runs/<dataset>/screen_kev.json
Usage:  python pipeline/screen_kev.py small
"""
import time
from concurrent.futures import ThreadPoolExecutor

import httpx

from common import CRITERIA, INSTRUCTIONS, KEV_URL, LABELS, dataset_arg, load, out_dir, save, texts
from prolog_check import same_topic, topic

PREFILTER = 0.2            # DeBERTa p_contra below this: Kev does not need to look
CLEAR = (0.05, 0.95)       # first answer outside this range: no need to ask the other order
PARALLEL = 4


def ask(client, text_a, text_b):
    body = {"state": f"Requirement A: {text_a}\nRequirement B: {text_b}", "model": "kev-latest",
            "questions": {"q": {"type": "choice", "instructions": INSTRUCTIONS, "criteria": CRITERIA}}}
    r = client.post(KEV_URL, json=body, timeout=300)
    r.raise_for_status()
    return r.json()["answers"]["q"]["probabilities"]


def ask_all(client, questions, what):
    """questions: list of (text_a, text_b). Asks them 4 at a time and keeps the order."""
    answers = []
    with ThreadPoolExecutor(PARALLEL) as pool:
        for n, f in enumerate([pool.submit(ask, client, a, b) for a, b in questions], start=1):
            answers.append(f.result())
            if n % 10 == 0 or n == len(questions):
                print(f"{what}: {n}/{len(questions)}", flush=True)
    return answers


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    text = texts(run)
    pairs = load(run / "candidates.json")
    total = len(pairs)
    nli = {(r["a"], r["b"]): r["p_contra"] for r in load(run / "screen_nli.json")["results"]}
    pairs = [p for p in pairs if nli[(p["a"], p["b"])] >= PREFILTER]
    print(f"Kev checks {len(pairs)} of {total} pairs (DeBERTa cleared the rest)", flush=True)
    t = {rid: topic(f) for rid, f in load(run / "facts.json").items()}
    before = len(pairs)
    pairs = [p for p in pairs if same_topic(t.get(p["a"]), t.get(p["b"]))]
    print(f"Kev checks {len(pairs)} of {before} pairs (the facts of the others are about different things)",
          flush=True)

    t0 = time.time()
    with httpx.Client(limits=httpx.Limits(max_connections=PARALLEL)) as client:
        first = ask_all(client, [(text[p["a"]], text[p["b"]]) for p in pairs], "Kev")
        unclear = [n for n, ab in enumerate(first) if CLEAR[0] < ab["contradicts"] < CLEAR[1]]
        second = ask_all(client, [(text[pairs[n]["b"]], text[pairs[n]["a"]]) for n in unclear],
                         "Kev, other order for unclear pairs") if unclear else []
    other = dict(zip(unclear, second))

    results = []
    for n, (p, ab) in enumerate(zip(pairs, first)):
        ba = other.get(n)
        probs = {k: round((ab[k] + ba[k]) / 2 if ba else ab[k], 4) for k in LABELS}
        results.append({"a": p["a"], "b": p["b"], "probs": probs, "p_contra": probs["contradicts"],
                        "label": max(probs, key=probs.get), "both_orders": ba is not None,
                        "orders_agree": (max(ab, key=ab.get) == max(ba, key=ba.get)) if ba else None})
    secs = round(time.time() - t0, 1)
    calls = len(first) + len(second)
    save(run / "screen_kev.json", {"model": "Kev-4B", "seconds": secs, "calls": calls, "pairs_total": total,
                                   "results": results})
    print(f"Kev: {len(pairs)} pairs, {calls} calls ({len(second)} second-order) in {secs}s")


if __name__ == "__main__":
    main()
