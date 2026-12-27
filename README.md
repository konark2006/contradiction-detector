# Contradiction detector for requirements

Finds pairs of software requirements that contradict each other: two documents that demand different things
from the same component, an "only X may…" that another requirement breaks, limits that cannot both hold. Every
finding comes with both sentences, their file and line, and the reason it was flagged.

Language models propose suspicious pairs, **[Kev](https://github.com/jaredpalmer/kev), a small decision model,
drops the clearly harmless ones in seconds**, and a larger model verifies each remaining pair by looking for one
system behaviour that satisfies both. With the Kev gate, the slow verifier answers 31% fewer questions, runs are
about 16% faster, and not a single real contradiction is lost (see [The Kev gate](#the-kev-gate)).

Everything runs locally on a 16 GB Apple Silicon Mac with free, open models, one model at a time. No document
leaves the machine. There is a web app with a job queue and live progress, and a command line.

Built for Constructor Student Labs, Topic 7 ("Finding contradictions in requirements: language models versus
formal reasoning"). The formal approach we tried (Prolog rules over extracted facts) and why we did not continue
with it are in [`formal/`](formal/README.md). How the project got from the first idea to this pipeline, the
problems on the way and the resources we used: [`docs/approach.pdf`](docs/approach.pdf).

**Quickest start:** paste one line into [Claude Code](https://claude.com/claude-code); the web app opens while the
models download (see [Let Claude set it up](#let-claude-set-it-up)).

## How it works

A document with *n* requirements has n(n−1)/2 pairs (68 requirements → 2,278 pairs, of which 13 are real
conflicts). Checking every pair with a large model is too slow on a laptop, so the pipeline first narrows the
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

## The Kev gate

[Kev](https://github.com/jaredpalmer/kev) (Jared Palmer) is a **decision model**: a 4-billion-parameter model
trained to answer one yes/no question with a probability, instead of writing text. We ask it "do these two
requirements contradict each other?" for every candidate pair. One answer takes about 0.3 s, against about 4.5 s
for gpt-oss-20b, so Kev can look at every candidate and send only the ones that matter to the slow verifier.

**How it is used.** Kev scores every candidate (each pair is also asked the other way round when the answer is
unclear). Pairs with P(contradicts) below 0.02 are not sent to gpt-oss. The threshold was chosen on the dev files
and then checked on the others. Kev runs alone: it is stopped before gpt-oss starts, so the two never share memory.

**What it saves.** Measured from saved answers, so the comparison is exact (gpt-oss gives the same answers with and
without the gate; only the number of questions differs):

| File | gpt-oss answers skipped | Real conflicts lost | F1 without → with Kev | Run time without → with Kev |
|---|---|---|---|---|
| promise-p2 | 52 of 155 (34%) | 0 | 0.69 → 0.69 | 13:06 → 9:52 (−25%) |
| broker | 30 of 71 (42%) | 0 | 0.70 → 0.70 | 6:28 → 4:34 (−29%) |
| library | 48 of 148 (32%) | 0 | 0.84 → **0.86** | 14:26 → 11:24 (−21%) |
| promise-p6 | 62 of 151 (41%) | 0 | 0.33 → 0.33 | 13:34 → 11:54 (−12%) |
| promise-p10 | 20 of 135 (15%) | 0 | 0.64 → 0.64 | 12:45 → 11:55 (−7%) |
| coffee | 2 of 39 (5%) | 0 | 0.67 → 0.67 | 4:00 → 4:08 (+3%) |
| **Total** | **214 of 699 (31%)** | **0** | never lower | **−16%** |

Measured live in the web app: library 12:52 → 10:21. On a tiny file such as coffee, starting Kev costs about what it
saves. The Home page of the app shows this table as a chart; `python tools/kev_gate_f1.py` recomputes it, and
`KEV_GATE=0 ./run_all.sh <dataset>` runs without the gate.

**Why a gate and not the judge.** Kev ranks pairs very well (AUC 0.90–1.00: real conflicts almost always score
higher than harmless pairs), but where to draw the yes/no line differs from dataset to dataset, so Kev alone as the
judge reaches only F1 0.57–0.67. As a filter with a very low threshold it removes only pairs that are clearly fine,
and gpt-oss makes the final call. Letting Kev overrule a gpt-oss "no" was tested and gave mixed results; it is off.

**Making it fit on a 16 GB Mac.** Kev is a LoRA adapter on a base model, and its own loader merges the two at a
peak of 15.9 GB, which froze the machine. [`tools/kev_serve_lowmem.py`](tools/kev_serve_lowmem.py) merges one
weight at a time (8.8 GB peak) and saves the merged model in `~/.cache/kev-merged/` (8.4 GB, once). Later starts
load it directly: about 5 s instead of 2 minutes, with identical answers. The web app has a **Load Kev** button to
start it ahead of a run and shows whether it is running.

**What we tried with Kev on the way** (details in [`docs/approach.pdf`](docs/approach.pdf)):
- Kev as the only judge of every pair (first versions): F1 0.94–0.97 on our own easy test set, but much lower on
  published datasets.
- Kev answering the small logical questions of the ALICE method (Gärtner, 2024) instead of one big question: good on
  some files (uav 0.77), poor on others (PROMISE p10 0.17–0.22).
- Fine-tuning Kev three times on contradiction data (on a cloud GPU): better on its own test split, worse on new
  files, because the datasets disagree on what counts as a contradiction. The original Kev is used.
- The larger Kev-9B did not fit in memory.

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
| **Mean** (10 files) | | 0.64 | **0.73** |

Precision and recall per file, and every report, are in [`results/scores.md`](results/scores.md) and
[`results/reports/`](results/reports/). "Plain Claude" is Claude reading the whole requirement list once (see
[`results/claude_baseline/`](results/claude_baseline/) for how and the caveats).

> **Note on the models.** Every model in this pipeline (Qwen3.5-9B, Kev-4B, gpt-oss-20b, MiniLM) is free and open,
> small enough to run on a 16 GB laptop, and used **as downloaded: none of them was trained or fine-tuned for this
> task**. Larger paid models, or models trained on requirement contradictions, would very likely score higher: plain
> Claude, a large paid model, already does (0.73 vs 0.64) without any pipeline around it. The numbers here show what
> is possible for free, offline, with no training.

What the numbers show:
- **Plain Claude is best on average.** For a small public document, a strong LLM reading everything at once is
  hard to beat. The pipelines' advantage is that they run offline and free (requirement documents are often
  confidential), and that every step can be inspected and measured on its own.
- One run proves little: gpt-oss's answers vary by about ±0.1 F1 between runs of the same file, and one pair
  changes recall by 5–8 points on these small answer keys.
- Compared with the formal approach (Prolog rules over extracted facts), this pipeline is better on 8 of 9 files
  (mean F1 0.63 vs 0.25); see [`formal/`](formal/README.md).
- The answer keys disagree on what counts as a contradiction. The S3CDA files (uav, worldvista) count
  near-duplicates ("shall" vs "must") as conflicts, which the LLM verifier is built to let pass.

Speed: about 7–10 s per requirement, mostly gpt-oss (~4.5 s per answer).

## Let Claude set it up

If you use [Claude Code](https://claude.com/claude-code), paste this into it (any folder):

```text
Clone https://github.com/konark2006/contradiction-detector, read its CLAUDE.md and follow it to set it up and open the web app.
```

Or, if you have already cloned or forked the repository, start Claude in its folder and say *"set this up"*
(`claude "set this up"`). Claude reads [`CLAUDE.md`](CLAUDE.md), the step-by-step instructions written for it:

1. checks the machine (Apple Silicon, memory, disk, Python);
2. installs the four small packages the app needs and **opens the web app in your browser** (about a minute);
3. starts the large downloads in the background with [`setup.sh`](setup.sh): the model libraries, gpt-oss-20b
   (about 10 GB) and Kev.

While the downloads run you can already browse every dataset and its saved result; a note in the corner says what
is still downloading, and **Run** works once it disappears. Claude tells you when it is done. After that you can
keep asking in plain words, for example *"run the pipeline on library"*, *"open the report of worldvista"* or
*"compare our result on etcs with plain Claude"*. It follows the rules in `CLAUDE.md`, such as running only one
model at a time.

## Setup by hand

Needs an Apple Silicon Mac (the models run with MLX), Python 3.12 or 3.13, [uv](https://docs.astral.sh/uv/), and
about 25 GB of disk for the models.

```bash
git clone https://github.com/konark2006/contradiction-detector.git && cd contradiction-detector
python3.13 -m venv .venv && source .venv/bin/activate
pip install fastapi uvicorn pydantic httpx    # enough for the web app
./setup.sh                                     # everything else: packages, gpt-oss-20b (~10 GB), Kev in ../kev
```

`setup.sh` installs `requirements.txt`, downloads `mlx-community/gpt-oss-20b-MXFP4-Q4` into
`models/gpt-oss-20b-mxfp4-q4`, clones [Kev](https://github.com/jaredpalmer/kev) next to this folder and runs
`uv sync --extra serve` there. It skips what is already done, so running it again is safe.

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
setup.sh                the large downloads (packages, gpt-oss-20b, Kev)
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

- Plain Claude is more accurate on average (0.73 vs 0.64 mean F1) when sending the documents to an API is allowed.
- The answer keys are small (8–26 conflicts) and disagree on what a contradiction is, so scores across datasets are
  not directly comparable, and single runs are noisy.
- Mac only as written (MLX). At 7–10 s per requirement, a 1,000-requirement document would take about 2–3 hours.

## Credits

- Kev: Jared Palmer, https://github.com/jaredpalmer/kev
- gpt-oss-20b: OpenAI (MLX conversion by mlx-community); Qwen3.5: Alibaba; MiniLM: Sentence-Transformers
- Datasets: Fazelnia et al. (RE'24 NLI dataset, CC-BY-4.0) and Malik et al. (S3CDA)
- The rule-candidate patterns were inspired by github.com/ParthAgrawal-07/AI-Requirements-Conflict-Detector
