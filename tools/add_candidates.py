"""Add the neighbour candidates (propose_verify.neighbour_pairs) to a saved proposal (runs/<ds>/pv_qwen.json),
so older runs get them without asking Qwen again. New runs of propose_verify.py already include them.
  python tools/add_candidates.py promise-p6
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from candidates import sentence_vectors  # noqa: E402
from common import load, pair_key, save  # noqa: E402
from propose_verify import neighbour_pairs  # noqa: E402
from text_rules import identical_text, only_list, operator_flip, opposite_conditions  # noqa: E402


def main():
    ds = sys.argv[1]
    run = ROOT / "runs" / ds
    src = run / "pv_qwen.json" if (run / "pv_qwen.json").exists() else run / "pv.json"
    pv = load(src)
    reqs = load(run / "requirements.json")
    text = {r["id"]: r["text"] for r in reqs}
    neighbours = neighbour_pairs(reqs, sentence_vectors([r["text"] for r in reqs]))
    # drop candidates that only an older neighbour rule had added
    pv["results"] = [r for r in pv["results"] if r["proposed_in"] or r["variant"] or r.get("kg") or r.get("rule") or r.get("whole")
                     or pair_key(r["a"], r["b"]) in neighbours]
    have = {pair_key(r["a"], r["b"]): r for r in pv["results"]}
    for k, r in have.items():
        r["neighbour"] = k in neighbours
    added = 0
    for a, b in sorted(neighbours - set(have)):
        rules = {name: w for name, fn in (("identical_text", identical_text), ("operator_flip", operator_flip),
                                          ("only_list", only_list), ("opposite_conditions", opposite_conditions))
                 if (w := fn(text[a], text[b]))}
        pv["results"].append({"a": a, "b": b, "proposed_in": [], "neighbour": True, "clash": None, "variant": False,
                              "rules": rules, "verify_ab": None, "verify_ba": None, "raw_ab": None, "raw_ba": None})
        added += 1
    save(src, pv)
    save(run / "pv.json", pv)
    print(f"{ds}: {len(neighbours)} neighbour pairs, {added} new candidates -> {len(pv['results'])} in total")


if __name__ == "__main__":
    main()
