#!/bin/bash
# Find contradictions in one dataset (data/valid|others|uploads/<dataset>/docs/*.md|*.txt). Models run one at a time:
# Qwen proposes pairs, the Kev gate drops the clearly fine ones, gpt-oss verifies the rest.
#   ./run_all.sh <dataset>
# (The formal approach we tried is in formal/, with its own script and README.)
#
# Results: runs/<dataset>/report.md / .html / .json, step times in timing.tsv,
# and a score line in runs/scores.md if the dataset has an answer key (gold.json).
# Settings (environment variables):
#   KEV_DIR    where the kev repository is (default: ../test_ckl/kev or ../kev)
#   KEV_GATE=0 run the LLM pipeline without the Kev gate      KEV_T  the gate threshold (default 0.02)
#   K          Qwen's readings per topic group (default 3)    PY     the Python to use (default: python)
#   NO_SCORE=1 no score line (used by the web app)
set -e
cd "$(dirname "$0")"
DS=${1:-small}
PY=${PY:-python}
KEV_DIR=${KEV_DIR:-$( [ -d ../test_ckl/kev ] && echo ../test_ckl/kev || echo ../kev )}
P=pipeline

# the dataset folder: data/valid/<name> (published), data/others/<name> (ours) or data/uploads/<name> (web app)
DATA=data/uploads/$DS; for F in valid others; do [ -d data/$F/$DS ] && DATA=data/$F/$DS; done
export OUT_SUFFIX=
RUN=runs/$DS
mkdir -p $RUN
TIMING=$RUN/timing.tsv
printf "step\tseconds\n" > $TIMING
START=$(date +%s)
timed() {   # timed <name> <command...>: run a step and note how long it took (model loading included)
  local name=$1; shift
  local t0=$(date +%s)
  "$@"
  printf "%s\t%s\n" "$name" $(( $(date +%s) - t0 )) >> $TIMING
}

timed split $PY $P/split.py $DS                      # 1. documents -> requirements (one per sentence)

# 2. Qwen proposes pairs that could conflict (topic groups, 3 readings) + pairs from simple text rules
rm -f $RUN/pv_qwen.json
timed propose env PV_VERIFY=0 $PY $P/propose_verify.py $DS ${K:-3}
# 3. Kev gate: Kev-4B scores every candidate (~0.3 s per pair); pairs below KEV_T are not sent to gpt-oss.
#    Kev runs alone: it is stopped before gpt-oss starts.
rm -f $RUN/kev_scores.json
if [ "${KEV_GATE:-1}" = 1 ] && [ -d "$KEV_DIR" ]; then
  t0=$(date +%s)
  (cd "$KEV_DIR" && uv run --extra serve python "$OLDPWD/tools/kev_serve_lowmem.py" --run jaredpalmer/kev-4b \
    --port 8009) > runs/kev_server.log 2>&1 &
  for i in $(seq 1 300); do grep -q "Uvicorn running" runs/kev_server.log 2>/dev/null && break; sleep 1; done
  printf "kev_start\t%s\n" $(( $(date +%s) - t0 )) >> $TIMING
  timed kev_gate $PY tools/kev_score.py $DS
  pkill -f kev_serve_lowmem || true; sleep 3
fi
if [ -f $RUN/kev_scores.json ]; then GATE=${KEV_T:-0.02}; else GATE=0; fi
# 4. gpt-oss-20b checks each remaining pair (needs models/gpt-oss-20b-mxfp4-q4, see README)
timed verify env KEV_T=$GATE $PY tools/reverify.py $DS models/gpt-oss-20b-mxfp4-q4 low
timed report $PY $P/report_pv.py $DS               # 5. report

TOTAL=$(( $(date +%s) - START ))
printf "total\t%s\n" $TOTAL >> $TIMING
echo "time: $(awk -F'\t' 'NR>1 && $1!="total" {printf "%s %ss · ", $1, $2}' $TIMING)total $((TOTAL / 60)) min $((TOTAL % 60)) s"
if [ -f $DATA/gold.json ] && [ -z "$NO_SCORE" ]; then
  $PY $P/score_report.py $DS "pv ($((TOTAL / 60)) min $((TOTAL % 60)) s)"
fi
