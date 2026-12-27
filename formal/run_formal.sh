#!/bin/bash
# The formal approach on one dataset: Qwen writes a fact card per requirement, Prolog rules decide.
#   formal/run_formal.sh uav          -> runs/uav-formal/report.md (+ a score if the dataset has an answer key)
# Needs SWI-Prolog (brew install swi-prolog). Fact cards are cached in formal/facts_cache.json, so Qwen only runs
# for sentences it has not seen. PY: the Python to use (default: python).
set -e
cd "$(dirname "$0")/.."
DS=${1:-small}
PY=${PY:-python}
export OUT_SUFFIX=-formal          # write to runs/<dataset>-formal, never over the main pipeline's results
$PY pipeline/split.py $DS          # 1. documents -> requirements (the same step as the main pipeline)
$PY formal/facts.py $DS            # 2. Qwen: one fact card per requirement
$PY formal/prolog_check.py $DS     # 3. Prolog rules over the fact cards
$PY formal/report_formal.py $DS    # 4. report
DATA=data/uploads/$DS; for F in valid others; do [ -d data/$F/$DS ] && DATA=data/$F/$DS; done
if [ -f $DATA/gold.json ]; then $PY pipeline/score_report.py $DS formal; fi
