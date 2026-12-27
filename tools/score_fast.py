"""Score the decision-only verifier (runs/<ds>/pv_fast.json) at several thresholds, next to the reasoning
verifier (pv.json). Choose the threshold on the dev files only.
  python tools/score_fast.py small uav promise-p2 broker
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import data_dir  # noqa: E402
from report_pv import decide  # noqa: E402


def key(a, b):
    return tuple(sorted((a, b)))


def prf(found, gold):
    tp = len(found & gold)
    p = tp / len(found) if found else 0.0
    r = tp / len(gold)
    return p, r, (2 * p * r / (p + r) if p + r else 0.0), tp, len(found)


def reported(r, p):
    """Same text-rule handling as report_pv.py; the model decides the rest."""
    rules = r["rules"]
    if "identical_text" in rules or "opposite_conditions" in rules:
        return False
    if "operator_flip" in rules or "only_list" in rules:
        return True
    return p


sets = sys.argv[1:]
data = {}
for ds in sets:
    gold = {key(g["a"], g["b"]) for g in json.loads((data_dir(ds) / "gold.json").read_text())["contradictions"]}
    fast = json.loads((ROOT / "runs" / ds / "pv_fast.json").read_text())
    slow = json.loads((ROOT / "runs" / ds / "pv.json").read_text())
    data[ds] = (gold, fast, slow)
    print(f"{ds}: {len(fast['results'])} pairs in {fast['seconds']}s (decision-only); reasoning verifier "
          f"{slow.get('timing', {}).get('verify', '?')}s")
print()
row = lambda label, cells: print(f"{label:28}" + " | ".join(cells))
cells = []
for ds in sets:
    gold, _, slow = data[ds]
    p, r, f, tp, n = prf({key(x["a"], x["b"]) for x in slow["results"] if decide(x) in ("confirmed", "likely")}, gold)
    cells.append(f"{ds} P {p:.2f} R {r:.2f} F1 {f:.2f}")
row("reasoning verifier (now)", cells)
for how in ("max", "mean"):
    for t in (0.3, 0.5, 0.7, 0.8, 0.9, 0.95):
        cells, f1s = [], []
        for ds in sets:
            gold, fast, _ = data[ds]
            found = set()
            for x in fast["results"]:
                score = max(x["p_ab"], x["p_ba"]) if how == "max" else (x["p_ab"] + x["p_ba"]) / 2
                if reported(x, score >= t):
                    found.add(key(x["a"], x["b"]))
            p, r, f, tp, n = prf(found, gold)
            f1s.append(f)
            cells.append(f"{ds} P {p:.2f} R {r:.2f} F1 {f:.2f}")
        row(f"decision-only {how} >= {t}", cells + [f"mean F1 {sum(f1s) / len(f1s):.2f}"])
