"""Step 2 of the latest pipeline: the Kev gate. Kev-4B (a decision model) scores every candidate pair.

Kev answers one question per pair, "do these two requirements contradict?", with a probability (one quick
forward pass, no long reasoning). When it is not clear-cut (between 0.05 and 0.95) the pair is also asked the other
way round (B, A) and the two are averaged. tools/reverify.py then skips the pairs with P(contradicts) < 0.02.
Needs the Kev server on port 8009 (tools/kev_serve_lowmem.py) and nothing else loaded.
  python tools/kev_score.py broker promise-p2        -> runs/<ds>/kev_scores.json  {"scores": {"a|b": p}}
"""
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import CRITERIA, INSTRUCTIONS, KEV_URL, load, save  # noqa: E402

PARALLEL = 4   # questions sent to the Kev server at the same time


def ask_kev(client, a, b):
    """P(contradicts) for requirement a followed by requirement b."""
    body = {"state": f"Requirement A: {a}\nRequirement B: {b}", "model": "kev-latest",
            "questions": {"q": {"type": "choice", "instructions": INSTRUCTIONS, "criteria": CRITERIA}}}
    response = client.post(KEV_URL, json=body, timeout=300)
    response.raise_for_status()
    return response.json()["answers"]["q"]["probabilities"]["contradicts"]


def score_dataset(ds, client, pool):
    run = ROOT / "runs" / ds
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    proposals = run / "pv_qwen.json"
    if not proposals.exists():                       # right after proposing there is only pv.json
        proposals = run / "pv.json"
    pairs = [(r["a"], r["b"]) for r in load(proposals)["results"]]
    start = time.time()

    # every pair as A, B
    first = list(pool.map(lambda pair: ask_kev(client, text[pair[0]], text[pair[1]]), pairs))
    scores = {f"{a}|{b}": p for (a, b), p in zip(pairs, first)}

    # the unclear ones also as B, A; the score is the average of both
    unclear = [pair for pair, p in zip(pairs, first) if 0.05 < p < 0.95]
    second = list(pool.map(lambda pair: ask_kev(client, text[pair[1]], text[pair[0]]), unclear))
    for (a, b), p in zip(unclear, second):
        scores[f"{a}|{b}"] = (scores[f"{a}|{b}"] + p) / 2

    seconds = round(time.time() - start, 1)
    calls = len(pairs) + len(unclear)
    save(run / "kev_scores.json", {"model": "kev-4b", "seconds": seconds, "calls": calls, "scores": scores})
    print(f"kev_score {ds}: {len(pairs)} pairs, {calls} calls in {seconds}s", flush=True)


def main():
    with httpx.Client() as client, ThreadPoolExecutor(PARALLEL) as pool:
        for ds in sys.argv[1:]:
            score_dataset(ds, client, pool)


if __name__ == "__main__":
    main()
