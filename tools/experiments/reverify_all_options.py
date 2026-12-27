"""(Experiments version: every speed option we tried, see docs/speed_plan.md. The pipeline uses tools/reverify.py.)
Re-run only PV mode's VERIFY step with another local MLX model, on the candidates already in runs/<ds>/pv.json.

The prompt, the candidates and the decision rule stay the same, so only the verifier model changes.
The Qwen answers are kept in pv_qwen.json; pv.json gets the new answers (report_pv.py then reads them).
  python tools/reverify.py promise-p10 models/gpt-oss-20b-mxfp4-q4 [reasoning effort: low|medium|high]
Then:  python pipeline/report_pv.py promise-p10 && python pipeline/score_report.py promise-p10 "pv + gpt-oss-20b"
Only this model may be loaded (it needs about 12 GB): stop Kev, the web app and other Qwen runs first.
"""
import os
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import load, save  # noqa: E402
from propose_verify import FREQ, MARK, VERIFY, VERIFY_V2, verdict  # noqa: E402
from report_pv import decide  # noqa: E402
from text_rules import CONFLICT_RULES  # noqa: E402
from alice import word_similarity
from text_rules import pair_rules  # noqa: E402
BATCH = int(os.environ.get("BATCH", 4))   # answers generated together (6 fits at 12.3 GB but is only ~5% faster)
CHUNK = int(os.environ.get("CHUNK", BATCH))   # prompts per call; > BATCH (continuous batching) ran out of GPU memory
PREFILL = 2                           # prompts read in at once (reading in needs the most memory: 8 ran out)
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", 1000))   # 400 was tried: it cut off ~10% of new answers (2 real conflicts on uav)
WEAK_VARIANT = 0.75                   # near-identical pairs below this that Qwen never proposed: not asked
# Off by default: default for one day (docs/speed_plan.md step 1), reverted after the test files: p6 0.33 -> 0.29,
# p10 0.64 -> 0.43, only ~10% faster there. Tested on broker and
# promise-p2 with fresh answers on the same candidates: verify time -31% / -34%, F1 0.70 -> 0.80 / 0.88 -> 0.80.
SKIP_A = os.environ.get("SKIP_A", "0") == "1"   # skip pairs no Qwen reading proposed with word similarity < 0.30
DRAFT = os.environ.get("DRAFT", "0") == "1"     # draft-style short reasoning (Chain of Draft, arXiv 2502.18600)
KEV_T = float(os.environ.get("KEV_T", 0))   # Kev gate: pairs with Kev P(contradicts) < KEV_T are not asked (0 = off);
#   needs runs/<ds>/kev_scores.json (tools/kev_score.py). 0.02 chosen on dev (broker, p2), lossless on p6/p10/library
FAST = os.environ.get("FAST") == "1"   # pair at the END of the prompt, the shared start read in once and reused
ORDERS = os.environ.get("ORDERS", "either")   # "either": b->a only when a->b found nothing; "ab": a->b only;
#   "smart": b->a only when a->b found nothing AND said "different subjects" (or was unreadable): on the saved dev+test
#   "one": a single question that asks the model to check both directions itself
#   answers b->a flipped "same subject, no conflict" only 5/107 times, "different subjects" 10/91 times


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
    backup = run / "pv_qwen.json"               # the proposer's output (and Qwen's own verdicts, if it verified)
    if not backup.exists():
        shutil.copy(run / "pv.json", backup)
    pv = load(backup)
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    for r in pv["results"]:                      # the rules may be newer than the saved proposals
        r["rules"] = pair_rules(text[r["a"]], text[r["b"]])
    cands = [(r["a"], r["b"]) for r in pv["results"]]
    prompt = VERIFY_V2 if os.environ.get("VERIFY_PROMPT") == "v2" else VERIFY
    if DRAFT:             # Chain of Draft (arXiv 2502.18600): keep each reasoning step to a few words
        prompt = prompt.replace("Reply with JSON only:", "Think in short drafts: at most 5 words per step, at most 8 "
                                "steps, then answer.\nReply with JSON only:")
    if FAST:              # same text, reordered: instructions + examples + brief first, the pair last
        head, rest = prompt.split("R1: {a}\nR2: {b}\n\n", 1)
        prompt = rest.replace("Read R1 and R2 literally", "Read the requirements R1 and R2 given at the end "
                              "literally") + "\n\n" + head.strip() + "\n\nR1: {a}\nR2: {b}"
    if ORDERS == "one":   # both orders in ONE question: the model reads each requirement as the main rule in turn
        prompt = prompt.replace("Reply with JSON only:", "Check it in both directions before answering: first take "
                                "R1 as the main rule and test R2 against it, then take R2 as the main rule and test R1 "
                                "against it. If either direction has no witness, it is a conflict.\nReply with JSON "
                                "only:")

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

    # Speed-ups that do not change any decision (rule: a pair counts when EITHER order finds a conflict):
    #  - pairs a text rule decides anyway (duplicate / opposite conditions: never reported; operator flip /
    #    only-list: always reported) are not asked at all
    #  - b->a is only asked when a->b did not already find a conflict
    #  - answers are cached by model + prompt (runs/<ds>/verify_cache.json), so a re-run asks nothing again
    kev = {}
    if KEV_T > 0:
        kev = load(run / "kev_scores.json")["scores"]

    def settled(r):
        # near-identical only (never proposed), similarity 0.60-0.75: gpt-oss found no conflict in any of them on
        # the dev files (uav, small), so they are not asked
        ta, tb = text[r["a"]], text[r["b"]]
        if KEV_T > 0 and kev.get(f"{r['a']}|{r['b']}", 1.0) < KEV_T:
            return True
        if SKIP_A and not r["proposed_in"] and not r.get("rule") and not r.get("kg") and not r.get("whole") and \
                not any(k in CONFLICT_RULES for k in r["rules"]) and word_similarity(ta, tb) < 0.30:
            return True
        marked = bool(MARK.search(ta)) != bool(MARK.search(tb))
        fa, fb = ({m.group(0).lower() for m in FREQ.finditer(t)} for t in (ta, tb))
        if r["variant"] and not r["proposed_in"] and not r.get("neighbour") and not marked and \
                not (fa and fb and fa != fb) and word_similarity(ta, tb) < WEAK_VARIANT:
            return True
        yes = {"conflict": True, "witness": None, "same_subject": True, "why": ""}
        hi, lo = dict(r, verify_ab=yes, verify_ba=yes), dict(r, verify_ab=None, verify_ba=None)
        reported = lambda x: decide(x) in ("confirmed", "likely")
        return reported(hi) == reported(lo)

    from mlx_lm.models.cache import make_prompt_cache
    prefixes = {}

    def shared_len(toks):
        n = min(len(t) for t in toks) - 1
        for t in toks[1:]:
            n = next((i for i in range(n) if t[i] != toks[0][i]), n)
        return n

    def prefix_cache(prefix):
        """the shared start of the prompts, read in once (kept per prefix; batch_generate does not change it)"""
        key = tuple(prefix)
        if key not in prefixes:
            c = make_prompt_cache(model)
            for i in range(0, len(prefix), 512):
                model(mx.array(prefix[i:i + 512])[None], cache=c)
                mx.eval([x.state for x in c])
            prefixes.clear()
            prefixes[key] = c
        return prefixes[key]

    cache_file = Path(os.environ["VERIFY_CACHE"]) if os.environ.get("VERIFY_CACHE") else run / "verify_cache.json"
    cache = load(cache_file) if cache_file.exists() else {}
    t1 = time.time()
    asked = [0]

    def ask(prompts):
        keys = [f"{model_dir}|{effort}|{p}" for p in prompts]
        todo = [k for k in dict.fromkeys(keys) if k not in cache]
        enc_all = {k: enc(k.split("|", 2)[2]) for k in todo}
        if FAST and todo:     # the start all prompts of this file share (instructions + brief), read in once
            n = shared_len(list(enc_all.values())) if len(todo) > 1 else len(enc_all[todo[0]]) - 1
            pc = prefix_cache(enc_all[todo[0]][:n])
        for i in range(0, len(todo), CHUNK):    # within a call, finished slots refill (continuous batching)
            chunk = todo[i:i + CHUNK]
            kw = {} if CHUNK == BATCH else {"completion_batch_size": BATCH, "prefill_batch_size": PREFILL}
            toks = [enc_all[k] for k in chunk]
            if FAST:
                res = batch_generate(model, tok, [t[n:] for t in toks], prompt_caches=[pc] * len(toks),
                                     max_tokens=MAX_TOKENS, **kw)
            else:
                res = batch_generate(model, tok, toks, max_tokens=MAX_TOKENS, **kw)
            outs = res.texts
            st = res.stats
            print(f"reverify: prompt {st.prompt_tokens} tok at {st.prompt_tps:.0f} tok/s, "
                  f"generated {st.generation_tokens} tok at {st.generation_tps:.1f} tok/s", flush=True)
            cache.update(zip(chunk, outs))
            asked[0] += len(chunk)
            save(cache_file, cache)
            print(f"reverify: {asked[0]} asked ({time.time() - t1:.0f}s)", flush=True)
        return [cache[k] for k in keys]

    rows = pv["results"]
    for r in rows:
        r.update({"verify_ab": None, "verify_ba": None, "raw_ab": None, "raw_ba": None})
    need = [r for r in rows if not settled(r)]
    outs = ask([prompt.format(brief=pv["brief"], a=text[r["a"]], b=text[r["b"]]) for r in need])
    for r, out in zip(need, outs):
        r["verify_ab"], r["raw_ab"] = verdict(final_text(out)), out[-600:]
    yes = lambda v: bool(v and v["conflict"] and v["same_subject"] and v["witness"] is None)
    # b->a is skipped once a->b found a conflict, except for pairs under a soft veto (both_prohibit / subset),
    # which only give way when both orders say conflict
    soft = lambda r: "both_prohibit" in r["rules"] or "subset" in r["rules"]
    if ORDERS == "either":
        second = [r for r in need if not yes(r["verify_ab"]) or soft(r)]
    elif ORDERS == "smart":
        second = [r for r in need if soft(r) or (not yes(r["verify_ab"]) and
                                                 not (r["verify_ab"] and r["verify_ab"]["same_subject"]))]
    else:                 # "ab" and "one": no second question, except soft-veto pairs under "one"
        second = [r for r in need if soft(r)] if ORDERS == "one" else []
    outs = ask([prompt.format(brief=pv["brief"], a=text[r["b"]], b=text[r["a"]]) for r in second])
    for r, out in zip(second, outs):
        r["verify_ba"], r["raw_ba"] = verdict(final_text(out)), out[-600:]
    verify_s = round(time.time() - t1, 1)
    unreadable = sum(r["raw_ab"] is not None and r["verify_ab"] is None for r in rows) + \
        sum(r["raw_ba"] is not None and r["verify_ba"] is None for r in rows)
    pv["verifier"] = {"peak_memory_gb": round(mx.get_peak_memory() / 1e9, 2), "batch": BATCH, "model": model_dir, "reasoning_effort": effort, "orders": ORDERS, "load_s": load_s,
                      "verify_s": verify_s, "asked": asked[0], "settled_by_rules": len(rows) - len(need),
                      "unreadable": unreadable}
    pv["timing"]["verify"] = verify_s
    save(run / "pv.json", pv)
    print(f"reverify: {len(rows)} pairs, {len(rows) - len(need)} settled by text rules, {len(need)} asked a->b, "
          f"{len(second)} asked b->a ({asked[0]} new answers, {unreadable} unreadable) with {model_dir} in "
          f"{verify_s}s (+ {load_s}s loading)")


if __name__ == "__main__":
    main()
