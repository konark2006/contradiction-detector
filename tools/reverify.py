"""Step 3 of the latest pipeline: gpt-oss-20b checks every candidate pair Qwen and the rules found.

For each pair it asks the VERIFY question (propose_verify.py): "find ONE system behaviour that satisfies both
requirements; if there is none, it is a conflict". Pairs are skipped when the answer cannot change the result:
  - the Kev gate: Kev (the decision model, tools/kev_score.py) gave P(contradicts) < KEV_T
  - a text rule already decides the pair (a duplicate is never reported, an operator flip always is)
  - weak near-identical pairs nobody else flagged (similarity 0.60-0.75: never a conflict on the dev files)
Each pair is asked A->B first; B->A is only asked when A->B found no conflict (one "conflict" is enough),
or when a soft rule (both_prohibit / subset) needs both orders to agree.
All answers are cached in runs/<ds>/verify_cache.json, so a re-run asks nothing again.

The proposer's output stays in pv_qwen.json; pv.json gets the verifier's answers (report_pv.py then reads them).
  python tools/reverify.py promise-p10 models/gpt-oss-20b-mxfp4-q4 low
  KEV_T=0.02 python tools/reverify.py ...       (the Kev gate; needs runs/<ds>/kev_scores.json)
Only this model may be loaded (it needs about 12 GB): stop Kev, the web app and other Qwen runs first.
The speed experiments we tried and rejected (shorter answers, prompt cache, one question for both orders, ...)
are in tools/experiments/reverify_all_options.py.
"""
import os
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from alice import word_similarity  # noqa: E402
from common import load, save  # noqa: E402
from propose_verify import FREQ, MARK, VERIFY, verdict  # noqa: E402
from report_pv import decide  # noqa: E402
from text_rules import pair_rules  # noqa: E402

BATCH = int(os.environ.get("BATCH", 4))               # answers generated together (6 fits but is only ~5% faster)
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", 1000))  # 400 cut off ~10% of the answers
WEAK_VARIANT = 0.75                                    # near-identical pairs below this nobody flagged: not asked
KEV_T = float(os.environ.get("KEV_T", 0))              # Kev gate threshold (0 = off); 0.02 chosen on dev
YES = {"conflict": True, "witness": None, "same_subject": True, "why": ""}


def final_text(output):
    """gpt-oss writes its thinking in an "analysis" channel and the answer in a "final" channel: keep the answer."""
    for marker in ("<|channel|>final<|message|>", "final<|message|>"):
        if marker in output:
            return output.split(marker)[-1]
    return output


def is_reported(row):
    return decide(row) in ("confirmed", "likely")


def can_skip(row, text, kev_scores):
    """True if asking gpt-oss about this pair cannot change the report."""
    a, b = text[row["a"]], text[row["b"]]

    # 1. the Kev gate: Kev is (almost) sure it is no conflict
    if KEV_T > 0 and kev_scores.get(f"{row['a']}|{row['b']}", 1.0) < KEV_T:
        return True

    # 2. a weak near-identical pair that nobody else flagged
    one_restricted = bool(MARK.search(a)) != bool(MARK.search(b))
    numbers_a = {m.group(0).lower() for m in FREQ.finditer(a)}
    numbers_b = {m.group(0).lower() for m in FREQ.finditer(b)}
    different_numbers = numbers_a and numbers_b and numbers_a != numbers_b
    only_near_identical = row["variant"] and not row["proposed_in"] and not row.get("neighbour")
    if only_near_identical and not one_restricted and not different_numbers and word_similarity(a, b) < WEAK_VARIANT:
        return True

    # 3. a text rule decides it: the result is the same whether gpt-oss says "conflict" twice or nothing at all
    if_yes = dict(row, verify_ab=YES, verify_ba=YES)
    if_no = dict(row, verify_ab=None, verify_ba=None)
    return is_reported(if_yes) == is_reported(if_no)


def says_conflict(answer):
    return bool(answer and answer["conflict"] and answer["same_subject"] and answer["witness"] is None)


def has_soft_rule(row):
    """both_prohibit / subset only give way when BOTH orders say conflict, so these pairs always get B->A too."""
    return "both_prohibit" in row["rules"] or "subset" in row["rules"]


class GptOss:
    """gpt-oss-20b on the Mac GPU (MLX), with a cache of every answer (verify_cache.json)."""

    def __init__(self, model_dir, effort, cache_file):
        import mlx.core as mx
        from mlx_lm import load as load_model
        mx.set_memory_limit(int(13e9))
        mx.set_cache_limit(int(0.5e9))
        path = ROOT / model_dir
        self.model, self.tokenizer = load_model(str(path) if path.exists() else model_dir)
        self.name, self.effort = model_dir, effort
        self.cache_file = cache_file
        self.cache = load(cache_file) if cache_file.exists() else {}
        self.asked = 0
        self.start = time.time()

    def ask(self, prompts):
        """Answer every prompt. Answers already in the cache are not asked again."""
        from mlx_lm import batch_generate
        keys = [f"{self.name}|{self.effort}|{p}" for p in prompts]
        todo = [k for k in dict.fromkeys(keys) if k not in self.cache]     # new prompts, each once
        print(f"reverify: {len(todo)} new questions to ask ({len(keys) - len(todo)} answers already saved)", flush=True)
        for i in range(0, len(todo), BATCH):
            batch = todo[i:i + BATCH]
            tokens = [self.encode(k.split("|", 2)[2]) for k in batch]
            result = batch_generate(self.model, self.tokenizer, tokens, max_tokens=MAX_TOKENS)
            stats = result.stats
            print(f"reverify: prompt {stats.prompt_tokens} tok at {stats.prompt_tps:.0f} tok/s, "
                  f"generated {stats.generation_tokens} tok at {stats.generation_tps:.1f} tok/s", flush=True)
            self.cache.update(zip(batch, result.texts))
            self.asked += len(batch)
            save(self.cache_file, self.cache)                                 # saved after every batch
            print(f"reverify: {self.asked} asked ({time.time() - self.start:.0f}s)", flush=True)
        return [self.cache[k] for k in keys]

    def encode(self, prompt):
        return self.tokenizer.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True,
                                                  tokenize=True, reasoning_effort=self.effort)


def main():
    ds, model_dir = sys.argv[1], sys.argv[2]
    effort = sys.argv[3] if len(sys.argv) > 3 else "low"
    run = ROOT / "runs" / ds
    proposals = run / "pv_qwen.json"          # the proposer's output, kept unchanged
    if not proposals.exists():
        shutil.copy(run / "pv.json", proposals)
    pv = load(proposals)
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    rows = pv["results"]
    for row in rows:
        row["rules"] = pair_rules(text[row["a"]], text[row["b"]])     # the rules may be newer than the proposals
        row.update({"verify_ab": None, "verify_ba": None, "raw_ab": None, "raw_ba": None})
    kev_scores = load(run / "kev_scores.json")["scores"] if KEV_T > 0 else {}

    import mlx.core as mx
    t = time.time()
    cache_file = Path(os.environ.get("VERIFY_CACHE") or run / "verify_cache.json")
    gpt = GptOss(model_dir, effort, cache_file)
    load_s = round(time.time() - t, 1)
    t = time.time()
    gpt.start = t

    def question(first, second):
        return VERIFY.format(brief=pv["brief"], a=text[first], b=text[second])

    # A -> B for every pair that is not skipped
    need = [row for row in rows if not can_skip(row, text, kev_scores)]
    answers = gpt.ask([question(row["a"], row["b"]) for row in need])
    for row, answer in zip(need, answers):
        row["verify_ab"], row["raw_ab"] = verdict(final_text(answer)), answer[-600:]

    # B -> A only when A -> B found no conflict (or a soft rule needs both)
    second = [row for row in need if not says_conflict(row["verify_ab"]) or has_soft_rule(row)]
    answers = gpt.ask([question(row["b"], row["a"]) for row in second])
    for row, answer in zip(second, answers):
        row["verify_ba"], row["raw_ba"] = verdict(final_text(answer)), answer[-600:]

    verify_s = round(time.time() - t, 1)
    unreadable = sum(r["raw_ab"] is not None and r["verify_ab"] is None for r in rows) + \
        sum(r["raw_ba"] is not None and r["verify_ba"] is None for r in rows)
    pv["verifier"] = {"peak_memory_gb": round(mx.get_peak_memory() / 1e9, 2), "batch": BATCH, "model": model_dir,
                      "reasoning_effort": effort, "orders": "either", "load_s": load_s, "verify_s": verify_s,
                      "asked": gpt.asked, "settled_by_rules": len(rows) - len(need), "unreadable": unreadable}
    pv["timing"]["verify"] = verify_s
    save(run / "pv.json", pv)
    print(f"reverify: {len(rows)} pairs, {len(rows) - len(need)} skipped (Kev gate + text rules), {len(need)} asked "
          f"a->b, {len(second)} asked b->a ({gpt.asked} new answers, {unreadable} unreadable) with {model_dir} in "
          f"{verify_s}s (+ {load_s}s loading)")


if __name__ == "__main__":
    main()
