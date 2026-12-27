# Contradiction detector for requirements

Finds pairs of software requirements that contradict each other: two documents that demand different things
from the same component, an "only X may…" that another requirement breaks, limits that cannot both hold. Every
finding comes with both sentences, their file and line, and the reason it was flagged.

Language models propose suspicious pairs, a small decision model drops the clearly fine ones, and a larger model
verifies each remaining pair by looking for one system behaviour that satisfies both. Everything runs locally on a 16 GB Apple Silicon Mac with free, open models, one model at a time. No document
leaves the machine. There is a web app with a job queue and live progress, and a command line.

Built for Constructor Student Labs, Topic 7 ("Finding contradictions in requirements: language models versus
formal reasoning"). The formal approach we tried (Prolog rules over extracted facts) and why we did not continue
with it are in [`formal/`](formal/README.md). How the project got from the first idea to this pipeline, the
problems on the way and the resources we used: [`docs/approach.pdf`](docs/approach.pdf).

**Quickest start:** open the folder in [Claude Code](https://claude.com/claude-code) and say *"set this up and run
the web app"* (see [Let Claude set it up](#let-claude-set-it-up)).

## How it works

A document with *n* requirements has n(n−1)/2 pairs (68 requirements → 2,278 pairs, of which 13 are real
conflicts). Checking every pair with a large model is too slow on a laptop, so both pipelines first narrow the
pairs down cheaply (`./run_all.sh <dataset>`):

```
documents
  1. split      one requirement per sentence, with file and line                      no model
  2. propose    MiniLM groups requirements by topic; Qwen3.5-9B reads each group       Qwen
                3 times and lists every pair that COULD conflict
                + near-copies, close neighbours with "only/never", different numbers   no model
  3. Kev gate   Kev-4B (a decision model) scores each pair; P(contradicts) < 0.02      Kev
                is not checked further
  4. verify     gpt-oss-20b must find ONE behaviour that satisfies both;               gpt-oss
                none = contradiction (asked A→B, and B→A when needed)
  5. report     confirmed / likely / worth a look; simple text rules decide clear cases
```

[`docs/pipeline.md`](docs/pipeline.md) explains every step with one example pair followed through,
and lists the ideas that were tested and rejected. The web app has an animated "How it works" tab.

## Results

F1 against each dataset's answer key. The files were split once into dev (settings chosen here), test and unseen,
to avoid tuning on the data we report.

| Dataset | Role | Our pipeline | Plain Claude |
|---|---|---|---|
| uav | dev | **0.67** | 0.59 |
| small | dev | 1.00 | 1.00 |
| promise-p2 | dev | 0.69 | **0.89** |
| broker | dev | 0.70 | **0.86** |
| promise-p6 | test | 0.33 | **0.64** |
| promise-p10 | test | 0.64 | 0.64 |
| library | test | 0.84 | **0.97** |
| coffee | unseen | **0.67** | 0.65 |
| etcs | unseen | 0.33 | **0.37** |
| worldvista | unseen | 0.50 | **0.69** |
| pure | unseen | 0.38 | **0.71** |
| **Mean** (11 files) | | 0.61 | **0.73** |

Precision and recall per file, and every report, are in [`results/scores.md`](results/scores.md) and
[`results/reports/`](results/reports/). "Plain Claude" is Claude reading the whole requirement list once (see
[`results/claude_baseline/`](results/claude_baseline/) for how and the caveats).

What the numbers show:
- **Plain Claude is best on average.** For a small public document, a strong LLM reading everything at once is
  hard to beat. The pipelines' advantage is that they run offline and free (requirement documents are often
  confidential), and that every step can be inspected and measured on its own.
- One run proves little: gpt-oss's answers vary by about ±0.1 F1 between runs of the same file, and one pair
  changes recall by 5–8 points on these small answer keys.
- Compared with the formal approach (Prolog rules over extracted facts), this pipeline is better on 8 of 10 files
  (mean F1 0.61 vs 0.28); see [`formal/`](formal/README.md).
- The answer keys disagree on what counts as a contradiction. The S3CDA files (uav, worldvista, pure) count
  near-duplicates ("shall" vs "must") as conflicts, which the LLM verifier is built to let pass.

**The Kev gate** (a small decision model before the slow verifier) asks fewer questions without losing real
conflicts. On six files with saved answers both ways: 31% fewer gpt-oss answers (214 of 699), 0 real conflicts
lost, F1 the same or higher (library 0.84 → 0.86), about 16% less total time. Measured live:

| File | Without the gate | With the gate |
|---|---|---|
| library | 12 min 52 s | 10 min 21 s |
| coffee | 4 min 4 s | 4 min 7 s (on a tiny file, starting Kev costs what it saves) |

Speed: about 7–10 s per requirement, mostly gpt-oss (~4.5 s per answer).

## Let Claude set it up

The repository has a [`CLAUDE.md`](CLAUDE.md) with step-by-step setup instructions for Claude. Install
[Claude Code](https://claude.com/claude-code), then:

```bash
git clone https://github.com/konark2006/contradiction-detector.git && cd contradiction-detector
claude "set this up and run the web app"
```

Claude checks the machine (Apple Silicon, memory, disk), creates the Python environment, downloads gpt-oss
(about 10 GB, after telling you), installs Kev, starts the web app and gives you the address. Then you can keep
asking in plain words, for example *"run the pipeline on library"*, *"open the report of worldvista"* or
*"compare our result on etcs with plain Claude"*. It follows the rules in `CLAUDE.md`, such as running only one
model at a time.

## Setup by hand

Needs an Apple Silicon Mac (the models run with MLX), Python 3.12 or 3.13, [uv](https://docs.astral.sh/uv/), and
about 25 GB of disk for the models.

```bash
# 1. this repository
git clone https://github.com/konark2006/contradiction-detector.git && cd contradiction-detector
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. the verifier: gpt-oss-20b for MLX (about 10 GB)
hf download mlx-community/gpt-oss-20b-MXFP4-Q4 --local-dir models/gpt-oss-20b-mxfp4-q4

# 3. Kev (https://github.com/jaredpalmer/kev), next to this folder
git clone https://github.com/jaredpalmer/kev.git ../kev
(cd ../kev && uv sync --extra serve)
```

The other models download from Hugging Face the first time they are used: `sentence-transformers/all-MiniLM-L6-v2`
(topic groups), `mlx-community/Qwen3.5-9B-MLX-4bit` (proposer and fact cards) and `jaredpalmer/kev-4b` (through
the Kev repository). The first Kev start merges its weights into `~/.cache/kev-merged/` (about 2 minutes and
8.4 GB, once); later starts take about 5 seconds. If Kev is somewhere else, set `KEV_DIR=/path/to/kev`. Without
Kev the LLM pipeline still runs, just without the gate.

## Usage

### Web app

```bash
python app.py        # then open http://127.0.0.1:8000
```

- **Home**: start with your own files or pick a dataset; the Kev gate's effect on time and F1; F1 vs plain Claude.
- **Datasets**: every dataset with its source, our score and Claude's; preview, open the saved result, or run it.
- **New run**: optionally press **Load Kev** first, then pick a dataset or upload `.md` / `.txt` files. "Reuse saved
  answers" skips gpt-oss questions that were already answered in an earlier run of the same dataset.
- **Job queue**: jobs run one after another, each with a live progress bar, its current step and the time left.
- **Report**: both requirements of each finding with file and line, Kev's score and gpt-oss's reason, the score
  against the answer key when there is one, and downloads as HTML, Markdown or JSON.
- **How it works**: an animated walk-through, with a step-by-step example of four real pairs.

### Command line

```bash
./run_all.sh library               # the pipeline
KEV_GATE=0 ./run_all.sh library    # without the Kev gate
python tools/collect_results.py    # results/scores.md and results/reports/ from the saved runs
```

Each run writes `runs/<dataset>/report.md`, `report.html` and `report.json`, and the time of every step in
`timing.tsv`. If the dataset has an answer key, the score is printed with every miss and false alarm, and added to
`runs/scores.md`. To run your own documents, put them in `data/others/<name>/docs/` and run
`./run_all.sh <name>`. One requirement per sentence works best; headings and bullets are handled.

### Comparing with Claude

```bash
pip install anthropic && export ANTHROPIC_API_KEY=...
python tools/claude_baseline.py library --runs 3
python tools/claude_baseline.py library --print-prompt     # or paste the prompt into claude.ai instead
```

This gives Claude the whole numbered requirement list with one fixed prompt and scores its answer on the same
answer key. It sends the requirement texts to Anthropic's API, which is fine for the public datasets here but not
for confidential documents.

## Datasets

| Folder | Source | Requirements | Conflicts in key | Role |
|---|---|---|---|---|
| `data/valid/uav` | S3CDA, UAV | 115 | 17 | dev |
| `data/valid/promise-p2` | RE'24, PROMISE project 2 | 65 | 13 | dev |
| `data/valid/broker` | RE'24, Broker | 45 | 13 | dev |
| `data/valid/promise-p6` | RE'24, PROMISE project 6 | 95 | 15 | test |
| `data/valid/promise-p10` | RE'24, PROMISE project 10 | 68 | 13 | test |
| `data/valid/library` | RE'24, Library | 118 | 20 | test |
| `data/valid/coffee` | RE'24, CoffeeMachine | 20 | 26 | unseen |
| `data/valid/etcs` | RE'24, ETCS | 75 | 22 | unseen |
| `data/valid/worldvista` | S3CDA, first half of WorldVista | 75 | 21 | unseen |
| `data/valid/pure` | S3CDA, PURE (THEMAS) | 67 | 20 | unseen |
| `data/others/small` | hand-written food-delivery example (7 documents, 5 "traps") | 20 | 8 | dev |

- **RE'24 NLI dataset**: Fazelnia, Koscinski, Herzog and Mirakhorli, "Lessons from the Use of Natural Language
  Inference (NLI) in Requirements Engineering Tasks", IEEE RE 2024. [Zenodo 11000349](https://zenodo.org/records/11000349),
  CC-BY-4.0, task 3 (conflicting requirements): real requirement lists with hand-labelled conflicting pairs. The
  spreadsheet is in `data/re24_source/`; `tools/make_re24.py` rebuilds the datasets from it.
- **S3CDA conflict data**: Malik, Cevik, Parikh and Basar ([S3CDA](https://arxiv.org/abs/2206.13690);
  [transfer learning for conflict and duplicate detection](https://arxiv.org/abs/2301.03709)). Most conflicts are
  small edits of real requirements made by the authors.
- `data/valid/` holds published datasets with a source and an answer key; `data/others/` holds ours. Files run from
  the web app go to `data/uploads/` (not in the repository). In CoffeeMachine two requirements have identical text
  and are merged, so 28 labelled pairs become 26.

## Project layout

```
CLAUDE.md               instructions that let Claude Code set everything up and start the app
app.py                  web app (FastAPI): datasets, job queue, live progress, Kev button
web/index.html          the web page (plain HTML, CSS and JavaScript)
run_all.sh              runs the pipeline on one dataset
pipeline/
  split.py              step 1: documents -> one requirement per sentence
  propose_verify.py     step 2: topic groups, Qwen's brief and 3 readings, extra candidates
  similarity.py         MiniLM vectors, topic groups, word similarity
  rule_candidates.py    extra candidate pairs from two text patterns
  text_rules.py         text rules used in the final decision (duplicates, flipped comparisons, ...)
  report_pv.py          step 5: decide confirmed / likely / worth a look, write the report
  report_writer.py      writes report.md / report.html
  score_report.py       precision, recall, F1, misses and false alarms against the answer key
  common.py             shared settings and helpers
tools/
  kev_serve_lowmem.py   step 3: starts the Kev server with low memory use
  kev_score.py          step 3: Kev scores every candidate pair
  reverify.py           step 4: gpt-oss checks the pairs
  kev_gate_f1.py        F1 and time with vs without the Kev gate, from saved answers (Home page)
  collect_results.py    results/scores.md and results/reports/ from the saved runs
  claude_baseline.py    the plain-Claude comparison
  make_re24.py          rebuilds the RE'24 datasets from the original spreadsheet (data/re24_source/)
data/                   the datasets (see above)
results/                scores, every report, the Kev gate numbers and the Claude baseline
docs/pipeline.md        every step explained, with one example pair
docs/approach.pdf       how we got here: versions, problems and fixes, resources
formal/                 the formal approach (Prolog over fact cards): code, results, and why we stopped
```

## Limitations

- Plain Claude is more accurate on average (0.73 vs 0.61 mean F1) when sending the documents to an API is allowed.
- The answer keys are small (8–26 conflicts) and disagree on what a contradiction is, so scores across datasets are
  not directly comparable, and single runs are noisy.
- Mac only as written (MLX). At 7–10 s per requirement, a 1,000-requirement document would take about 2–3 hours.

## Credits

- Kev: Jared Palmer, https://github.com/jaredpalmer/kev
- gpt-oss-20b: OpenAI (MLX conversion by mlx-community); Qwen3.5: Alibaba; MiniLM: Sentence-Transformers
- Datasets: Fazelnia et al. (RE'24 NLI dataset, CC-BY-4.0) and Malik et al. (S3CDA)
- The rule-candidate patterns were inspired by github.com/ParthAgrawal-07/AI-Requirements-Conflict-Detector
