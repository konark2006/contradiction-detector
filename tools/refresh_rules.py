"""Re-apply the current text rules (pipeline/text_rules.pair_rules) to saved propose-verify files, without any
model: runs/<ds>/pv.json and pv_qwen.json. Then report_pv.py / score_pv.py show the effect.
  python tools/refresh_rules.py uav small promise-p2 broker
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import load, save  # noqa: E402
from text_rules import pair_rules  # noqa: E402

for ds in sys.argv[1:]:
    run = ROOT / "runs" / ds
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    for name in ("pv.json", "pv_qwen.json"):
        if (run / name).exists():
            pv = load(run / name)
            for r in pv["results"]:
                r["rules"] = pair_rules(text[r["a"]], text[r["b"]])
            save(run / name, pv)
    hits = {}
    for r in load(run / "pv.json")["results"]:
        for k in r["rules"]:
            hits[k] = hits.get(k, 0) + 1
    print(f"{ds}: {hits}")
