"""Score PV-mode decision rules on saved answers (runs/<ds>/pv.json), without asking Qwen again.

Choose the rule on the dev files only, then freeze it in pipeline/report_pv.py CONFIG:
  python tools/ablate_pv.py uav small
"""
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import data_dir  # noqa: E402
from report_pv import decide  # noqa: E402


def key(a, b):
    return tuple(sorted((a, b)))


def main():
    sets = sys.argv[1:]
    data = {}
    for ds in sets:
        pv = json.loads((ROOT / "runs" / ds / "pv.json").read_text())
        gold = {key(g["a"], g["b"]) for g in json.loads((data_dir(ds) / "gold.json").read_text())["contradictions"]}
        data[ds] = (pv, gold)
        cands = {key(r["a"], r["b"]) for r in pv["results"]}
        print(f"{ds}: {len(cands)} candidates cover {len(cands & gold)}/{len(gold)} real conflicts (recall ceiling)")
    print(f"\n{'orders':7} {'no_wit':6} {'min_sup':7} | " + " | ".join(f"{ds:>18}" for ds in sets) + " | mean F1")
    for orders, no_wit, min_sup in itertools.product(("both", "either"), (True, False), (0, 1, 2, 3)):
        cfg = {"orders": orders, "no_witness": no_wit, "min_support": min_sup, "confirm_support": 99}
        cells, f1s = [], []
        for ds in sets:
            pv, gold = data[ds]
            found = {key(r["a"], r["b"]) for r in pv["results"] if decide(r, cfg) in ("confirmed", "likely")}
            tp = len(found & gold)
            p = tp / len(found) if found else 0.0
            rc = tp / len(gold)
            f1 = 2 * p * rc / (p + rc) if p + rc else 0.0
            f1s.append(f1)
            cells.append(f"P {p:.2f} R {rc:.2f} F1 {f1:.2f}")
        print(f"{orders:7} {str(no_wit):6} {min_sup:7} | " + " | ".join(cells) + f" | {sum(f1s) / len(f1s):.2f}")


if __name__ == "__main__":
    main()
