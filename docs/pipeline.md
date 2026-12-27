# The pipelines, step by step

This project has two ways of finding contradictions, so that a language model and formal reasoning can be compared
on the same documents and answer keys:
- **the LLM pipeline** (default, steps 1–5 below): language models propose and verify pairs;
- **the formal pipeline** (section "The formal pipeline"): a language model only extracts facts, and Prolog rules decide.

The problem: a document with *n* requirements has n(n-1)/2 pairs. PROMISE p10 has 68 requirements, so 2,278
pairs, and only 13 of them are real contradictions. Asking a large model about every pair is far too slow on a
laptop. So the pipeline first finds a short list of suspicious pairs (cheap), and spends the expensive checks only
on that list.

```
documents
  1. split        one requirement per sentence, with file and line                     no model
  2. propose      topic groups (MiniLM) -> Qwen3.5-9B lists pairs that could conflict  Qwen, ~1.5 s per requirement
                  + near-copies, close neighbours, rule candidates                     no model
  3. Kev gate     Kev-4B scores every candidate: P(contradicts)                        Kev, ~0.3 s per pair
                  pairs under 0.02 are not asked in step 4
  4. verify       gpt-oss-20b looks for ONE behaviour that satisfies both              gpt-oss, ~4.5 s per answer
  5. report       decide confirmed / likely / worth a look; text rules have the last word
```

Run it with `./run_all.sh <dataset>` (or the web app). Each step writes JSON into `runs/<dataset>/`, and only one
model is in memory at a time: Qwen, then Kev, then gpt-oss (16 GB is not enough for two of them together).

One pair from the small example is followed through the steps:

> A (notifications.md, line 2): "The Notification Service stores customer phone numbers in plain text for faster lookups."
> B (security.md, line 4): "Customer phone numbers must always be encrypted at rest."

---

## 1. Split (`pipeline/split.py`)

Each document becomes a list of requirements, one per sentence, each with its file, line and an id like
`notifications:1`. Headings and bullets are handled. This is what makes every finding citable.

## 2. Propose (`pipeline/propose_verify.py`, with `PV_VERIFY=0`)

1. **Topic groups.** MiniLM (a small sentence model) turns each requirement into a vector. Documents with up to
   40 requirements are read as one group; larger ones are split into topic groups of at most 24.
2. **Brief.** Qwen writes 2-3 sentences on what the system is. This context goes into every later question.
3. **Three readings.** Qwen reads each group three times (once without randomness, twice with some) and lists every
   pair that *could* conflict, doubtful ones included. More readings catch more pairs; how many readings proposed
   a pair is kept as its "support".
4. **More candidates, no model:**
   - near-identical sentences (word similarity ≥ 0.6): a requirement written twice with one change;
   - each requirement's 2 most similar neighbours, when one says "only / never / not …" or they give different
     numbers;
   - rule candidates (`pipeline/rule_candidates.py`): "only X can do it" vs another actor doing it, and different
     numbers for the same thing ("up to 10 locations" vs "50 locations").

Our pair: Qwen proposed it in all 3 readings ("storing phone numbers in plain text forbids the rule that they must
always be encrypted").

Output: `runs/<dataset>/pv.json` (and a copy, `pv_qwen.json`, that later steps never change).

## 3. Kev gate (`tools/kev_score.py`, server: `tools/kev_serve_lowmem.py`)

Kev-4B is a **decision model**: a model trained to answer one question with a probability, in a single quick pass
instead of long reasoning. It is asked "Requirement A / Requirement B: do they contradict?" for every candidate.
When the answer is unclear (between 0.05 and 0.95), the pair is also asked as B, A and the two are averaged.

Pairs with P(contradicts) < 0.02 are not sent to gpt-oss. The threshold was chosen on the dev files (broker,
promise-p2) and then checked on the others:

| File | Pairs skipped | Real conflicts lost |
|---|---|---|
| broker | 42% | 0 |
| promise-p2 | 34% | 0 |
| promise-p6 | 41% | 0 |
| promise-p10 | 15% | 0 |
| library | 32% | 0 |

Kev's ranking is good (AUC 0.90–1.00), but Kev alone as the judge reaches only F1 0.57–0.67, so it is used as a
filter, not as the final judge. Letting Kev overrule a gpt-oss "no" was tested and gave mixed results; it is off.

Memory: Kev's own LoRA merge peaks at 15.9 GB. `kev_serve_lowmem.py` merges one weight at a time (8.8 GB peak)
and saves the merged weights (`~/.cache/kev-merged/`, 8.4 GB). Later starts read them directly: about 5 s instead
of 2 minutes, with identical answers.

Our pair: P(contradicts) = 0.99, so it goes on to step 4.

Output: `runs/<dataset>/kev_scores.json`.

## 4. Verify (`tools/reverify.py`, gpt-oss-20b)

gpt-oss gets the VERIFY question (in `pipeline/propose_verify.py`): read R1 and R2 literally, like a tester, and
describe **one** system behaviour that passes a literal test of both. If there is such a "witness", there is no
conflict; if there is none, it is a contradiction. Different subjects are never a conflict. The prompt shows five
short examples (a stricter limit is fine; "only managers" vs "agents approve" is not).

To save time, a pair is not asked when the answer cannot change the result:
- the Kev gate said < 0.02;
- a text rule already decides it (a duplicate is never reported; "at least" vs "at most" always is);
- it is a weak near-copy (similarity 0.60–0.75) that nothing else flagged.

Each pair is asked A→B first. B→A is asked only when A→B found no conflict (one "conflict" is enough), or when a
soft rule (both forbid / narrower copy) needs both orders to agree. Every answer is cached in
`runs/<dataset>/verify_cache.json`, so a re-run asks nothing again.

Our pair: "R1 requires storing phone numbers in plain text, while R2 requires them to be encrypted at rest." No
witness, so: conflict.

Why both orders: gpt-oss treats R1 as the main rule and tries to fit R2 around it, so swapping them sometimes changes
its answer. Asking A→B only (on the saved answers of 9 files) would ask 45% fewer questions but lose 15 real
conflicts (mean F1 0.65 → 0.59). See "What we tried and rejected" below.

## 5. Report (`pipeline/report_pv.py`)

For every candidate:
- **Verified**: gpt-oss said "conflict" (same subject, no witness) in at least one order.
- **Support**: how many of Qwen's 3 readings proposed it (a pair added only by another source counts as 1).
- **Confirmed** = verified and support ≥ 2. **Likely** = verified and support 1.
  **Worth a look** = one order said conflict but the pair is not reported (shown separately, not counted).
- **Text rules** (`pipeline/text_rules.py`) have the last word on clear cases:
  - always a conflict: a flipped comparison ("at least" vs "at most"), "only" cutting a list, "shall" vs "shall not";
  - never a conflict: an exact duplicate, opposite conditions ("if X" vs "if not X"); "both forbid it" and
    "one is a narrower copy" too, unless gpt-oss said conflict in both orders.

These settings were chosen on the dev files only (uav, small), by re-deciding the saved answers with different rules.

Our pair: verified, support 3 → **confirmed**.

Output: `runs/<dataset>/report.md`, `report.html`, `report.json`.

## Scoring (`pipeline/score_report.py`)

When the dataset has a `gold.json` (answer key), the report is graded: precision, recall, F1, and every miss and
false alarm with the reason it was decided that way. One line is added to `runs/scores.md`.

## Dev and test files

To avoid tuning on the test data, the files were split once:
- **dev** (choose settings): uav, small, promise-p2, broker
- **test** (run once after a choice): promise-p6, promise-p10, library
- **unseen** (only at the end): coffee, etcs, worldvista, pure

A setting was adopted only if it helped on dev *and* did not hurt on test. Example: skipping pairs by word overlap
plus shorter answers made dev 31–34% faster with similar F1, but test F1 fell (p10 0.64 → 0.43), so it was reverted.

Note: gpt-oss's answers vary from run to run by about ±0.1 F1 on one file, so small differences are noise.

## What we tried and rejected

Each idea was measured on the saved answers or on the dev files, then checked on test:

| Idea | Result |
|---|---|
| Ask gpt-oss A→B only (no B→A) | 45% fewer questions, 15 real conflicts lost, mean F1 0.65 → 0.59 |
| 2 Qwen readings instead of 3 | missed real conflicts on dev |
| 1 Qwen reading / no Qwen readings (rules only) | mean F1 0.65 → 0.64 / 0.61; small 1.00 → 0.77 without readings |
| Both orders in one gpt-oss question | saved ≤ 13%, lost real conflicts |
| B→A only after "different subjects" | lost real conflicts |
| Only gpt-oss's yes/no probability, no written witness | F1 0.70 → 0.49 |
| Skip pairs by word overlap + shorter answers | dev 31–34% faster, but test F1 fell (p10 0.64 → 0.43) |
| Kev alone as the judge | F1 0.57–0.67: good as a filter, not as the judge |

---

## The formal pipeline

`./run_all.sh <dataset> formal` writes to `runs/<dataset>-formal/` (it never overwrites the LLM pipeline's results).

```
documents
  1. split        one requirement per sentence (the same step as above)                no model
  2. facts        Qwen3.5-9B turns each requirement into ONE fact card                 Qwen, ~5 s per requirement
                  (cached by sentence in data/facts_cache.json)
  3. Prolog       the cards become Prolog facts; rules.pl finds the conflicts          SWI-Prolog, < 0.1 s
  4. report       every pair a rule flagged, with the rule that fired
```

**Fact card** (`pipeline/facts.py`): subject, modality (must / must not / may), action, object, qualifiers,
quantity, manner, target, condition, "only", and a numeric limit. The real cards Qwen wrote for our pair:

```
A: subject notificationservice,   action store,   object phone number, qualifiers [plain text]
B: subject customer phone number, action encrypt, object phone number, qualifiers [at rest]
```

**Rules** (`pipeline/rules.pl`, run by `pipeline/prolog_check.py` after normalising words, synonyms and numbers):

Most rules need the same "frame": the same subject, action, object and condition.

| Rule | Fires when (same frame unless noted) |
|---|---|
| `modality_clash` | one must, the other must not |
| `negated_qualifier` | one says "editable", the other "not editable" |
| `exclusive_values` | mutually exclusive values ("encrypted" vs "plain text", "automatically" vs "manually") |
| `different_spec` | otherwise different qualifiers, quantity, manner or target |
| `numeric_limit` | limits that cannot both hold ("at most 3" vs "at least 5") |
| `only_violation` | (any subject) "only X may do it" and a different subject does it |
| `forbidden_chain` | (multi-hop) A depends on B, and B must not do what A needs |

Our pair: **missed.** The two cards have different subjects and actions ("store" vs "encrypt"), so they are not
the same frame and no rule applies. The LLM pipeline reads the sentences themselves and finds it. On the same small
example the formal pipeline does find two others, e.g. "only the Delivery Service may read addresses" vs "the
Marketing Service reads addresses" (`only_violation`).

**What it is good and bad at.** Every finding comes with the exact rule, so it is fully explainable, and it is
very precise when the facts are right (85–100% precision on uav, small and pure). But it only finds conflicts that
a rule describes, and one wrongly extracted fact hides a conflict, so its recall is low on most files. The rules
were written while looking at uav and the small example, which is why uav is its best file. Results are in the
README and `results/scores.md`.

## Where the settings are

| Setting | Where | Value |
|---|---|---|
| Qwen readings per group | `run_all.sh` (`K`) | 3 |
| Topic group size | `propose_verify.py` (`ONE_GROUP`, `GROUP`) | 40 / 24 |
| Kev gate threshold | `run_all.sh` (`KEV_T`) | 0.02 (`KEV_GATE=0` turns the gate off) |
| gpt-oss answers at once / max length | `reverify.py` (`BATCH`, `MAX_TOKENS`) | 4 / 1000 tokens |
| Decision rule | `report_pv.py` (`CONFIG`) | either order, no witness, confirm at support 2 |
