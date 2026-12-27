"""Step 9: the contradiction report.

Two independent judges look at the same pairs:
  Judge 1  our ALICE score (alice.py, Kev)        Judge 2  Gärtner's original ALICE tree (alice_faithful.py, Qwen)
  CONFIRMED     Judge 1 score >= 0.40 and Judge 2 also finds a contradiction
  LIKELY        only Judge 1
  worth a look  only Judge 2, or Judge 1 score 0.25 - 0.40 and another branch (Kev + DeBERTa, Qwen, Prolog)
Text rules (text_rules.py) then adjust: operator_flip / only_list raise a pair to LIKELY;
identical_text / opposite_conditions move a finding down to "worth a look".
Each finding is listed with both requirements, their citations (document, line, id) and why it was flagged.
Output: runs/<dataset>/report.md, report.html (printable to PDF) and report.json (for the web app)
Usage:  python pipeline/report.py small [thorough]     (thorough: also use Qwen's own opinion, judge_llm.json)
"""
import html
import sys
from datetime import datetime

from common import dataset_arg, load, out_dir, save

ALICE_YES = 0.40        # Judge 1 score from which a pair is reported (chosen on UAV + the small example)
ALICE_MAYBE = 0.25      # ... and from which a pair another branch found is listed as "worth a look"
KIND = {"contradictory": "contradictory (one forbids what the other demands)",
        "contrary": "contrary (different demands for the same thing)",
        "subaltern": "subaltern (one is a narrower version of the other)"}
SITUATION = {"simplex": "always applies", "idem": "same situation", "alius": "different situations that can co-occur"}
TAG = {"confirmed": "✓ Confirmed", "likely": "Likely", "possible": "Worth a look"}


def cite(req):
    return f"{req['doc']}, line {req['line']} ({req['id']})"


def status_of(score, tree_type, others):
    if score >= ALICE_YES:
        return "confirmed" if tree_type else "likely"
    if tree_type or (score >= ALICE_MAYBE and others):
        return "possible"
    return None


def apply_text_rule(status, hit):
    """-> (new status, note for the report)"""
    if not hit:
        return status, ""
    rule, why = hit["rule"], hit["why"]
    if rule in ("operator_flip", "only_list") and status in (None, "possible"):
        return "likely", f" Logic rule {rule}: {', '.join(map(str, why))}."
    if rule == "identical_text" and status in ("confirmed", "likely"):
        return "possible", (" Logic rule identical_text: the same sentence appears twice (a duplicate, "
                            "not a contradiction).")
    if rule == "opposite_conditions" and status in ("confirmed", "likely"):
        return "possible", (f" Logic rule opposite_conditions: they apply under opposite conditions "
                            f"(\"{why[0]}\" vs \"{why[1]}\"), so never at the same time.")
    return status, ""


def write_html(path, title, summary, warnings, items, possible):
    e = html.escape
    cards = []
    for n, it in enumerate(items + possible, start=1):
        if n == len(items) + 1:
            cards.append("<h2 class='maybe'>Worth a look (not counted: ALICE was unsure)</h2>")
        cards.append(f"""<section class="card">
  <h2>{n}. <span class="docs">{e(it['a']['doc'])} ↔ {e(it['b']['doc'])}</span>
      <span class="badge {it['status']}">{TAG[it['status']]} · ALICE</span></h2>
  <blockquote>“{e(it['a']['text'])}”<cite>{e(it['a']['citation'])}</cite></blockquote>
  <blockquote>“{e(it['b']['text'])}”<cite>{e(it['b']['citation'])}</cite></blockquote>
  <p class="who">Decided by: {e(it['who'])}</p>
</section>""")
    warn = "".join(f'<p class="warn">⚠ {e(w)}</p>' for w in warnings)
    body = "\n".join(cards) if cards else "<p>No contradictions found.</p>"
    path.write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title>
<style>
body{{font:15px/1.5 -apple-system,system-ui,Segoe UI,sans-serif;max-width:860px;margin:32px auto;padding:0 16px;color:#1d1d1f;background:#fff}}
h1{{font-size:24px;margin-bottom:4px}} .meta{{color:#666;margin-top:0}}
.warn{{background:#fff6e6;border:1px solid #e8c58a;color:#7a5200;border-radius:8px;padding:8px 12px;font-size:14px}}
.card{{border:1px solid #ddd;border-radius:10px;padding:14px 18px;margin:14px 0;break-inside:avoid}}
.card h2{{font-size:16px;margin:0 0 8px;display:flex;justify-content:space-between;gap:8px}}
blockquote{{margin:8px 0;padding:6px 12px;border-left:3px solid #c0392b;background:#fbf4f3}}
cite{{display:block;font-style:normal;font-size:13px;color:#555;margin-top:2px}}
.who{{font-size:13px;color:#555;margin:6px 0 0}}
.badge{{font-size:12px;padding:1px 8px;border-radius:10px;background:#e7f7ef;color:#16865b;white-space:nowrap}}
.badge.likely{{background:#fff6e6;color:#7a5200}} .badge.possible{{background:#eee;color:#555}}
h2.maybe{{font-size:17px;margin-top:28px;color:#555}}
</style></head><body>
<h1>{e(title)}</h1><p class="meta">{e(summary)}</p>
{warn}
{body}
</body></html>
""")


def write_markdown(path, title, summary, warnings, items, possible):
    n_conf = sum(it["status"] == "confirmed" for it in items)
    lines = [f"# {title}", "", summary, ""] + [f"> ⚠ {w}" for w in warnings]
    lines += ["", f"**{len(items)} contradictions found** ({n_conf} confirmed by both judges (our ALICE score and "
              f"Gärtner's original tree), {len(items) - n_conf} likely); {len(possible)} more worth a look", ""]
    for n, it in enumerate(items + possible, start=1):
        if n == len(items) + 1:
            lines += ["## Worth a look (not counted: ALICE was unsure)", ""]
        a, b = it["a"], it["b"]
        lines += [f"### {n}. {TAG[it['status']].upper()}: {a['doc']} ↔ {b['doc']}",
                  f"- \"{a['text']}\"  \n  *{a['citation']}*",
                  f"- \"{b['text']}\"  \n  *{b['citation']}*",
                  f"- Decided by: {it['who']}", ""]
    path.write_text("\n".join(lines))


def main():
    ds = dataset_arg()
    thorough = sys.argv[2:] == ["thorough"]
    run = out_dir(ds)
    reqs = {r["id"]: r for r in load(run / "requirements.json")}
    route = load(run / "route.json")
    decisions = {(d["a"], d["b"]): d for d in route["decisions"]}
    llm_file = run / "judge_llm.json"
    llm = {(r["a"], r["b"]): r["label"] for r in load(llm_file)["results"]} if thorough and llm_file.exists() else {}
    prolog_file = run / "prolog.json"
    prolog = {(c["a"], c["b"]): c["rules"] for c in load(prolog_file)["conflicts"]} if prolog_file.exists() else {}
    alice = load(run / "alice.json")
    tree_file = run / "alice_faithful.json"     # Judge 2 is optional (JUDGE2=1 in run_all.sh)
    tree = {(f["a"], f["b"]): f["type"] for f in load(tree_file)["found"]} if tree_file.exists() else {}
    groups_file = run / "doc_llm.json"
    groups = {(p["a"], p["b"]) for p in load(groups_file)["pairs"]} if groups_file.exists() else set()
    text_hit = {}
    for f in load(run / "text_rules.json")["found"]:
        text_hit.setdefault((f["a"], f["b"]), f)

    items, possible = [], []
    for r in sorted(alice["results"], key=lambda r: -r["score"]):
        k = (r["a"], r["b"])
        d = decisions.get(k) or {"p_kev": None, "p_nli": 0.0, "decision": "fine"}
        others = (["Kev + DeBERTa"] if d["decision"] == "contradiction" else []) + \
                 (["Qwen"] if d["decision"] == "llm" and llm.get(k) == "contradicts" else []) + \
                 (["Prolog"] if k in prolog else []) + \
                 (["topic group (Qwen)"] if k in groups else [])
        tree_type = tree.get(k)
        status, rule_note = apply_text_rule(status_of(r["score"], tree_type, others), text_hit.get(k))
        if status is None:
            continue
        dem = r["demand"]
        who = (f"ALICE (Kev) {r['score']:.0%}: same thing {r['same']:.0%}, demands clash "
               f"{dem['opposite'] + dem['different'] + dem['narrower']:.0%}"
               + (f", one is a changed copy of the other {r['copy']:.0%}" if r["copy"] >= 0.5 else "")
               + f". Type: {KIND[r['kind']]}; {SITUATION[r['situation']]}."
               + (f" Also found by: {', '.join(others)}." if others else
                  " Found as a variant (near-identical sentences); no other branch flagged it."))
        if k in prolog:
            who += " Prolog: " + "; ".join(f"{p['rule']} {p['why']}" for p in prolog[k])
        who += rule_note
        who += (f" Gärtner's original ALICE tree (Qwen): contradiction, {tree_type}." if tree_type else
                " Gärtner's original ALICE tree (Qwen): no contradiction.")
        a, b = reqs[r["a"]], reqs[r["b"]]
        item = {"a": {**a, "citation": cite(a)}, "b": {**b, "citation": cite(b)}, "decided_by": "alice",
                "status": status, "found_by": others, "prolog_rules": prolog.get(k, []), "who": who,
                "alice_score": r["score"], "alice_kind": r["kind"], "alice_situation": r["situation"],
                "alice_same": r["same"], "alice_tree": tree_type, "p_contra": r["score"], "p_kev": d["p_kev"],
                "p_nli": d["p_nli"]}
        (possible if status == "possible" else items).append(item)
    items.sort(key=lambda it: (it["status"] != "confirmed", -it["alice_score"]))

    docs = sorted({r["doc"] for r in reqs.values()})
    summary = (f"{len(reqs)} requirements from {len(docs)} documents. {len(route['decisions'])} candidate pairs: "
               f"Kev and DeBERTa screened them, Prolog checked the extracted facts, and the {len(alice['results'])} "
               f"pairs any branch suggested (plus near-identical sentences) went through ALICE's questions. "
               f"Generated {datetime.now():%Y-%m-%d %H:%M}.")
    title = f"Contradiction report: {ds}"
    n_conf = sum(it["status"] == "confirmed" for it in items)
    write_markdown(run / "report.md", title, summary, route["warnings"], items, possible)
    write_html(run / "report.html", title, summary, route["warnings"], items, possible)
    save(run / "report.json", {"title": title, "summary": summary, "warnings": route["warnings"],
                               "documents": docs, "requirements": len(reqs), "pairs": len(route["decisions"]),
                               "kev_checked": route["health"].get("kev_checked", 0), "escalated": route["counts"]["llm"],
                               "tau": route["tau"], "alice_checked": len(alice["results"]),
                               "prolog_found": len(prolog), "confirmed": n_conf, "contradictions": items,
                               "possible": possible})
    print(f"{len(items)} contradictions ({n_conf} confirmed), {len(possible)} worth a look -> {run / 'report.md'}")


if __name__ == "__main__":
    main()
