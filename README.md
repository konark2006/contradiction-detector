# Contradiction detector for requirements

A local prototype that reads software requirement documents and reports pairs of requirements that contradict
each other, with citations (file, line) and the reason each pair was flagged. It runs on a 16 GB Apple Silicon
MacBook with free models only, one model at a time, and nothing leaves your machine.

Built for Constructor Student Labs, Topic 7. More to read:
- [`docs/pipeline.md`](docs/pipeline.md): the latest pipeline, step by step, with one example pair followed through;
- [`docs/speed_plan.md`](docs/speed_plan.md): every speed-up we tried, and which ones were kept;
- [`docs/pipeline_v7.md`](docs/pipeline_v7.md) and [`docs/demo_final.pdf`](docs/demo_final.pdf): the older v7
  pipeline (DeBERTa, Prolog, two ALICE judges) and how the prototype evolved;
- [`results/claude_baseline/`](results/claude_baseline/): the comparison with simply asking Claude.

## How it works

```
documents
  1. split       one requirement per sentence, with file and line                    no model
  2. propose     MiniLM topic groups -> Qwen3.5-9B lists every pair that COULD conflict (3 readings)
                 + near-copies, close neighbours with "only/never", different numbers for the same thing
  3. Kev gate    Kev-4B (a decision model) scores each pair; P(contradicts) < 0.02 is not checked further
  4. verify      gpt-oss-20b must find ONE behaviour that satisfies both; none = contradiction
  5. report      confirmed / likely / worth a look; text rules decide the clear cases
```

[`docs/pipeline.md`](docs/pipeline.md) explains every step. The web app also has a "How it works" tab with an
animated walk-through.

## Results

F1 against the answer keys (saved runs of the latest pipeline; the files were split once into dev / test /
unseen, see [`docs/pipeline.md`](docs/pipeline.md#dev-and-test-files)):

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
| etcs | unseen | 0.33 | 0.37 |
| worldvista | unseen | 0.50 | **0.69** |
| **Mean** | | 0.64 | **0.73** |

worldvista was run once with the Kev gate from the web app (13 min 10 s; precision 0.73, recall 0.38).
**pure** (S3CDA) was also run once (F1 0.38, precision 0.83, recall 0.25; Claude 0.71) and then removed from the
app: its answer key counts near-duplicates ("stored" vs "replicated", "shall" vs "must") as conflicts, which our
verifier is built to let pass. Its data is kept in `data/excluded/pure`; leaving it in, the mean is 0.61 vs 0.73.

"Plain Claude" is Claude (Opus 5.5) reading the whole requirement list once and listing every contradiction (one
exploratory run per file, see the caveats in [`results/claude_baseline/`](results/claude_baseline/)). gpt-oss's
answers vary by about ±0.1 F1 between runs of the same file.

**The Kev gate** (the decision-model step) makes the slow verifier ask fewer questions without losing real
conflicts. Offline, on the saved candidates, it skipped 15–42% of the pairs on five files and lost none. Live runs:

| File | Without the gate | With the Kev gate |
|---|---|---|
| promise-p10 | verify 600 s, F1 0.52 | verify 515 s + Kev 33 s, F1 0.56 |
| library | 12 min 52 s, F1 0.86 | 10 min 21 s (Kev loaded beforehand), F1 0.88 |
| coffee | 4 min 4 s, F1 0.68 | 4 min 7 s, F1 0.68 |

Speed: about 7 seconds per requirement (5–12 s), mostly gpt-oss (~4.5 s per answer). The older v7 pipeline took
9 min 1 s on promise-p10 for F1 0.22.

**Compared with just asking an LLM.** For a small, public document a strong LLM is a good choice: plain Claude is
more precise and better on average. What this pipeline adds: it runs **offline and free** (requirement documents
are often confidential); it is **traceable** (each finding shows which readings proposed it, Kev's score, gpt-oss's
reason, file and line); and each part can be **measured** on its own.

## Setup

Needs an Apple Silicon Mac (the models run with MLX), Python 3.12 or 3.13 and [uv](https://docs.astral.sh/uv/).
SWI-Prolog is only needed for the older v7 pipeline.

```bash
# 1. this repository
git clone <this repository> contradiction-detector && cd contradiction-detector
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. the verifier, gpt-oss-20b for MLX (about 10 GB)
hf download mlx-community/gpt-oss-20b-MXFP4-Q4 --local-dir models/gpt-oss-20b-mxfp4-q4

# 3. Kev (https://github.com/jaredpalmer/kev), next to this folder: ../kev
git clone https://github.com/jaredpalmer/kev.git ../kev
(cd ../kev && uv sync --extra serve)
```

The first Kev start merges its weights and saves them in `~/.cache/kev-merged/` (about 2 minutes and 8.4 GB of
disk, once); later starts take about 5 seconds.

If Kev is somewhere else, set `KEV_DIR=/path/to/kev`. The pipeline starts the Kev server on port 8009 by
itself and stops it before gpt-oss starts. Without Kev, the pipeline still runs, just without the gate.

The other models download from Hugging Face the first time they are used:
- `sentence-transformers/all-MiniLM-L6-v2` (topic groups)
- `mlx-community/Qwen3.5-9B-MLX-4bit` (proposer)
- `jaredpalmer/kev-4b` (the Kev gate, through the Kev repository)
- `cross-encoder/nli-deberta-v3-large` (only for the older v7 pipeline)

## Run it

### Web app

```bash
source .venv/bin/activate
python app.py                    # then open http://127.0.0.1:8000
```

- **Home**: the results per dataset (ours vs plain Claude) and the pipeline at a glance.
- **New run**: press **Load Kev** first (optional; it prepares Kev so the run doesn't wait for it). Then pick one of
  our datasets (*Valid*: published, with an answer key; *Others*: made by us), or upload your own `.md` / `.txt`
  files. "Reuse saved answers" reuses gpt-oss answers to the same questions from an earlier run (same result, faster).
- **Job queue**: every job with a live progress bar, its current step, counts and the time left. Jobs run one after
  another; a waiting job can be removed and a running one stopped.
- **Report**: the findings with both requirements, file and line, Kev's score and gpt-oss's reason; the score
  against the answer key when there is one; downloads as HTML, Markdown or JSON. "Saved result" on a dataset card
  opens the last saved run without starting any model.
- **How it works**: an animated walk-through of the pipeline.

Kev and Qwen don't fit in memory together, so a run pauses a loaded Kev while Qwen reads and starts it again (in
about 5 s) for the gate.

### Command line

```bash
source .venv/bin/activate
./run_all.sh library pv          # the latest pipeline
KEV_GATE=0 ./run_all.sh library pv   # without the Kev gate
./run_all.sh uav quick           # the older v7 pipeline (quick / thorough)
```

Outputs:
- the report: `runs/<dataset>/report.md`, `report.html` and `report.json`;
- the time of every step: `runs/<dataset>/timing.tsv`;
- the score, when the dataset has a `gold.json`: printed (with every miss and false alarm) and added to `runs/scores.md`.

To run your own documents from the command line, put them in `data/others/<name>/docs/` and run
`./run_all.sh <name> pv`. One requirement per sentence works best; headings (`#`) and bullets are handled.

### With Claude

- **Let Claude Code set it up and run it:** clone this repository, run `claude` in the folder and ask, for
  example: "Set this up following the README and run it on data/valid/worldvista." The hardware needs stay the same
  (Apple Silicon Mac, about 9 GB of models).
- **Run the plain-LLM baseline on the same answer keys:**
  ```bash
  pip install anthropic
  export ANTHROPIC_API_KEY=...
  python tools/claude_baseline.py library --runs 3
  ```
  This sends the requirement texts to Anthropic's API (fine for the public datasets here, not for confidential
  documents). It prints precision, recall and F1 per run and adds them to `runs/scores.md`.

## Datasets

There is no large, standard benchmark for contradictions in requirements: the public data in this field is a
handful of small, labelled projects. Two sources are used here.

**RE'24 NLI dataset** (main test data). Fazelnia, Koscinski, Herzog and Mirakhorli, "Lessons from the Use of
Natural Language Inference (NLI) in Requirements Engineering Tasks", IEEE International Requirements Engineering
Conference (RE) 2024. Data: [Zenodo 11000349](https://zenodo.org/records/11000349), CC-BY-4.0, task 3
(conflicting requirements). Real requirement lists with hand-labelled conflicting pairs. The original spreadsheet
is in `data/re24_source/`; `tools/make_re24.py` rebuilds the datasets below from it.

**S3CDA conflict data** (Malik, Cevik, Parikh and Basar; see
[S3CDA](https://arxiv.org/abs/2206.13690) and
[Transfer learning for conflict and duplicate detection in software requirement pairs](https://arxiv.org/abs/2301.03709)).
Every pair of requirements of a public specification is labelled conflict or neutral. Most conflicts were made by
the authors as small edits of real requirements. The UAV, WorldVista, PURE and OPENCOSS sets are the ones most
used in later work on requirement-conflict detection. Our copy came from a public mirror of the data
(`dataset.zip`); the source is the papers above.

The datasets are in two folders: `data/valid/` holds the published datasets (with a source and an answer key),
`data/others/` the ones we made. Files run from the web app go to `data/uploads/` (not part of the repository).

| Folder | Source | Requirements | Answer key | Role |
|---|---|---|---|---|
| `data/valid/uav` | S3CDA, UAV | 115 | 17 conflicts | dev |
| `data/valid/promise-p2` | RE'24, PROMISE project 2 | 65 | 13 conflicts | dev |
| `data/valid/broker` | RE'24, Broker | 45 | 13 conflicts | dev |
| `data/valid/promise-p6` | RE'24, PROMISE project 6 | 95 | 15 conflicts | test |
| `data/valid/promise-p10` | RE'24, PROMISE project 10 | 68 | 13 conflicts | test |
| `data/valid/library` | RE'24, Library | 118 | 20 conflicts | test |
| `data/valid/coffee` | RE'24, CoffeeMachine | 20 | 26 conflicts | unseen |
| `data/valid/etcs` | RE'24, ETCS | 75 | 22 conflicts | unseen |
| `data/valid/worldvista` | S3CDA, first half of WorldVista | 75 | 21 conflicts | unseen |
| `data/excluded/pure` | S3CDA, PURE (THEMAS) | 67 | 20 conflicts | unseen, run once, removed from the app (see Results) |
| `data/others/small` | hand-written food-delivery example (7 documents, with 5 "traps") | 20 | 8 conflicts | dev |

Notes: in CoffeeMachine two requirements have identical text and are merged, so 28 labelled pairs become 26.
PROMISE p2, p6, p10 and Broker were used as training data in a Kev fine-tuning experiment that was dropped
(see `docs/demo_final.pdf`); the pipeline here uses the original Kev-4B, which never saw them.

`data/facts_cache.json` holds Qwen's fact cards for the older v7 pipeline (the latest pipeline does not use them).

## Layout

```
app.py              web app (FastAPI): datasets, job queue, live progress, Kev button
run_all.sh          the whole pipeline on one dataset (pv = the latest pipeline)
web/index.html      the web page (plain HTML, CSS and JavaScript)
pipeline/           split.py, propose_verify.py (step 2), rule_candidates.py, text_rules.py, report_pv.py (step 5),
                    score_report.py, common.py (shared settings); the v7 steps are here too
tools/              kev_score.py + kev_serve_lowmem.py (step 3), reverify.py (step 4), make_re24.py (builds the
                    RE'24 datasets), claude_baseline.py; experiments/ holds options we tested and rejected
data/valid, others  the datasets (see "Datasets"); data/re24_source: the RE'24 spreadsheet
results/            the plain-Claude comparison, and the v7 reports
docs/               pipeline.md (step by step), speed_plan.md, the v7 write-up
```

## Limitations

- Precision is moderate on some files (promise-p6, etcs: F1 0.33). Many false alarms are pairs about the same
  thing that the answer key does not count as a conflict.
- Plain Claude is better on average (0.73 vs 0.65 mean F1) when sending the document to an API is allowed.
- Answer keys disagree on what counts as a contradiction, so scores across datasets aren't directly comparable.
- gpt-oss's answers vary between runs (about ±0.1 F1 on one file).
- Mac-only as written (MLX), and about 7 s per requirement: a 1,000-requirement document would take about 2 hours.

## Credits

- Kev: Jared Palmer, https://github.com/jaredpalmer/kev
- ALICE: A. E. Gärtner and D. Göhlich, "Automated requirement contradiction detection through formal logic and
  LLMs", Automated Software Engineering, 2024; and Gärtner's PhD thesis, TU Berlin, 2024
- Datasets: Fazelnia et al. (RE'24 NLI dataset, CC-BY-4.0) and Malik et al. (S3CDA), see "Datasets"
- gpt-oss-20b: OpenAI (MLX conversion: mlx-community)
- Qwen3.5: Alibaba
- MiniLM and the DeBERTa NLI cross-encoder (v7): Sentence-Transformers / Microsoft
