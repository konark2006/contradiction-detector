"""Report step of the formal pipeline: every pair the Prolog rules flagged is reported, with the rule that fired.

There is no language model in the decision: Qwen only wrote the fact cards (facts.py), and the rules in rules.pl
decide. Every finding is "likely" (the rules give no confidence).
Output: runs/<dataset>/report.md / .html / .json (same format as the LLM pipeline, so the web app and
score_report.py read both)
Usage:  python formal/report_formal.py uav
"""
from datetime import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))   # shared helpers of the main pipeline

from common import dataset_arg, load, out_dir, save  # noqa: E402
from report_writer import cite, write_html, write_markdown  # noqa: E402


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    prolog = load(run / "prolog.json")
    reqs = {r["id"]: r for r in load(run / "requirements.json")}

    reported = []
    for conflict in prolog["conflicts"]:
        a, b = reqs[conflict["a"]], reqs[conflict["b"]]
        why = "; ".join(f"Prolog rule {r['rule']}: {r['why']}" for r in conflict["rules"])
        reported.append({"a": {**a, "citation": cite(a)}, "b": {**b, "citation": cite(b)}, "status": "likely",
                         "found_by": [r["rule"] for r in conflict["rules"]], "who": why, "support": None,
                         "p_kev": None})

    docs = sorted({r["doc"] for r in reqs.values()})
    summary = (f"{len(reqs)} requirements from {len(docs)} documents. Qwen turned each one into a fact card; "
               f"{prolog.get('facts', 0)} cards were checked by the Prolog rules in rules.pl. "
               f"Generated {datetime.now():%Y-%m-%d %H:%M}.")
    if prolog.get("skipped"):
        summary += f" Warning: {prolog['skipped']}."
    title = f"Contradiction report (formal rules): {ds}"
    write_markdown(run / "report.md", title, summary, reported, [])
    write_html(run / "report.html", title, summary, reported, [])
    save(run / "report.json", {"title": title, "summary": summary, "documents": docs, "requirements": len(reqs),
                               "pairs": len(reported), "kev_checked": 0, "confirmed": 0,
                               "contradictions": reported, "possible": []})
    save(run / "route.json", {"decisions": [{"a": c["a"], "b": c["b"], "decision": "likely",
                                             "reason": ", ".join(r["rule"] for r in c["rules"])}
                                            for c in prolog["conflicts"]]})
    print(f"{len(reported)} contradictions (Prolog rules) -> {run / 'report.md'}")


if __name__ == "__main__":
    main()
