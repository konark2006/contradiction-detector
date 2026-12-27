"""Score the Z3 experiment (runs/<ds>/z3.json) against gold, next to the gpt-oss verifier (pv.json).
  python tools/score_z3.py promise-p2
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import data_dir  # noqa: E402
from report_pv import decide  # noqa: E402
from text_rules import CONFLICT_RULES, NO_CONFLICT_RULES  # noqa: E402

key = lambda a, b: tuple(sorted((a, b)))
YES = ("conflict", "dead")


def prf(found, gold):
    tp = len(found & gold)
    p = tp / len(found) if found else 0.0
    r = tp / len(gold)
    return f"found {len(found):3} correct {tp:2} | P {p:.2f} R {r:.2f} F1 {2 * p * r / (p + r) if p + r else 0:.2f}"


for ds in sys.argv[1:]:
    run = ROOT / "runs" / ds
    gold = {key(g["a"], g["b"]) for g in json.loads((data_dir(ds) / "gold.json").read_text())["contradictions"]}
    z = json.loads((run / "z3.json").read_text())
    pv = json.loads((run / "pv.json").read_text())
    rules = {key(r["a"], r["b"]): r["rules"] for r in pv["results"]}
    cands = set(rules)
    pv_found = {key(r["a"], r["b"]) for r in pv["results"] if decide(r) in ("confirmed", "likely")}

    def with_rules(found, pairs):
        out = set()
        for p in pairs:
            rr = rules.get(p, {})
            if any(k in rr for k in NO_CONFLICT_RULES):
                continue
            if p in found or any(k in rr for k in CONFLICT_RULES):
                out.add(p)
        return out

    print(f"\n{ds}: {len(gold)} gold conflicts, {len(cands)} PV candidates | gpt-oss verify "
          f"{pv.get('timing', {}).get('verify', '?')}s")
    print(f"  {'gpt-oss verifier (now)':34} {prf(pv_found, gold)}")
    for variant in ("group", "pair"):
        v = {key(x["a"], x["b"]): x["v"] for x in z[variant]["verdicts"]}
        both = {p for p, (x, y) in v.items() if x in YES and y in YES}
        one = {p for p, (x, y) in v.items() if x in YES or y in YES}
        errors = sum("error" in x for x in v.values())
        both_ok = {p for p, (x, y) in v.items() if x == y == "compatible"}
        print(f"  Z3 {variant}: Qwen {z[variant]['gen_s']}s, {z[variant]['out_tokens']} tokens, "
              f"{z[variant]['parse_fail']} unreadable encodings, {errors}/{len(v)} pairs with an encoding error")
        scope = cands if variant == "pair" else set(v)
        print(f"  {'  Z3 alone, both agree':34} {prf(with_rules(both, scope), gold)}")
        print(f"  {'  Z3 alone, either':34} {prf(with_rules(one, scope), gold)}")
        if variant == "group":
            print(f"  {'  Z3 both agree, on PV candidates':34} {prf(with_rules(both, cands), gold)}")
        print(f"  {'  gpt-oss minus pairs Z3 clears':34} {prf(pv_found - both_ok, gold)}")
        print(f"  {'  gpt-oss plus Z3 both agree':34} {prf(pv_found | with_rules(both, cands), gold)}")
        cover = len(both & gold)
        print(f"    gold pairs Z3 calls conflict (both): {cover}; gold pairs Z3 calls compatible (both): "
              f"{len(both_ok & gold)}")
