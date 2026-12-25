"""Re-run only PV mode's VERIFY step with another local MLX model, on the candidates already in runs/<ds>/pv.json.

The prompt, the candidates and the decision rule stay the same, so only the verifier model changes.
The Qwen answers are kept in pv_qwen.json; pv.json gets the new answers (report_pv.py then reads them).
  python tools/reverify.py promise-p10 models/gpt-oss-20b-mxfp4-q4 [reasoning effort: low|medium|high]
Then:  python pipeline/report_pv.py promise-p10 && python pipeline/score_report.py promise-p10 "pv + gpt-oss-20b"
Only this model may be loaded (it needs about 12 GB): stop Kev, the web app and other Qwen runs first.
"""
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import load, save  # noqa: E402
from propose_verify import VERIFY, verdict  # noqa: E402

BATCH = 4


def final_text(out):
    """gpt-oss writes its reasoning in an "analysis" channel and the answer in a "final" channel."""
    for marker in ("<|channel|>final<|message|>", "final<|message|>"):
        if marker in out:
            return out.split(marker)[-1]
    return out


def main():
    ds, model_dir = sys.argv[1], sys.argv[2]
    effort = sys.argv[3] if len(sys.argv) > 3 else "low"
    run = ROOT / "runs" / ds
    backup = run / "pv_qwen.json"
    if not backup.exists():
        shutil.copy(run / "pv.json", backup)
    pv = load(backup)
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    cands = [(r["a"], r["b"]) for r in pv["results"]]

    import mlx.core as mx
    from mlx_lm import batch_generate, load as load_model
    mx.set_memory_limit(int(13e9))
    mx.set_cache_limit(int(0.5e9))
    t0 = time.time()
    model, tok = load_model(str(ROOT / model_dir) if (ROOT / model_dir).exists() else model_dir)
    load_s = round(time.time() - t0, 1)

    def enc(prompt):
        return tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                       tokenize=True, reasoning_effort=effort)

    prompts = [VERIFY.format(brief=pv["brief"], a=text[a], b=text[b]) for a, b in cands] + \
              [VERIFY.format(brief=pv["brief"], a=text[b], b=text[a]) for a, b in cands]
    t1 = time.time()
    outs = []
    for i in range(0, len(prompts), BATCH):
        outs += batch_generate(model, tok, [enc(p) for p in prompts[i:i + BATCH]], max_tokens=1200).texts
        print(f"reverify: {min(i + BATCH, len(prompts))}/{len(prompts)} ({time.time() - t1:.0f}s)", flush=True)
    verify_s = round(time.time() - t1, 1)

    n = len(cands)
    unreadable = 0
    for k, r in enumerate(pv["results"]):
        ab, ba = verdict(final_text(outs[k])), verdict(final_text(outs[k + n]))
        unreadable += (ab is None) + (ba is None)
        r.update({"verify_ab": ab, "verify_ba": ba, "raw_ab": outs[k][-600:], "raw_ba": outs[k + n][-600:]})
    pv["verifier"] = {"model": model_dir, "reasoning_effort": effort, "load_s": load_s, "verify_s": verify_s,
                      "unreadable": unreadable}
    pv["timing"]["verify"] = verify_s
    save(run / "pv.json", pv)
    print(f"reverify: {n} pairs ({2 * n} answers, {unreadable} unreadable) with {model_dir} in {verify_s}s "
          f"(+ {load_s}s loading)")


if __name__ == "__main__":
    main()
