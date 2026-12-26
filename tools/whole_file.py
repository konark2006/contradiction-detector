"""TESTED, NOT USED (gpt-oss-20b lists only 0-5 conflicts per file, all already candidates; without the hint it
loops and answers []). Idea from github.com/priyaverma11/requirements-conflict-eval (whole backlog in one prompt found 91% of conflicts vs
48% with top-3 retrieval): gpt-oss reads the WHOLE requirement list once and lists every conflicting pair, with the
same prompt as the plain-Claude baseline (tools/claude_baseline.py). Its pairs are added as candidates (flag
"whole") to runs/<ds>/pv_qwen.json and pv.json, so tools/reverify.py checks them like any other candidate.
  python tools/whole_file.py promise-p6 [models/gpt-oss-20b-mxfp4-q4] [low|medium]
Output: runs/<ds>/whole_file.json (raw answer, pairs, seconds).
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "tools"))
from claude_baseline import build_prompt, from_numbers, requirements  # noqa: E402
from common import load, pair_key, save  # noqa: E402


def main():
    ds = sys.argv[1]
    model_dir = sys.argv[2] if len(sys.argv) > 2 else "models/gpt-oss-20b-mxfp4-q4"
    effort = sys.argv[3] if len(sys.argv) > 3 else "low"
    run = ROOT / "runs" / ds
    reqs = requirements(ds)
    ids = {r["id"] for r in load(run / "requirements.json")}
    assert {i for i, _ in reqs} == ids, "requirement ids differ from runs/<ds>/requirements.json"

    import mlx.core as mx
    from mlx_lm import generate, load as load_model
    mx.set_memory_limit(int(13e9))
    mx.set_cache_limit(int(0.5e9))
    t0 = time.time()
    model, tok = load_model(str(ROOT / model_dir))
    load_s = round(time.time() - t0, 1)
    # a 20B model told to "check every pair" enumerates pairs in its reasoning, loops ("Check 42 vs 44: no
    # conflict" x50) and gives up with []: ask it to scan by topic instead, and block loops with a penalty
    hint = ("\n\nHow to work: do NOT go through the pairs one by one. Read the list once, group the requirements by "
            "topic in your head, and within each topic note requirements that demand incompatible things. Keep the "
            "reasoning short, then reply with the JSON list.")
    prompt = tok.apply_chat_template([{"role": "user", "content": build_prompt(reqs) + hint}],
                                     add_generation_prompt=True, tokenize=False, reasoning_effort=effort)
    t1 = time.time()
    from mlx_lm.sample_utils import make_logits_processors
    out = generate(model, tok, prompt=prompt, max_tokens=6000, verbose=False,
                   logits_processors=make_logits_processors(repetition_penalty=1.15, repetition_context_size=64))
    secs = round(time.time() - t1, 1)
    final = out.split("final<|message|>")[-1]
    try:
        found = json.loads(final[final.find("["): final.rfind("]") + 1])
    except json.JSONDecodeError:
        found = []
    pairs = {pair_key(a, b): why for a, b, why in from_numbers(reqs, [f for f in found if isinstance(f, dict)])}
    save(run / "whole_file.json", {"model": model_dir, "effort": effort, "seconds": secs, "load_s": load_s,
                                   "tokens_out": len(tok.encode(out)), "pairs": [[a, b, w] for (a, b), w in
                                                                                  pairs.items()], "raw": out})
    for name in ("pv_qwen.json", "pv.json"):
        pv = load(run / name)
        have = {pair_key(r["a"], r["b"]): r for r in pv["results"]}
        for k, r in have.items():
            r["whole"] = (pairs[k] or "listed") if k in pairs else None
        for (a, b), why in sorted(pairs.items()):
            if (a, b) not in have:
                pv["results"].append({"a": a, "b": b, "proposed_in": [], "neighbour": False, "whole": why or "listed",
                                      "clash": None, "variant": False, "rules": {}, "verify_ab": None,
                                      "verify_ba": None, "raw_ab": None, "raw_ba": None})
        save(run / name, pv)
    print(f"whole_file {ds}: {len(pairs)} pairs listed in {secs}s (+ {load_s}s loading), "
          f"{len(tok.encode(out))} tokens; added as candidates")


if __name__ == "__main__":
    main()
