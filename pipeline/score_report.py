"""Grade a finished report against the answer key (data/<dataset>/gold.json).

Prints precision, recall and F1, then every miss and false alarm with the router's reason.
Appends one line to runs/scores.md.
Usage: python pipeline/score_report.py uav [label for the results table]
"""
import sys
from datetime import datetime

from common import ROOT, data_dir, dataset_arg, load, out_dir, pair_key


def main():
    ds = dataset_arg()
    label = sys.argv[2] if len(sys.argv) > 2 else "v7"
    run = out_dir(ds)
    gold_raw = load(data_dir(ds) / "gold.json")
    gold = {pair_key(g["a"], g["b"]) for g in gold_raw["contradictions"]}
    traps = {pair_key(g["a"], g["b"]) for g in gold_raw.get("traps", [])}
    report = load(run / "report.json")
    route = {pair_key(d["a"], d["b"]): d for d in load(run / "route.json")["decisions"]}
    text = {r["id"]: (r["line"], r["text"]) for r in load(run / "requirements.json")}
    found = {pair_key(c["a"]["id"], c["b"]["id"]) for c in report["contradictions"]}

    tp, fp, fn = found & gold, found - gold, gold - found
    p = len(tp) / len(found) if found else 0.0
    r = len(tp) / len(gold) if gold else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0

    print(f"{ds}: found {len(found)}, correct {len(tp)}/{len(gold)}, false alarms {len(fp)}"
          + (f" ({len(fp & traps)} traps)" if traps else ""))
    print(f"precision {p:.0%}  recall {r:.0%}  F1 {f1:.2f}  | Kev checked {report['kev_checked']} of "
          f"{report['pairs']} pairs")
    for w in report.get("warnings", []):
        print("warning:", w)

    def show(k):
        (la, ta), (lb, tb) = text[k[0]], text[k[1]]
        d = route.get(k)
        why = f"[{d['decision']}: {d['reason']}]" if d else "[not a candidate pair]"
        return f"  lines {la}/{lb} {why}\n     A: {ta}\n     B: {tb}"
    if fn:
        print("\nMISSED:")
        for k in sorted(fn, key=lambda k: text[k[0]][0]):
            print(show(k))
    if fp:
        print("\nFALSE ALARMS (not in the answer key):")
        for k in sorted(fp, key=lambda k: text[k[0]][0]):
            print(show(k) + ("  <- trap" if k in traps else ""))

    scores = ROOT / "runs" / "scores.md"
    if not scores.exists():
        scores.write_text("| time | dataset | label | precision | recall | F1 | traps flagged |\n"
                          "|---|---|---|---|---|---|---|\n")
    with open(scores, "a") as f:
        f.write(f"| {datetime.now():%Y-%m-%d %H:%M} | {ds} | {label} | {p:.0%} | {r:.0%} ({len(tp)}/{len(gold)}) "
                f"| {f1:.2f} | {len(fp & traps) if traps else '-'} |\n")


if __name__ == "__main__":
    main()
