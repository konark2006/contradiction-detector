# Contradiction detector for requirements

A local prototype that reads software requirement documents and reports pairs of requirements that contradict
each other, with citations (document, line) and the reason each pair was flagged. It combines small neural
models, Prolog rules and two independent "judges", and it runs on a 16 GB Apple Silicon MacBook, one model
at a time. Everything is free and stays on your machine.

Built for Constructor Student Labs, Topic 7. [`docs/demo_final.pdf`](docs/demo_final.pdf) is a short write-up
of how the prototype evolved, what worked and what didn't.

## Results (v7, the demo version)

F1 on the answer keys of six documents:

| | UAV | WorldVista | PURE | Small | ETCS (unseen) | Library (unseen) |
|---|---|---|---|---|---|---|
| F1 | 0.77 | 0.88 | 0.87 | 0.94 | 0.40 | 0.71 |

UAV and the small example were used to choose the settings. The other files were used only to report results.
On ETCS many of the "false alarms" are "X shall" vs "X shall not" pairs that look like real conflicts the
answer key doesn't list. The finished reports for UAV, PURE, ETCS and Library are in [`results/`](results/).

## How it works

```
documents
  1. split          one requirement per sentence, with document and line
  2. candidates     keep pairs about the same thing (MiniLM similarity >= 0.3, or the same component name)
  3. screen_nli     DeBERTa-v3-large clears pairs that are clearly not contradictions
     facts          Qwen3.5-9B writes one "fact card" per sentence (subject, action, object, limits, ...)
  4. screen_kev     Kev-4B checks the pairs DeBERTa did not clear
  5. router         combines Kev and DeBERTa: contradiction / unsure / fine
  6. prolog_check   Prolog rules over the fact cards (must vs must not, exclusive values, numeric limits, ...)
  7. alice          Judge 1: Kev answers small questions (same thing? demands clash? changed copy?) -> a score
     text_rules     four precise rules that read the sentences (flipped comparison, "only" cutting a list,
                    opposite conditions, exact duplicates)
  8. alice_faithful Judge 2: Gärtner's original ALICE decision tree (TU Berlin PhD thesis, 2024), run with Qwen
  (optional)        judge_llm: Qwen's own opinion on the disputed pairs (Thorough mode)
  9. report         Markdown, HTML and JSON
```

Report tiers:
- Confirmed: both judges agree.
- Likely: only Judge 1 (score >= 0.40), or a text rule found a flipped comparison or an "only" list.
- Worth a look: only Judge 2, or a weaker Judge 1 score backed by another branch. These are not counted as findings.

Each step reads and writes JSON files in `runs/<dataset>/`, so the models never have to share memory.

## Setup

Needs an Apple Silicon Mac (Qwen runs with MLX), Python 3.12 or 3.13, [uv](https://docs.astral.sh/uv/) and
SWI-Prolog.

```bash
# 1. this repository
git clone <this repository> contradiction-detector && cd contradiction-detector
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. SWI-Prolog (without it the Prolog step is skipped with a warning)
brew install swi-prolog

# 3. Kev (https://github.com/jaredpalmer/kev), next to this folder: ../kev
git clone https://github.com/jaredpalmer/kev.git ../kev
(cd ../kev && uv sync --extra serve)
```

If Kev is somewhere else, set `KEV_DIR=/path/to/kev`. The pipeline starts the Kev server on port 8009 by
itself and stops it when Qwen needs the memory.

The models download from Hugging Face the first time they are used, about 9 GB in total:
- `sentence-transformers/all-MiniLM-L6-v2`
- `cross-encoder/nli-deberta-v3-large`
- `mlx-community/Qwen3.5-9B-MLX-4bit`
- `jaredpalmer/kev-4b` (through the Kev repository)

You can also put local copies in `models/nli-deberta-v3-large` and `models/qwen3.5-9b-mlx-4bit`; they are used
when present.

## Run it

### Web app

```bash
source .venv/bin/activate
python app.py                    # then open http://127.0.0.1:8000
```

Upload one or more `.md` / `.txt` files and choose a mode:
- Quick (recommended): the full pipeline without the optional Qwen opinion. About 7 minutes for 115 requirements.
- Thorough: also asks Qwen about the disputed pairs. Slower: about 18 minutes for the 118-sentence Library file.

You can press "Load Kev" while you pick files, so Kev is ready when the run reaches it. When the run finishes, you
can read the report in the page or download it as HTML, Markdown or JSON. "Use example documents" loads the small
food-delivery example.

### Command line

```bash
source .venv/bin/activate
./run_all.sh uav                 # quick
./run_all.sh library thorough    # with Qwen's opinion on the disputed pairs
```

Outputs:
- the report: `runs/<dataset>/report.md`, `report.html` and `report.json`;
- the score, when `data/<dataset>/gold.json` exists: printed (with every miss and false alarm) and added to `runs/scores.md`.

To run your own documents, put them in `data/<name>/docs/` and run `./run_all.sh <name>`. One requirement per
sentence works best; headings (`#`) and bullets are handled.

Each step can also run on its own, for example `python pipeline/report.py uav` to rebuild a report from the saved
files.

## Datasets

| Folder | Source | Requirements | Answer key |
|---|---|---|---|
| `data/uav` | S3CDA conflict data (Malik et al.), UAV set | 115 | 17 conflicts |
| `data/worldvista` | S3CDA conflict data, first half of WorldVista | 75 | 21 conflicts |
| `data/pure` | S3CDA conflict data, PURE set | 67 | 20 conflicts |
| `data/small` | hand-written food-delivery example (7 documents, with "traps") | 20 | 8 conflicts |
| `data/etcs` | RE'24 NLI dataset (Fazelnia et al., Zenodo 11000349, CC-BY-4.0), ETCS | 75 | 22 conflicts |
| `data/library` | RE'24 NLI dataset, Library | 118 | 20 conflicts |

`data/facts_cache.json` holds Qwen's fact cards for these sentences, so re-running a dataset skips the
extraction and gives the same fact cards as in the results.

## Layout

```
app.py              web app (FastAPI), runs the same steps as run_all.sh
run_all.sh          the whole pipeline on one dataset
web/index.html      the web page
pipeline/           one script per step (see "How it works"), rules.pl, common.py (shared settings)
data/               the six datasets and the fact-card cache
results/            reports and scores of the v7 runs
docs/               the write-up (demo_final.tex / .pdf) and screenshots
```

## Limitations

- Precision on unseen documents is moderate (27-58%). Many false alarms are pairs about the same component but
  a different feature.
- Answer keys disagree on what counts as a contradiction, so scores across datasets aren't directly comparable.
- Mac-only as written (MLX). On other machines, Qwen would need another runtime.

## Credits

- Kev: Jared Palmer, https://github.com/jaredpalmer/kev
- ALICE: J. Gärtner, PhD thesis, TU Berlin, 2024
- DeBERTa NLI cross-encoder: Sentence-Transformers / Microsoft
- Qwen3.5: Alibaba
