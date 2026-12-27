#!/usr/bin/env bash
# The slow part of the setup: model libraries, gpt-oss-20b (~10 GB) and Kev. Safe to run again: done steps are skipped.
# The web app can already be open while this runs (see CLAUDE.md); "Run" works once it has finished.
#   ./setup.sh            (expects .venv from:  python3 -m venv .venv && .venv/bin/pip install fastapi uvicorn pydantic httpx)
set -euo pipefail
cd "$(dirname "$0")"
PY=.venv/bin/python
KEV_DIR=${KEV_DIR:-../kev}

echo "[1/3] Python packages (torch, MLX, transformers)"
$PY -m pip install -q -r requirements.txt "huggingface_hub[cli]"

echo "[2/3] gpt-oss-20b (about 10 GB)"
if [ -f models/gpt-oss-20b-mxfp4-q4/config.json ] && ! ls models/gpt-oss-20b-mxfp4-q4/.cache/huggingface/download/*.incomplete >/dev/null 2>&1; then
  echo "      already there"
else
  .venv/bin/hf download mlx-community/gpt-oss-20b-MXFP4-Q4 --local-dir models/gpt-oss-20b-mxfp4-q4
fi

echo "[3/3] Kev (decision model used as the gate) in $KEV_DIR"
[ -d "$KEV_DIR" ] || git clone -q https://github.com/jaredpalmer/kev.git "$KEV_DIR"
(cd "$KEV_DIR" && uv sync -q --extra serve)

echo "SETUP DONE: the pipeline can run (Qwen and MiniLM download on the first run)."
