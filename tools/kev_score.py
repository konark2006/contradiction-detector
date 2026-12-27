"""Kev-4B (decision model) scores every candidate pair in runs/<ds>/pv_qwen.json: P(contradicts) from one forward
pass, asked A,B and, when not clear-cut (0.05 < p < 0.95), also B,A (averaged), as pipeline/screen_kev.py does.
Needs the Kev server on port 8009 and nothing else loaded (gpt-oss must not run at the same time).
  python tools/kev_score.py broker promise-p2        -> runs/<ds>/kev_scores.json  {"a|b": p_contra}
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import CRITERIA, INSTRUCTIONS, KEV_URL, load, save  # noqa: E402


def ask(client, a, b):
    body = {"state": f"Requirement A: {a}\nRequirement B: {b}", "model": "kev-latest",
            "questions": {"q": {"type": "choice", "instructions": INSTRUCTIONS, "criteria": CRITERIA}}}
    r = client.post(KEV_URL, json=body, timeout=300)
    r.raise_for_status()
    return r.json()["answers"]["q"]["probabilities"]["contradicts"]


def main():
    with httpx.Client() as client, ThreadPoolExecutor(4) as pool:
        for ds in sys.argv[1:]:
            run = ROOT / "runs" / ds
            text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
            src = run / "pv_qwen.json" if (run / "pv_qwen.json").exists() else run / "pv.json"   # right after proposing
            pairs = [(r["a"], r["b"]) for r in load(src)["results"]]
            t0 = time.time()
            ab = list(pool.map(lambda p: ask(client, text[p[0]], text[p[1]]), pairs))
            unclear = [i for i, p in enumerate(ab) if 0.05 < p < 0.95]
            ba = list(pool.map(lambda i: ask(client, text[pairs[i][1]], text[pairs[i][0]]), unclear))
            score = dict(zip([f"{a}|{b}" for a, b in pairs], ab))
            for i, p in zip(unclear, ba):
                k = f"{pairs[i][0]}|{pairs[i][1]}"
                score[k] = (score[k] + p) / 2
            secs = round(time.time() - t0, 1)
            save(run / "kev_scores.json", {"model": "kev-4b", "seconds": secs, "calls": len(pairs) + len(unclear),
                                           "scores": score})
            print(f"kev_score {ds}: {len(pairs)} pairs, {len(pairs) + len(unclear)} calls in {secs}s", flush=True)


if __name__ == "__main__":
    main()
