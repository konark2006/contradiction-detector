# Instructions for Claude: set up and open the contradiction detector

This repository finds contradictions between software requirements with local models (see README.md).
When the user asks you to set it up, run it or open the app, follow these steps in order. The goal: **the web app
is open in the browser within a minute or two, while the large downloads continue in the background.** Keep the
user informed in short sentences.

## 1. Check the machine (a few seconds)

- `uname -m` must print `arm64` (a Mac with Apple Silicon; the models run with MLX). Otherwise stop and tell the user.
- Memory: `sysctl -n hw.memsize` (16 GB or more). Disk: `df -h .`; the setup needs about 25 GB free. If there is
  less, tell the user before step 4.
- Python 3.11–3.13: use the first that exists of `python3.13`, `python3.12`, `python3.11`. If none:
  `brew install python@3.13`.
- `uv --version`; if missing: `brew install uv`.

## 2. Small install, just for the app (under a minute)

```bash
python3.13 -m venv .venv            # or the python found above
.venv/bin/pip install -q fastapi==0.141.1 uvicorn==0.53.0 pydantic==2.13.5 httpx==0.28.1
```

## 3. Start the app and open it (right away)

If something already listens on port 8000 (`lsof -ti :8000`), ask the user before stopping it. Then start the app
**in the background** (it keeps running):

```bash
.venv/bin/python app.py             # background; serves http://127.0.0.1:8000
```

Wait until `curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:8000/` prints 200, then `open http://127.0.0.1:8000`.
Tell the user: the app is open; every dataset and its saved result can be browsed now; a banner at the top says what
is still downloading, and **Run** works once it disappears.

## 4. The large downloads (background, 10–30 minutes)

Tell the user this downloads about 12 GB (model libraries, gpt-oss-20b ~10 GB, and Kev), then start **in the
background**:

```bash
./setup.sh > setup.log 2>&1         # background; skips whatever is already done
```

Do not wait in silence: tell the user it is running and that you will report when it is done. When it ends, check
the last line of `setup.log` (`SETUP DONE`) and `curl -s http://127.0.0.1:8000/api/setup` (`"ready": true`), then
tell the user they can press **Run** (Datasets → **Run ▸** → **Start run**; `small` is the quickest, about 3
minutes; the first run also downloads Qwen3.5-9B, about 5 GB). If it failed, show the error from `setup.log` and fix
it (running `./setup.sh` again is safe).

## Rules while working here

- **One model at a time.** On a 16 GB Mac, Qwen, Kev and gpt-oss do not fit together; two at once has frozen the
  machine before. Never start a run or a model while one is running (the app queues jobs for this reason).
- Start dataset runs only when the user asks. Outside the app: `./run_all.sh <dataset>` (report in
  `runs/<dataset>/report.md`).
- Stop the app by its process id (`kill $(lsof -ti :8000)`), never with `pkill -f`.
- Kev uses port 8009. If it is busy, ask before stopping what uses it.
- Do not send the requirement documents to any online service. `tools/claude_baseline.py` sends them to the
  Anthropic API; use it only if the user asks and has set `ANTHROPIC_API_KEY`.

## Where things are

- `README.md` overview and results; `docs/pipeline.md` every step explained; `docs/approach.pdf` how the project got
  here.
- `run_all.sh` runs the pipeline; `app.py` + `web/index.html` are the web app; `setup.sh` the large downloads.
- `formal/` is an earlier approach (Prolog rules), kept for comparison; it is not part of the app.
