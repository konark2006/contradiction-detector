"""Fast mode, step 9: the report, from agreeing signals instead of Kev's ALICE score.

For every pair the judges looked at (checked.json), count the independent signals that say "contradiction":
  topic group (Qwen read the whole group), Gärtner's ALICE tree (Qwen, Judge 2), Prolog rule,
  DeBERTa >= 0.95 on near-duplicates, text rule operator_flip / only_list
  CONFIRMED     3 or more agree        LIKELY   2 agree        worth a look   1
The text rules identical_text / opposite_conditions move a finding down to "worth a look", as in report.py.
This rule was fixed before the first fast run, so the test datasets were not used to choose it.
Output: runs/<dataset>/report.md / .html / .json (same format as report.py)
Usage:  python pipeline/report_fast.py promise-p10
"""
from datetime import datetime

from common import checked_pairs, dataset_arg, load, out_dir, pair_key, save
from report import cite, write_html, write_markdown



def main():
    ds = dataset_arg()
    run = out_dir(ds)
    reqs = {r["id"]: r for r in load(run / "requirements.json")}
    nli = {(r["a"], r["b"]): r["p_contra"] for r in load(run / "screen_nli.json")["results"]}
    groups = {pair_key(p["a"], p["b"]): p["reason"] for p in load(run / "doc_llm.json")["pairs"]}
    prolog = {}
    for c in load(run / "prolog.json")["conflicts"]:
        prolog[pair_key(c["a"], c["b"])] = c["rules"]
    tree = {pair_key(f["a"], f["b"]): f["type"] for f in load(run / "alice_faithful.json")["found"]}
    rules = {}
    for f in load(run / "text_rules.json")["found"]:
        rules.setdefault(pair_key(f["a"], f["b"]), f)

    route = load(run / "route.json")
    why = {pair_key(d["a"], d["b"]): d["reason"] for d in route["decisions"]}   # select_fast.py's reasons
    items, possible = [], []
    for k in checked_pairs(run):
        k = pair_key(*k)
        hit = rules.get(k)
        signals = []
        if k in groups:
            signals.append(f"topic group (Qwen read the group): {groups[k]}")
        if k in tree:
            signals.append(f"Gärtner's ALICE tree (Qwen): {tree[k]}")
        if k in prolog:
            signals.append("Prolog: " + "; ".join(f"{p['rule']} {p['why']}" for p in prolog[k]))
        if any(d.startswith("deberta") for d in why.get(k, "").split(", ")):
            signals.append(f"DeBERTa {nli[k]:.2f}")
        if hit and hit["rule"] in ("operator_flip", "only_list"):
            signals.append(f"text rule {hit['rule']}: {', '.join(map(str, hit['why']))}")
        if not signals:
            continue
        status = "confirmed" if len(signals) >= 3 else "likely" if len(signals) == 2 else "possible"
        note = ""
        if hit and hit["rule"] in ("identical_text", "opposite_conditions") and status != "possible":
            status, note = "possible", f" Text rule {hit['rule']}: moved down to worth a look."
        a, b = reqs[k[0]], reqs[k[1]]
        who = f"{len(signals)} of 5 checks agree. " + " | ".join(signals) + "." + note
        item = {"a": {**a, "citation": cite(a)}, "b": {**b, "citation": cite(b)}, "decided_by": "agreement",
                "status": status, "found_by": [s.split(":")[0] for s in signals],
                "prolog_rules": prolog.get(k, []), "who": who, "alice_score": len(signals) / 5,
                "alice_kind": None, "alice_situation": None, "alice_same": None, "alice_tree": tree.get(k),
                "p_contra": len(signals) / 5, "p_kev": None, "p_nli": nli.get(k, 0.0)}
        (possible if status == "possible" else items).append(item)
    items.sort(key=lambda it: (it["status"] != "confirmed", -it["alice_score"]))
    possible.sort(key=lambda it: -it["p_nli"])

    docs = sorted({r["doc"] for r in reqs.values()})
    summary = (f"{len(reqs)} requirements from {len(docs)} documents. Fast mode (no Kev): Qwen read the requirements "
               f"in topic groups, Prolog checked the fact cards and DeBERTa screened {len(nli)} pairs; the "
               f"{len(checked_pairs(run))} pairs any of them suggested went to Gärtner's ALICE tree and the text "
               f"rules, and a pair is reported when two or more of these checks agree. "
               f"Generated {datetime.now():%Y-%m-%d %H:%M}.")
    title = f"Contradiction report: {ds} (fast mode)"
    n_conf = sum(it["status"] == "confirmed" for it in items)
    write_markdown(run / "report.md", title, summary, [], items, possible)
    write_html(run / "report.html", title, summary, [], items, possible)
    save(run / "report.json", {"title": title, "summary": summary, "warnings": [], "documents": docs,
                               "requirements": len(reqs), "pairs": len(route["decisions"]), "kev_checked": 0,
                               "escalated": 0, "tau": None, "alice_checked": len(checked_pairs(run)),
                               "prolog_found": len(prolog), "confirmed": n_conf, "contradictions": items,
                               "possible": possible})
    print(f"{len(items)} contradictions ({n_conf} confirmed), {len(possible)} worth a look -> {run / 'report.md'}")


if __name__ == "__main__":
    main()
