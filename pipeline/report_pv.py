"""Report step of the latest pipeline: decide which pairs to report, then write report.md / .html / .json.

How a pair is decided (settings in CONFIG, chosen on the dev files only):
  1. Verified:  gpt-oss said "conflict" in at least one order (A->B or B->A), the two are about the same subject,
                and it found no behaviour that satisfies both.
  2. Support:   how many of Qwen's 3 readings proposed the pair (pairs added by other sources count as 1).
  3. Status:    verified + support >= 2 -> "confirmed";  verified + support 1 -> "likely";
                only one order said conflict but without enough support -> "possible" ("worth a look").
  4. Text rules (text_rules.py) can change the status:
                a conflict rule (operator_flip, only_list, modality_flip) makes the pair at least "likely";
                a no-conflict rule (duplicate, opposite conditions, both prohibit, subset) moves it down to "possible".
                both_prohibit and subset give way when gpt-oss said "conflict" in BOTH orders.
Usage:  python pipeline/report_pv.py promise-p10
"""
from datetime import datetime

from common import dataset_arg, load, out_dir, save
from report import cite, write_html, write_markdown
from text_rules import CONFLICT_RULES, NO_CONFLICT_RULES

CONFIG = {"orders": "either", "no_witness": True, "min_support": 1, "confirm_support": 2}   # frozen on uav + small (dev)
SOFT_VETOES = ("both_prohibit", "subset")   # no-conflict rules that give way when both orders say "conflict"
OTHER_SOURCES = ("variant", "neighbour", "kg", "rule", "whole")   # ways a pair can become a candidate besides Qwen


def says_conflict(answer, cfg=CONFIG):
    """True if one gpt-oss answer counts as "conflict"."""
    if not answer:
        return False
    no_witness = answer["witness"] is None or not cfg["no_witness"]
    return bool(answer["conflict"] and answer["same_subject"] and no_witness)


def support_of(row):
    """How many Qwen readings proposed the pair; a pair found only by another source counts as 1."""
    support = len(row["proposed_in"])
    if not row["proposed_in"]:
        for source in OTHER_SOURCES:
            if row.get(source):
                support = 1
                break
    return support


def decide(row, cfg=CONFIG):
    """The status of one candidate pair: "confirmed", "likely", "possible" (worth a look) or None (not reported)."""
    votes = 0                                    # how many orders said "conflict" (0, 1 or 2)
    for answer in (row["verify_ab"], row["verify_ba"]):
        if says_conflict(answer, cfg):
            votes += 1
    if cfg["orders"] == "both":
        verified = votes == 2
    else:
        verified = votes >= 1

    support = support_of(row)
    status = None
    if verified and support >= cfg["min_support"]:
        if support >= cfg["confirm_support"]:
            status = "confirmed"
        else:
            status = "likely"
    elif votes == 1:
        status = "possible"

    rules = row["rules"]
    has_conflict_rule = any(name in rules for name in CONFLICT_RULES)
    if has_conflict_rule and status in (None, "possible"):
        status = "likely"

    vetoes = []
    for name in rules:
        if name in NO_CONFLICT_RULES:
            soft_and_overruled = name in SOFT_VETOES and votes == 2
            if not soft_and_overruled:
                vetoes.append(name)
    if vetoes and status in ("confirmed", "likely"):
        status = "possible"
    return status


def explain(row, pv, kev_scores):
    """One sentence for the report: where the pair came from and what the checks said."""
    support = len(row["proposed_in"])
    answer = row["verify_ab"] or row["verify_ba"] or {}
    parts = [f"Proposed in {support} of {pv['K']} readings of its topic group"]
    if row["clash"]:
        parts[0] += f' ("{row["clash"]}")'
    if row["variant"]:
        parts[0] += ", near-identical sentences"
    if row.get("rule"):
        parts.append(f"Rule candidate: {row['rule']}")
    key = f"{row['a']}|{row['b']}"
    if key in kev_scores:
        parts.append(f"Kev decision model: P(contradicts) = {kev_scores[key]:.2f}")
    parts.append(f"Verifier (gpt-oss): {answer.get('why', '')}")
    for name, why in row["rules"].items():
        parts.append(f"Text rule {name}: {', '.join(map(str, why))}")
    return ". ".join(part.strip().rstrip(".") for part in parts) + "."


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    pv = load(run / "pv.json")
    reqs = {r["id"]: r for r in load(run / "requirements.json")}
    kev_file = run / "kev_scores.json"
    kev_scores = load(kev_file)["scores"] if kev_file.exists() else {}

    reported, worth_a_look = [], []
    for row in pv["results"]:
        status = decide(row)
        if status is None:
            continue
        support = len(row["proposed_in"])
        a, b = reqs[row["a"]], reqs[row["b"]]
        item = {"a": {**a, "citation": cite(a)}, "b": {**b, "citation": cite(b)}, "decided_by": "propose-verify",
                "status": status, "found_by": ["topic group"] * bool(support) + list(row["rules"]),
                "prolog_rules": [], "who": explain(row, pv, kev_scores), "alice_score": support / pv["K"],
                "alice_kind": None, "alice_situation": None, "alice_same": None, "alice_tree": None,
                "p_contra": support / pv["K"], "p_kev": kev_scores.get(f"{row['a']}|{row['b']}"), "p_nli": None}
        if status == "possible":
            worth_a_look.append(item)
        else:
            reported.append(item)
    reported.sort(key=lambda it: (it["status"] != "confirmed", -it["alice_score"]))

    docs = sorted({r["doc"] for r in reqs.values()})
    gate = f" The Kev decision model scored all {len(kev_scores)} pairs first;" if kev_scores else ""
    summary = (f"{len(reqs)} requirements from {len(docs)} documents. Qwen read the requirements in "
               f"{len(pv['groups'])} topic groups ({pv['K']} times each); with the other sources this gave "
               f"{len(pv['results'])} candidate pairs.{gate} gpt-oss then checked each remaining pair by looking for "
               f"one behaviour that satisfies both. Generated {datetime.now():%Y-%m-%d %H:%M}.")
    title = f"Contradiction report: {ds}"
    n_confirmed = sum(it["status"] == "confirmed" for it in reported)
    write_markdown(run / "report.md", title, summary, [], reported, worth_a_look)
    write_html(run / "report.html", title, summary, [], reported, worth_a_look)
    save(run / "report.json", {"title": title, "summary": summary, "warnings": [], "documents": docs,
                               "requirements": len(reqs), "pairs": len(pv["results"]), "kev_checked": len(kev_scores),
                               "escalated": 0, "tau": None, "alice_checked": len(pv["results"]), "prolog_found": 0,
                               "confirmed": n_confirmed, "contradictions": reported, "possible": worth_a_look})
    # score_report.py uses route.json to explain each miss: why every candidate was decided as it was
    decisions = []
    for row in pv["results"]:
        answers = [(x or {}).get("conflict") for x in (row["verify_ab"], row["verify_ba"])]
        decisions.append({"a": row["a"], "b": row["b"], "decision": decide(row) or "fine",
                          "reason": f"proposed {len(row['proposed_in'])}/{pv['K']}, verifier {answers}",
                          "p_nli": None, "p_kev": kev_scores.get(f"{row['a']}|{row['b']}")})
    save(run / "route.json", {"decisions": decisions})
    print(f"{len(reported)} contradictions ({n_confirmed} confirmed), {len(worth_a_look)} worth a look -> "
          f"{run / 'report.md'}")


if __name__ == "__main__":
    main()
