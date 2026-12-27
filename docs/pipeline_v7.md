# The v7 pipeline, step by step (older version)

> This describes the v7 pipeline (DeBERTa, Prolog, two ALICE judges), still available as `./run_all.sh <dataset> quick|thorough`.
> The latest pipeline is described in [pipeline.md](pipeline.md).

The problem: a document with *n* requirements has n(n-1)/2 pairs. The UAV document has 115 requirements, so
6,555 pairs, and only 17 of them are real contradictions. Checking every pair carefully with a large model is
too slow on a laptop, so the pipeline works like a funnel: cheap checks drop the pairs that are clearly fine,
and the expensive checks only look at what is left.

Every step is its own script in `pipeline/`. It reads JSON from `runs/<dataset>/`, does one job and writes one
JSON file, so only one model is in memory at a time and every decision can be inspected afterwards.
`run_all.sh` runs the steps in order.

One pair is followed through all the steps below:

> A: "Members can borrow at most 5 books."
> B: "Members can borrow up to 10 books."

The numbers at the end of each step are from the UAV document.

---

## 1. Split (`split.py`)

- **In:** the documents (`.md` / `.txt`).
- **What it does:** cuts each document into sentences, one requirement each. It drops headings and bullet marks.
  Each sentence gets an id (`library:3` = document name + number) and keeps its line number for citations.
- **Out:** `requirements.json`. UAV: 115 requirements, so 6,555 pairs.

## 2. Candidate pairs (`candidates.py`, MiniLM)

- **Question:** could these two requirements be about the same thing?
- **What it does:** MiniLM turns every sentence into a vector (384 numbers that capture its meaning). Similar
  sentences get similar vectors, and one matrix multiplication gives the cosine similarity of every pair. A pair
  is kept if its similarity is at least 0.3, or if both sentences name the same component. Component names
  ("Payment Service") are found in the text automatically.
- **Example:** A and B are both about borrowing books (similarity about 0.9), so the pair is kept. "Borrow books"
  vs "the login page loads in 2 s" is dropped.
- **Out:** `candidates.json`. UAV: 6,555 → **3,458** pairs, and all 17 real contradictions are kept.

## 3a. DeBERTa screen (`screen_nli.py`)

- **Question:** does B contradict A?
- **What it does:** DeBERTa-v3-large is a model trained for exactly this (natural language inference). It reads
  A and B together and gives probabilities for contradiction / entailment / neutral. It asks in both orders
  and averages them.
- **Example:** A vs B gives P(contradiction) = 0.88.
- **Out:** `screen_nli.json`. UAV: 1,729 pairs score at least 0.2; the rest are very likely fine.

## 3b. Fact cards (`facts.py`, Qwen3.5-9B)

- **What it does:** Qwen rewrites each sentence (not each pair) as structured data:
  - A → `{subject: member, action: borrow, object: book, modality: must, limit: max 5}`
  - B → `{subject: member, action: borrow, object: book, modality: must, limit: max 10}`
- **Why:** the logic rules (step 6) and the topic filter (step 4) work on this structure. Cards are cached by
  sentence text in `data/facts_cache.json`, so a sentence is extracted only once.
- **Out:** `facts.json`.

## 4. Kev screen (`screen_kev.py`, Kev-4B)

- **Question:** contradicts / compatible / unrelated? Kev answers with probabilities.
- **Which pairs:** only those with DeBERTa at least 0.2 whose fact cards could be about the same topic. If
  Kev's first answer is unclear (between 0.05 and 0.95), it is asked again in the other order and the two are
  averaged.
- **Example:** A vs B gives P(contradicts) = 0.93.
- **Out:** `screen_kev.json`. UAV: **377** pairs checked by Kev.

## 5. Router (`router.py`)

- **What it does:** combines the two screeners, which make different mistakes. DeBERTa catches one-word changes
  but falls for look-alike sentences; Kev handles look-alikes but missed some near-copies.

  | Situation | Decision |
  |---|---|
  | Kev did not check it (filtered out) | fine |
  | Kev unsure (between 0.2 and 0.8), or its two orders disagree | unsure |
  | Kev at least 0.8 and DeBERTa at least 0.5 | contradiction |
  | Kev at least 0.8, DeBERTa below 0.5 | unsure |
  | Kev at most 0.2, but DeBERTa at least 0.95 on near-identical sentences | unsure |
  | otherwise | fine |

- **Example:** A vs B (Kev 0.93, DeBERTa 0.88) → contradiction.
- **Out:** `route.json`. UAV: 1 contradiction, 57 unsure, 3,400 fine. The router also warns in the report when
  Kev looks unreliable on a document.

## 6. Prolog rules (`prolog_check.py` + `rules.pl`)

- **What it does:** cleans the fact cards (lowercase, singular, synonyms, numbers as words) and writes them as
  Prolog facts (`facts.pl`). SWI-Prolog then applies exact rules. Most rules first require the same "frame"
  (same subject, action and object):
  - must vs must not
  - a qualifier and its negation (editable vs not editable)
  - values listed as opposites (automatically vs manually, one vs multiple)
  - number limits that cannot both hold (at most 5 vs at least 10)
  - "only X may do it", but Y also does it
  - a forbidden dependency reached through a chain (X must not call Z, but X calls Y and Y calls Z)
- **Example:** A and B have the same frame and limits max 5 / max 10, so the pair goes to the judges.
- **Out:** `prolog.json`. UAV: 13 rule-based conflicts, in under a second, with no model involved.

## 7. Judge 1 (`alice.py`, Kev answers ALICE questions)

- **Which pairs:** everything the router did not call fine, everything Prolog flagged, and near-identical
  sentence pairs. UAV: **79** pairs.
- **What it does:** following Gärtner's ALICE method, it splits "is this a contradiction?" into small questions
  that Kev answers as probabilities, in both orders:
  - **same:** are they about the same thing?
  - **demand:** do the demands clash (opposite / different / one narrower / compatible)?
  - **copy:** is one a copy of the other with one detail changed?
- **Score:** `same × max(opposite + different + narrower, copy)`. It is high only if the two are about the same
  thing **and** their demands clash. The clash part is 1 − P(compatible).
- **Example:** A vs B: same 0.95, clash 0.95, so the score is about 0.90.
- **Out:** `alice.json`.

## 7b. Text rules (`text_rules.py`)

Four exact checks that read the sentences themselves, because fact cards lose details like "<" vs ">":
- **operator flip:** the same sentence with "at least" vs "at most" or "before" vs "after" → conflict
- **only-list:** "check ICD and CPT codes" vs "only check ICD codes" → conflict
- **opposite conditions:** "if X" vs "if not X" → not a conflict, since they never apply together
- **duplicates:** the same sentence twice → not a contradiction

## 8. Judge 2 (`alice_faithful.py`, Gärtner's original method, Qwen)

A faithful re-implementation of the published ALICE decision tree, with the prompts from the thesis. Each
sentence is split into condition / subject / action by trigger words and modal verbs. Then the tree asks:
- same subject?
- actions mutually exclusive?
- actions inconsistent?
- is there a condition, is it the same condition, and can the conditions happen together?

It is an independent second opinion: a different model and a different method from Judge 1.

## 9. Report (`report.py`)

| Status | Rule | Counted as a finding? |
|---|---|---|
| Confirmed | Judge 1 at least 0.40 **and** Judge 2 agrees | yes |
| Likely | Judge 1 at least 0.40 only, or a text rule found a flipped comparison / only-list | yes |
| Worth a look | only Judge 2, or Judge 1 between 0.25 and 0.40 plus another branch | no |

Each finding shows both sentences, the file and line, and why it was flagged (the scores, the Prolog rule, each
judge's verdict). The report is written as `report.md`, `report.html` and `report.json`.
**UAV: 22 reported, 15 of them real (precision 68%, recall 88%, F1 0.77).**

## Scoring (`score_report.py`)

Compares the report with the answer key (`data/<dataset>/gold.json`) and prints precision, recall and F1, plus
every miss and false alarm with the router's reason. Each run adds a line to `runs/scores.md`.

---

## The funnel in one line (UAV)

6,555 pairs → 3,458 (same topic) → 1,729 (DeBERTa) → 377 (Kev) → 79 (judges) → **22 reported, 15 correct**

## Where the settings are

| Setting | Where | Value |
|---|---|---|
| similarity filter | `candidates.py` | 0.3 |
| DeBERTa prefilter before Kev | `screen_kev.py` | 0.2 |
| router confidence (tau) | `router.py` | 0.8 |
| DeBERTa agrees | `router.py` | 0.5 |
| report thresholds | `report.py` | 0.40 / 0.25 |

All were chosen on the development files (UAV and the small example), never on the test files.
