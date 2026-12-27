"""Score saved PV answers (runs/<ds>/pv.json) with and without the neighbour candidates, no model needed.
  python tools/score_pv.py promise-p2 broker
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


for ds in sys.argv[1:]:
    pv = json.loads((ROOT / "runs" / ds / "pv.json").read_text())
    gold = {key(g["a"], g["b"]) for g in json.loads((data_dir(ds) / "gold.json").read_text())["contradictions"]}
    for label, keep in (("without neighbours", lambda r: r["proposed_in"] or r["variant"]), ("with neighbours", lambda r: True)):
        rows = [r for r in pv["results"] if keep(r)]
        found = {key(r["a"], r["b"]) for r in rows if decide(r) in ("confirmed", "likely")}
        tp = len(found & gold)
        p = tp / len(found) if found else 0.0
        rc = tp / len(gold)
        f1 = 2 * p * rc / (p + rc) if p + rc else 0.0
        cover = len({key(r["a"], r["b"]) for r in rows} & gold)
        print(f"{ds:12} {label:19} candidates {len(rows):3} (cover {cover}/{len(gold)}) | found {len(found):2} "
              f"correct {tp:2} | P {p:.2f} R {rc:.2f} F1 {f1:.2f}")
