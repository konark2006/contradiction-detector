#!/bin/bash
# Run the whole pipeline on one dataset (data/valid|others|uploads/<dataset>/docs/*.md|*.txt), one model at a time:
#   ./run_all.sh uav                 quick (default)
#   ./run_all.sh uav thorough        + Qwen's own opinion on the disputed pairs (slower)
#   ./run_all.sh uav fast            no Kev: topic groups, Prolog, DeBERTa and Judge 2 must agree (much faster)
#   ./run_all.sh uav pv              THE LATEST PIPELINE: Qwen proposes pairs, Kev gate, gpt-oss verifies
# Results: runs/<dataset>/report.md / .html / .json, the time of every step in runs/<dataset>/timing.tsv,
# and a score in runs/scores.md if the dataset has a gold.json (NO_SCORE=1: no score line, used by the web app).
# KEV_DIR: where the kev repository is (default: ../test_ckl/kev or ../kev). KEV_GATE=0: pv mode without the Kev gate. PY: the Python to use (default: python).
# TOPIC_GROUPS=0 skips the topic-group step in quick/thorough mode (the v7 pipeline as it was).
# JUDGE2=1 also runs Judge 2 (Gärtner's ALICE tree) in quick/thorough mode, for the "confirmed" label.
set -e
cd "$(dirname "$0")"
DS=${1:-small}
MODE=${2:-quick}
PY=${PY:-python}
KEV_DIR=${KEV_DIR:-$( [ -d ../test_ckl/kev ] && echo ../test_ckl/kev || echo ../kev )}
P=pipeline

# the dataset folder: data/valid/<name> (published datasets), data/others/<name> (ours) or data/uploads/<name> (web app)
DATA=data/uploads/$DS; for F in valid others; do [ -d data/$F/$DS ] && DATA=data/$F/$DS; done
mkdir -p runs/$DS
rm -f runs/$DS/checked.json runs/$DS/doc_llm.json
TIMING=runs/$DS/timing.tsv
printf "step\tseconds\n" > $TIMING
START=$(date +%s)
timed() {   # timed <name> <command...>: run a step and note how long it took (model loading included)
  local name=$1; shift
  local t0=$(date +%s)
  "$@"
  printf "%s\t%s\n" "$name" $(( $(date +%s) - t0 )) >> $TIMING
}

timed split      $PY $P/split.py $DS                # 1. documents -> requirements (one per sentence)
if [ "$MODE" = pv ]; then
  # VERIFIER: the model that checks each proposed pair (default gpt-oss-20b if downloaded, otherwise Qwen itself)
  VERIFIER=${VERIFIER:-$( [ -d models/gpt-oss-20b-mxfp4-q4 ] && echo models/gpt-oss-20b-mxfp4-q4 || echo qwen )}
  rm -f runs/$DS/pv_qwen.json
  if [ "$VERIFIER" = qwen ]; then
    timed propose_verify $PY $P/propose_verify.py $DS ${K:-3}            # Qwen proposes and verifies
  else
    timed propose env PV_VERIFY=0 $PY $P/propose_verify.py $DS ${K:-3}   # Qwen proposes (topic groups)
    # Kev gate (decision model, default; KEV_GATE=0 switches it off): Kev-4B scores every candidate in one pass
    # (~0.3 s per pair); pairs with P(contradicts) < KEV_T are not sent to gpt-oss. Lossless on all 5 files tested,
    # 15-42% fewer gpt-oss answers. Kev runs alone (gpt-oss is started after it is stopped).
    rm -f runs/$DS/kev_scores.json
    if [ "${KEV_GATE:-1}" = 1 ] && [ -d "$KEV_DIR" ]; then
      t0=$(date +%s)
      (cd "$KEV_DIR" && uv run --extra serve python "$OLDPWD/tools/kev_serve_lowmem.py" --run jaredpalmer/kev-4b \
        --port 8009) > runs/kev_server.log 2>&1 &
      for i in $(seq 1 300); do grep -q "Uvicorn running" runs/kev_server.log 2>/dev/null && break; sleep 1; done
      printf "kev_start\t%s\n" $(( $(date +%s) - t0 )) >> $TIMING
      timed kev_gate $PY tools/kev_score.py $DS
      pkill -f kev_serve_lowmem || true; sleep 3
    fi
    if [ -f runs/$DS/kev_scores.json ]; then GATE=${KEV_T:-0.02}; else GATE=0; fi
    timed verify env KEV_T=$GATE $PY tools/reverify.py $DS $VERIFIER low   # the verifier checks each pair
  fi
  timed report         $PY $P/report_pv.py $DS
  TOTAL=$(( $(date +%s) - START )); printf "total\t%s\n" $TOTAL >> $TIMING
  echo "time: $(awk -F'\t' 'NR>1 && $1!="total" {printf "%s %ss · ", $1, $2}' $TIMING)total $((TOTAL / 60)) min $((TOTAL % 60)) s"
  if [ -f $DATA/gold.json ] && [ -z "$NO_SCORE" ]; then $PY $P/score_report.py $DS "${LABEL:-pv} ($((TOTAL / 60)) min $((TOTAL % 60)) s)"; fi
  exit 0
fi
timed candidates $PY $P/candidates.py $DS 0.3       # 2. pairs about the same thing (MiniLM >= 0.3 or same component)
timed deberta    $PY $P/screen_nli.py $DS           # 3. DeBERTa screens every pair
timed facts      $PY $P/facts.py $DS                #    Qwen writes one fact card per sentence (cached)
if [ "$MODE" = fast ] || [ "${TOPIC_GROUPS:-1}" = 1 ]; then
  timed topic_groups $PY $P/doc_llm.py $DS          #    Qwen reads whole topic groups at once
fi

if [ "$MODE" = fast ]; then
  timed prolog       $PY $P/prolog_check.py $DS     # 6. Prolog rules over the fact cards
  timed select       $PY $P/select_fast.py $DS      # 5. no Kev: the pairs any cheap signal suggests
  timed text_rules   $PY $P/text_rules.py $DS       #    text logic rules
  timed judge2       $PY $P/alice_faithful.py $DS   # 8. Judge 2: Gärtner's ALICE tree (Qwen)
  timed report       $PY $P/report_fast.py $DS      # 9. report: two or more checks must agree
else
  # 4. start the Kev server if it is not running, and wait until it answers
  t0=$(date +%s)
  if ! curl -s -o /dev/null http://127.0.0.1:8009/docs; then
    (cd "$KEV_DIR" && uv run --extra serve python -m kev.serve --run jaredpalmer/kev-4b --port 8009) > runs/kev_server.log 2>&1 &
    until curl -s -o /dev/null http://127.0.0.1:8009/docs; do sleep 2; done
  fi
  printf "kev_start\t%s\n" $(( $(date +%s) - t0 )) >> $TIMING
  timed kev_screen $PY $P/screen_kev.py $DS         #    Kev screens the pairs DeBERTa did not clear
  timed router     $PY $P/router.py $DS 0.8         # 5. Kev + DeBERTa: which pairs look like contradictions
  timed prolog     $PY $P/prolog_check.py $DS       # 6. Prolog rules over the fact cards
  timed judge1     $PY $P/alice.py $DS              # 7. Judge 1: our ALICE questions, answered by Kev
  timed text_rules $PY $P/text_rules.py $DS         #    text logic rules (operator flip, only-list, ...)
  pkill -f "python -m kev.serve" || true            #    free the memory for Qwen
  # 8. Judge 2 (Gärtner's original ALICE tree, Qwen) is off by default: it never changes which pairs are
  #    reported (Judge 1 >= 0.40 decides), only the "confirmed" label. JUDGE2=1 turns it back on.
  rm -f runs/$DS/alice_faithful.json
  if [ "${JUDGE2:-0}" = 1 ]; then timed judge2 $PY $P/alice_faithful.py $DS; fi
  if [ "$MODE" = thorough ]; then
    timed judge_llm $PY $P/judge_llm.py $DS         #    optional: Qwen's own opinion on the disputed pairs
    timed report    $PY $P/report.py $DS thorough   # 9. report
  else
    timed report    $PY $P/report.py $DS
  fi
fi
TOTAL=$(( $(date +%s) - START ))
printf "total\t%s\n" $TOTAL >> $TIMING
echo "time: $(awk -F'\t' 'NR>1 && $1!="total" {printf "%s %ss · ", $1, $2}' $TIMING)total $((TOTAL / 60)) min $((TOTAL % 60)) s"
if [ -f $DATA/gold.json ]; then $PY $P/score_report.py $DS "${LABEL:-v7 $MODE} ($((TOTAL / 60)) min $((TOTAL % 60)) s)"; fi
