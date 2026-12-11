#!/bin/bash
# Run the whole pipeline on one dataset (data/<dataset>/docs/*.md|*.txt), one model at a time:
#   ./run_all.sh uav                 quick (default)
#   ./run_all.sh uav thorough        + Qwen's own opinion on the disputed pairs (slower)
# Results: runs/<dataset>/report.md / .html / .json, and a score in runs/scores.md if data/<dataset>/gold.json exists.
# KEV_DIR: where the kev repository is (default: ../kev). PY: the Python to use (default: python).
set -e
cd "$(dirname "$0")"
DS=${1:-small}
MODE=${2:-quick}
PY=${PY:-python}
KEV_DIR=${KEV_DIR:-../kev}
P=pipeline

$PY $P/split.py $DS                    # 1. documents -> requirements (one per sentence)
$PY $P/candidates.py $DS 0.3           # 2. pairs about the same thing (MiniLM similarity >= 0.3 or same component)
$PY $P/screen_nli.py $DS               # 3. DeBERTa screens every pair
$PY $P/facts.py $DS                    #    Qwen writes one fact card per sentence (cached)

# 4. start the Kev server if it is not running, and wait until it answers
if ! curl -s -o /dev/null http://127.0.0.1:8009/docs; then
  mkdir -p runs
  (cd "$KEV_DIR" && uv run --extra serve python -m kev.serve --run jaredpalmer/kev-4b --port 8009) > runs/kev_server.log 2>&1 &
  until curl -s -o /dev/null http://127.0.0.1:8009/docs; do sleep 2; done
fi
$PY $P/screen_kev.py $DS               #    Kev screens the pairs DeBERTa did not clear
$PY $P/router.py $DS 0.8               # 5. Kev + DeBERTa: which pairs look like contradictions
$PY $P/prolog_check.py $DS             # 6. Prolog rules over the fact cards
$PY $P/alice.py $DS                    # 7. Judge 1: our ALICE questions, answered by Kev
$PY $P/text_rules.py $DS               #    text logic rules (operator flip, only-list, opposite conditions, duplicates)
pkill -f "python -m kev.serve" || true #    free the memory for Qwen
$PY $P/alice_faithful.py $DS           # 8. Judge 2: Gärtner's original ALICE tree (Qwen)
if [ "$MODE" = thorough ]; then
  $PY $P/judge_llm.py $DS              #    optional: Qwen's own opinion on the disputed pairs
  $PY $P/report.py $DS thorough        # 9. report
else
  $PY $P/report.py $DS
fi
if [ -f data/$DS/gold.json ]; then $PY $P/score_report.py $DS "${LABEL:-v7 $MODE}"; fi
