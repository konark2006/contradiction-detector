# Plan: making contradiction finding fast (research summary, 2026-12-26)

Built from our own measurements (9 files) and a literature/repo review by 4 research agents. No model was run for this.

## Where the time goes today
- A file costs: Qwen proposing (50-150 s) + gpt-oss verifying (~4.5 s per answer x 30-155 answers) = 4-13 min.
  Verification is 79-82% of the time; gpt-oss *writing* (~240 tokens per answer, ~70 tok/s at batch 4) is the cost.
- Already tried (each saved <= 13% or lost real conflicts): prefix cache, refill, output cap, both orders in one
  question, b->a only after "different subjects", K=2 readings, decision-only logits (F1 0.70 -> 0.49), skip rules,
  whole-file reading by gpt-oss.

## Where the accuracy gap to Claude is (important: speed-ups must not cut candidates)
| file | never a candidate | candidate, rejected by gpt-oss |
|---|---|---|
| dev (uav, small, p2, broker) | 1 | 14 |
| p6 / coffee / etcs | 6 / 8 / 10 | 5 / 4 / 3 |
| p10 / library | 2 / 1 | 4 / 0 |
On the hard files the limit is FINDING the pairs, not judging them.

## What the literature says (short)
- Published results on these exact files are below ours: RE'24 fine-tuned RoBERTa F1 0.22-0.55, ChatGPT 0.09-0.30.
  Only the four-view repo (mean 0.80) is higher, with 4+ big hosted-model calls per pair.
- Cascades (Trust-or-Escalate, ICLR'25): a cheap judge decides confident cases, only uncertain ones go to the strong
  model; 2 stages help, 3+ rarely do. Needs a CALIBRATED cheap score (our gpt-oss P(yes) is not: all 0.65-0.93).
- Distilled small judges can match their teachers (MiniCheck 770M ~ GPT-4 on fact checking), but transfer across
  domains is the known failure (SR-BERT: 0.96 F1 in-domain, 0 on UAV/PURE).
- Judging a group of items in one prompt with one label per item loses ~3 points vs one prompt per item; asking the
  model to LIST matches loses 12-32 points (explains why whole-file reading failed).
- Short-draft reasoning (Chain of Draft) keeps most accuracy with 8-20% of the tokens; no reasoning at all does not.

## The plan (each step tested on 1-2 files, kept only if F1 holds; one model at a time)

### Step 1 - no training (about 1 hour of runs)
1. Skip rule A: pairs no Qwen reading proposed and word similarity < 0.30 are not asked (offline: -20% calls,
   <= 1 real conflict lost per file). Low risk, ~20%.
2. Group judging: per topic group, ONE gpt-oss prompt shows the group's requirements once and answers one short line
   per candidate pair ("12-40: conflict / no, reason <= 15 words"). Expected 1.5-2x on verify.
3. Draft-style reasoning ("at most 5 words per step") with a ~150-token cap. Expected ~2x, risk to F1: test on broker.
Target: broker 5 min -> ~2 min, F1 >= 0.70.

### Step 2 - optional, a trained fast judge (half a day; the brief says training is not needed)
- Fine-tune the local DeBERTa-v3-large NLI cross-encoder (~40 ms per pair, fits 16 GB) on: gold pairs (147
  positives), gpt-oss verdicts as soft labels, ~2k Claude-written synthetic requirement contradictions, ~5k WANLI/ANLI.
- Evaluate leave-one-SOURCE-out (PROMISE | broker | Fantechi coffee/library/etcs | Malik uav/pure/worldvista | small).
- Use as stage 1 of a cascade: p < 0.1 "no", p > 0.9 "conflict", the rest to gpt-oss (Step 1 style).
- Bonus for recall: it is fast enough to score ALL pairs of a file (library 7k pairs ~ 4-5 min, ModernBERT ~1 min),
  so it can also ADD candidates - the real gap on p6/coffee/etcs.
Expected: 1-3 min per file if it is confident on most pairs. Main risk: too few in-domain positives.

### Step 3 - hardware (optional)
Pairs are independent: split the verify list across N machines (free Kaggle/Colab GPUs, a second Mac): ~1/N time.

### Not worth doing
Other runtimes (llama.cpp/Ollama/LM Studio), mlx upgrade, KV quantization, bigger batches, smaller generative judges
(gpt-oss-20b has only ~3.6B active parameters, a dense 4B is not faster), whole-file reading by a 20B model.

## Step 1 results (2026-12-26) - skip rule + draft reasoning are now the default
| file | old verify | new verify | old F1 | new F1 |
|---|---|---|---|---|
| broker | 313 s | 216 s (-31%) | 0.70 | 0.80 |
| promise-p2 | 631 s | 414 s (-34%) | 0.88 | 0.80 |
Group judging (tools/group_verify.py): 74 s on broker but F1 0.57-0.60, not used.
Old behaviour: SKIP_A=0 DRAFT=0. Note: the saved runs/*/pv.json results were made with the old verifier.

## Test files (run once) - reverted to the old verifier
| file | old F1 | new F1 (skip + draft) |
|---|---|---|
| promise-p6 | 0.33 | 0.29 (skip rule lost 49-87) |
| promise-p10 | 0.64 | 0.43 (draft: -2 real, +3 false alarms), only ~10% faster |
Dev gain did not hold on test, so SKIP_A / DRAFT are off by default again.
