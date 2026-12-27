# Plain-Claude baseline (one exploratory run)

The question: how does the pipeline compare with simply giving the whole document to a strong LLM and asking for
every contradiction?

How this run was done: Claude (Opus 5.5) read each requirement list, numbered exactly as `pipeline/split.py`
numbers it, and listed the contradicting pairs with a reason. The answers were written down before the answer
keys were opened, then scored like `pipeline/score_report.py` does.

| Dataset | Plain Claude P / R | Plain Claude F1 | Older v7 pipeline F1 |
|---|---|---|---|
| UAV | 0.80 / 0.47 | 0.59 | 0.77 |
| WorldVista (half) | 1.00 / 0.52 | 0.69 | 0.88 |
| PURE | 1.00 / 0.55 | 0.71 | 0.87 |
| Small | 1.00 / 1.00 | 1.00 | 0.94 |
| ETCS | 0.33 / 0.64 | 0.44 | 0.40 |
| Library | 1.00 / 0.95 | 0.97 | 0.71 |
| **Mean** | | **0.73** | **0.76** |

What it shows:
- On average the two are close. Plain Claude is far more precise; the pipeline has higher recall.
- On Library (the most realistic test file), plain Claude is much better: 19 of 20 with no false alarm.
- On the S3CDA files (UAV, WorldVista, PURE), most of Claude's "misses" are pairs that can both be satisfied
  ("shall" vs "must", "compute the distance" vs "compute the direction"). That answer key counts near-copies
  with one changed detail as conflicts; the pipeline was built around that convention.
- The answer keys disagree on what a contradiction is, and that limits every method.

The v7 column is an earlier, larger hybrid pipeline (DeBERTa, Kev judges, Prolog) that is no longer in this
repository (git tag `before-cleanup`). The current comparison, including the ETCS run used there, is in
[`../scores.md`](../scores.md) and `f1.json`.

Caveats, so this is read as a first indication, not a benchmark:
- One run, not through a fixed API call, and Claude had seen some pipeline output earlier in the same session.
- The datasets are public and may be in the model's training data.
- `tools/claude_baseline.py` does the same through the API with a fixed prompt and can repeat runs
  (`--runs 3`); that is the comparison to report.

Files: `<dataset>.json` holds the answers as `[id_a, id_b, reason]`. Re-score them with
`python tools/claude_baseline.py <dataset> --from results/claude_baseline/<dataset>.json`.
