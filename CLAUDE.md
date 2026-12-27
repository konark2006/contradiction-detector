# Instructions for Claude: set up and run the contradiction detector

This repository finds contradictions between software requirements with local models (see README.md).
When the user asks you to "set it up", "run the app" or similar, follow these steps in order. Check each step
before going to the next, and tell the user briefly what you did.

## 0. Check the machine

- It must be a Mac with Apple Silicon (`uname -m` prints `arm64`). The models run with MLX, which needs this.
  On any other machine, stop and tell the user.
- At least 16 GB of memory (`sysctl -n hw.memsize`) and about 25 GB of free disk (`df -h .`). If there is less
  disk, tell the user before downloading anything.
- Python 3.12 or 3.13 (`python3.13 --version` or `python3.12 --version`). If missing: `brew install python@3.13`.
- `uv` (`uv --version`). If missing: `brew install uv`.
- `hf` (the Hugging Face CLI) comes with step 1.

## 1. Python environment

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt "huggingface_hub[cli]"
```

Use `.venv/bin/python` for every later Python command.

## 2. Models

Tell the user that this downloads about 10 GB, then:

```bash
.venv/bin/hf download mlx-community/gpt-oss-20b-MXFP4-Q4 --local-dir models/gpt-oss-20b-mxfp4-q4
```

Skip it if `models/gpt-oss-20b-mxfp4-q4/config.json` already exists. Qwen3.5-9B and MiniLM download by themselves
the first time a run uses them.

## 3. Kev (the decision model used as a gate)

```bash
[ -d ../kev ] || git clone https://github.com/jaredpalmer/kev.git ../kev
(cd ../kev && uv sync --extra serve)
```

If the user keeps Kev somewhere else, set `KEV_DIR` to that path when starting the app or a run.

## 4. Start the web app

Start it in the background and wait until it answers:

```bash
.venv/bin/python app.py          # serves http://127.0.0.1:8000
curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8000/   # 200 when ready
open http://127.0.0.1:8000
```

Tell the user the address. In the app: **Datasets** → pick one → **Run ▸** → **Start run**; or **New run** →
**Upload your own**. Saved results of every dataset can be opened without running any model.

## 5. Running a dataset (only when the user asks)

A run loads large models and takes 3–15 minutes. Start one only when the user asks for it:

```bash
./run_all.sh small        # the quickest dataset (about 3 minutes)
```

The report is in `runs/<dataset>/report.md`; the score against the answer key is printed at the end.

## Rules while working here

- **One model at a time.** On a 16 GB Mac, Qwen, Kev and gpt-oss do not fit together, and running two at once has
  frozen the machine before. Never start a second run, or a model, while one is running. The app queues jobs for
  this reason.
- Do not start dataset runs, model downloads or Kev unless the user asked for them (step 2 is part of setup).
- Stop the app by its process id (`kill $(lsof -ti :8000)`), not with `pkill -f`, which can match other processes.
- Kev uses port 8009. If it is busy, ask before stopping what is using it.
- Do not send the requirement documents to any online service. `tools/claude_baseline.py` sends them to the
  Anthropic API; use it only if the user asks and has set `ANTHROPIC_API_KEY`.

## Where things are

- `README.md`: overview, results, manual setup; `docs/pipeline.md`: every step explained; `docs/approach.pdf`: how
  the project got here.
- `run_all.sh` runs the pipeline; `app.py` + `web/index.html` are the web app.
- `formal/` is a separate, earlier approach (Prolog rules) kept for comparison; it is not part of the app.
