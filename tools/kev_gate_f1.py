"""F1 and run time with and without the Kev gate, on the same saved gpt-oss answers (no model is started).

The gate only removes pairs before gpt-oss is asked, so "with the gate" = the saved answers with every pair whose
Kev score is under the threshold treated as not asked. This isolates the gate's effect from gpt-oss's run-to-run
noise (about +-0.1 F1). Needs runs/<ds>/pv.json and runs/<ds>/kev_scores.json.
Time (estimated, in seconds) = Qwen's measured propose time + 12 s loading gpt-oss + 4.5 s per gpt-oss answer;
with the gate also + 6 s starting Kev + Kev's measured scoring time, and fewer gpt-oss answers.
  python tools/kev_gate_f1.py            -> results/kev_gate/f1.json (shown on the web app's Home page)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import data_dir, load, pair_key  # noqa: E402
from report_pv import decide  # noqa: E402

THRESHOLD = 0.02
SECONDS_PER_ANSWER = 4.5     # one gpt-oss answer (measured on the saved runs)
GPT_OSS_LOAD = 12            # loading gpt-oss
KEV_START = 6                # starting Kev from its saved merged weights


def f1(found, gold):
    correct = len(found & gold)
    precision = correct / len(found) if found else 0.0
    recall = correct / len(gold) if gold else 0.0
    return round(2 * precision * recall / (precision + recall), 2) if precision + recall else 0.0


def main():
    results = {}
    for run in sorted((ROOT / "runs").iterdir()):
        ds = run.name
        if not (run / "kev_scores.json").exists() or not (run / "pv.json").exists():
            continue
        if not (data_dir(ds) / "gold.json").exists() or "uploads" in data_dir(ds).parts:
            continue                                  # no answer key, or a web-app job (a copy of a dataset)
        rows = load(run / "pv.json")["results"]
        kev = load(run / "kev_scores.json")["scores"]
        gated = [r for r in rows if kev.get(f"{r['a']}|{r['b']}", 1.0) < THRESHOLD]
        if gated and all(r["raw_ab"] is None for r in gated):
            continue                                  # run WITH the gate: no "without Kev" answers to compare
        gold = {pair_key(g["a"], g["b"]) for g in load(data_dir(ds) / "gold.json")["contradictions"]}
        without, with_gate, answers, skipped = set(), set(), 0, 0
        for row in rows:
            key = pair_key(row["a"], row["b"])
            n = (row["raw_ab"] is not None) + (row["raw_ba"] is not None)    # gpt-oss answers for this pair
            answers += n
            if decide(row) in ("confirmed", "likely"):
                without.add(key)
            if kev.get(f"{row['a']}|{row['b']}", 1.0) < THRESHOLD:
                skipped += n
                row = dict(row, verify_ab=None, verify_ba=None)               # not asked
            if decide(row) in ("confirmed", "likely"):
                with_gate.add(key)
        timing = load(run / "pv.json")["timing"]
        propose = sum(timing.get(k, 0) for k in ("groups", "load", "brief", "propose"))
        kev_seconds = load(run / "kev_scores.json")["seconds"]
        seconds_without = propose + GPT_OSS_LOAD + SECONDS_PER_ANSWER * answers
        seconds_with = propose + KEV_START + kev_seconds + GPT_OSS_LOAD + SECONDS_PER_ANSWER * (answers - skipped)
        results[ds] = {"without_kev": f1(without, gold), "with_kev": f1(with_gate, gold),
                       "answers": answers, "answers_skipped": skipped,
                       "real_conflicts_lost": len((without - with_gate) & gold),
                       "seconds_without": round(seconds_without), "seconds_with": round(seconds_with),
                       "kev_seconds": kev_seconds}
        print(ds, results[ds])
    out = ROOT / "results" / "kev_gate" / "f1.json"
    out.write_text(json.dumps({"threshold": THRESHOLD, "note": __doc__.split("\n\n")[1].strip(), "f1": results},
                              indent=1))
    print("->", out)


if __name__ == "__main__":
    main()
