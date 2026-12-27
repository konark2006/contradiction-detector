"""PV mode report: decide from the verifier's answers (pv.json), then write report.md / .html / .json.

Decision (settings in CONFIG; chosen on the dev files uav + small only, with tools/ablate_pv.py):
  verified    the verifier says "conflict" in both orders (orders = "both") or in one (orders = "either"),
              and, if no_witness is set, it found no behaviour that satisfies both
  support     how many of the K proposer samples listed the pair (near-identical and neighbour pairs count as 1)
  REPORTED    verified and support >= min_support            CONFIRMED  ... and support >= confirm_support
  worth a look  the verifier said "conflict" in only one order
Text rules: operator_flip / only_list / modality_flip report a pair as at least "likely" (precise on dev);
identical_text / opposite_conditions / both_prohibit / subset move a finding down to "worth a look".
Usage:  python pipeline/report_pv.py promise-p10
"""
from datetime import datetime

from common import dataset_arg, load, out_dir, save
from report import cite, write_html, write_markdown
from text_rules import CONFLICT_RULES, NO_CONFLICT_RULES

CONFIG = {"orders": "either", "no_witness": True, "min_support": 1, "confirm_support": 2}   # frozen on uav + small (dev)


def decide(r, cfg=CONFIG):
    """-> "confirmed" / "likely" / "possible" / None"""
    v = [x for x in (r["verify_ab"], r["verify_ba"]) if x]
    ok = [x["conflict"] and x["same_subject"] and (x["witness"] is None or not cfg["no_witness"]) for x in v]
    n_ok = sum(ok)
    verified = n_ok == 2 if cfg["orders"] == "both" else n_ok >= 1
    support = len(r["proposed_in"]) + (1 if (r["variant"] or r.get("neighbour") or r.get("kg") or r.get("rule") or r.get("whole")) and not r["proposed_in"] else 0)
    status = None
    if verified and support >= cfg["min_support"]:
        status = "confirmed" if support >= cfg["confirm_support"] else "likely"
    elif n_ok == 1:
        status = "possible"
    rules = r["rules"]
    if any(k in rules for k in CONFLICT_RULES) and status in (None, "possible"):
        status = "likely"
    soft = ("both_prohibit", "subset")      # pattern vetoes: they give way when the verifier says conflict twice
    veto = [k for k in rules if k in NO_CONFLICT_RULES and not (k in soft and n_ok == 2)]
    if veto and status in ("confirmed", "likely"):
        status = "possible"
    return status


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    pv = load(run / "pv.json")
    reqs = {r["id"]: r for r in load(run / "requirements.json")}
    items, possible = [], []
    for r in pv["results"]:
        status = decide(r)
        if status is None:
            continue
        v = r["verify_ab"] or r["verify_ba"] or {}
        support = len(r["proposed_in"])
        who = (f"Proposed in {support} of {pv['K']} readings of its topic group"
               + (f" (\"{r['clash']}\")" if r["clash"] else "") + (", near-identical sentences" if r["variant"] else "")
               + f". Verifier (Qwen, both orders): {v.get('why', '')}"
               + "".join(f" Text rule {k}: {', '.join(map(str, w))}." for k, w in r["rules"].items()))
        a, b = reqs[r["a"]], reqs[r["b"]]
        item = {"a": {**a, "citation": cite(a)}, "b": {**b, "citation": cite(b)}, "decided_by": "propose-verify",
                "status": status, "found_by": ["topic group"] * bool(support) + list(r["rules"]),
                "prolog_rules": [], "who": who, "alice_score": support / pv["K"], "alice_kind": None,
                "alice_situation": None, "alice_same": None, "alice_tree": None, "p_contra": support / pv["K"],
                "p_kev": None, "p_nli": None}
        (possible if status == "possible" else items).append(item)
    items.sort(key=lambda it: (it["status"] != "confirmed", -it["alice_score"]))
    docs = sorted({r["doc"] for r in reqs.values()})
    summary = (f"{len(reqs)} requirements from {len(docs)} documents. PV mode: Qwen read the requirements in "
               f"{len(pv['groups'])} topic groups ({pv['K']} times each) and proposed {len(pv['results'])} pairs; "
               f"each was then checked in both orders by asking for one behaviour that satisfies both. "
               f"Generated {datetime.now():%Y-%m-%d %H:%M}.")
    title = f"Contradiction report: {ds} (propose and verify)"
    n_conf = sum(it["status"] == "confirmed" for it in items)
    write_markdown(run / "report.md", title, summary, [], items, possible)
    write_html(run / "report.html", title, summary, [], items, possible)
    save(run / "report.json", {"title": title, "summary": summary, "warnings": [], "documents": docs,
                               "requirements": len(reqs), "pairs": len(pv["results"]), "kev_checked": 0,
                               "escalated": 0, "tau": None, "alice_checked": len(pv["results"]), "prolog_found": 0,
                               "confirmed": n_conf, "contradictions": items, "possible": possible})
    # score_report.py explains misses with route.json: here, why each verified pair was decided as it was
    save(run / "route.json", {"decisions": [{"a": r["a"], "b": r["b"], "decision": decide(r) or "fine",
                                             "reason": f"proposed {len(r['proposed_in'])}/{pv['K']}, verifier "
                                                       f"{[(x or {}).get('conflict') for x in (r['verify_ab'], r['verify_ba'])]}",
                                             "p_nli": None, "p_kev": None} for r in pv["results"]]})
    print(f"{len(items)} contradictions ({n_conf} confirmed), {len(possible)} worth a look -> {run / 'report.md'}")


if __name__ == "__main__":
    main()
