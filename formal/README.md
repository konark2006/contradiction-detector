# The formal approach (tried, not continued)

The project topic compares two ways of finding contradictions: a language model reading the documents, and a
**formal engine** (Prolog or a knowledge graph) reasoning over facts extracted from them. This folder holds the
formal approach we built, its results, and why the main pipeline went the language-model way.

## How it works

```
documents
  1. split    one requirement per sentence (pipeline/split.py, the same as the main pipeline)
  2. facts    Qwen3.5-9B turns each requirement into a "fact card"                   facts.py
  3. Prolog   the cards become Prolog facts; the rules find conflicting pairs          prolog_check.py + rules.pl
  4. report   every flagged pair with the rule that fired                              report_formal.py
```

A fact card for "Only the AdminPanel may delete archived user accounts" looks like:

```json
{"subject": "adminpanel", "modality": "may", "action": "delete", "object": "user account",
 "qualifiers": ["archived"], "quantity": null, "manner": null, "target": null, "condition": null,
 "only": true, "limit": null}
```

`prolog_check.py` normalises the words (lowercase, singular, synonyms, "not editable" → `not_editable`, numbers
→ words) and writes one Prolog fact per card. `rules.pl` then looks for conflicts. Most rules need the same
**frame**: the same subject, action, object and condition.

| Rule | Fires when (same frame unless noted) |
|---|---|
| `modality_clash` | one must, the other must not |
| `negated_qualifier` | one says "editable", the other "not editable" |
| `exclusive_values` | mutually exclusive values ("encrypted" vs "plain text", "automatically" vs "manually") |
| `different_spec` | otherwise different qualifiers, quantity, manner or target |
| `numeric_limit` | limits that cannot both hold ("at most 3" vs "at least 5") |
| `only_violation` | (any subject) "only X may do it" and a different subject does it |
| `forbidden_chain` | (multi-hop) A depends on B, and B must not do what A needs |

## Run it

```bash
brew install swi-prolog
formal/run_formal.sh uav        # -> runs/uav-formal/report.md, and the score if there is an answer key
```

Fact cards are cached by sentence in `facts_cache.json`, so Qwen only runs for sentences it has not seen (all
datasets except coffee are cached; with the cache a run takes under a second).

## Results

Full table with precision and recall: [`results/scores.md`](results/scores.md); every report is in `results/`.

| | uav | small | p2 | broker | p6 | p10 | library | etcs | worldvista | pure | **mean** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Formal (Prolog) | **0.73** | 0.40 | 0.12 | 0.24 | 0.10 | 0.05 | 0.20 | 0.11 | 0.33 | **0.50** | 0.28 |
| Main pipeline | 0.67 | **1.00** | **0.69** | **0.70** | **0.33** | **0.64** | **0.84** | **0.33** | **0.50** | 0.38 | **0.61** |

The formal route is **very precise when it fires** (85–100% on uav, small and pure), and every finding names the
exact rule, so it is fully explainable. But it finds few of the conflicts, and it is only good on the files its
rules were written on.

## Everything formal we tried

| Attempt | What happened |
|---|---|
| **Prolog over fact cards** (this folder; part of the pipeline from v3 to v7) | Precise, low recall; mean F1 0.28 on its own |
| **ALICE** (Gärtner & Göhlich 2024: requirements split into parts, a fixed decision tree of logical questions) | As in the thesis, on all pairs of uav: F1 0.14 (126 false alarms). With our filters and Kev answering the questions it reached 0.77 on uav (v7), but only 0.17–0.22 on PROMISE p10 |
| **Knowledge graph** (fact cards → a graph of things merged by meaning → pairs on the same thing that differ) | 63 new pairs on the dev files with 0 new real conflicts; 130 on the test files with 2. No multi-hop chain in any dataset |
| **Z3 (an SMT solver)**: Qwen writes a small logic encoding of a pair, Z3 checks whether both can hold | On promise-p2 per pair: 6 found, all correct (precision 1.00, recall 0.46, F1 0.63 vs 0.64 for gpt-oss), faster (341 s vs 550 s). Encoding a whole topic group at once was too sloppy (F1 0.14) |

The knowledge-graph and Z3 code is in the git history (tag `before-cleanup`: `tools/kg_candidates.py`,
`tools/z3_encode.py`, `tools/z3_check.py`).

## Why we did not continue with it

1. **One wrong fact hides a conflict.** The rules only see the fact cards, not the sentences. In the small example,
   "stores phone numbers in plain text" vs "phone numbers must always be encrypted" is a clear conflict, but Qwen
   wrote the actions as "store" and "encrypt" and the subjects differently, so no rule could match. Most misses look
   like this: the extraction, not the logic, is the bottleneck.
2. **The rules only cover what we thought of.** Every new kind of conflict needs a new rule and new synonyms, and
   those are written while looking at some files. uav, where the rules were written, scores 0.73; the files never
   looked at score 0.05–0.50. That is overfitting by hand.
3. **The promised advantage did not show up.** Formal reasoning shines on multi-hop conflicts (A needs B, B forbids
   what A needs). The knowledge-graph search found no such chain in any dataset: the published conflicts are all
   between two sentences.
4. **The language-model pipeline was simply better** on 8 of 10 files (mean F1 0.61 vs 0.28), on the same answer
   keys.

## What the main pipeline kept from it

- **The logical definition of a contradiction**: two requirements contradict exactly when no situation satisfies
  both. That became the verifier's question: gpt-oss must describe one system behaviour (a "witness") that passes
  both requirements; if there is none, it is a contradiction.
- **Deterministic rules for the clear cases**: `pipeline/text_rules.py` reads the sentences directly (a flipped
  comparison is always a conflict, an exact duplicate never is) and has the last word in the report.

## Files

```
run_formal.sh       the whole formal route on one dataset
facts.py            Qwen fact cards (cached in facts_cache.json)
prolog_check.py     fact cards -> Prolog facts, runs rules.pl
rules.pl            the Prolog rules
report_formal.py    report.md / .html / .json (same format as the main pipeline)
results/            scores.md and every report
```

Sources: A. E. Gärtner and D. Göhlich, "Automated requirement contradiction detection through formal logic and
LLMs", Automated Software Engineering, 2024, and Gärtner's PhD thesis (TU Berlin, 2024);
[SWI-Prolog](https://www.swi-prolog.org); [Z3](https://github.com/Z3Prover/z3).
