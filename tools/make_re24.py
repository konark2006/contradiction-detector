"""Build test datasets from the RE'24 NLI dataset, task 3 (conflicting requirements).

Source: Fazelnia, Koscinski, Herzog, Mirakhorli, "Lessons from the Use of Natural Language Inference (NLI) in
Requirements Engineering Tasks", IEEE RE 2024. Data: Zenodo record 11000349 (https://zenodo.org/records/11000349),
CC-BY-4.0. The spreadsheet is copied in data/re24_source/NLI-RE-Datasets.xlsx.

Each project is a requirement list with hand-labelled conflicting pairs. This script writes, per project:
  data/<name>/docs/<name>-requirements.md    one requirement per line (internal sentence breaks joined with "; ",
                                             so split.py keeps each requirement as one sentence)
  data/<name>/gold.json                      the labelled conflicts, with our requirement ids

Projects written here: coffee, promise-p2, promise-p6, promise-p10, broker.
(ETCS and Library were converted the same way earlier: data/etcs, data/library.)

Usage:  uv run --no-project --with openpyxl python tools/make_re24.py
"""
import json
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data" / "re24_source" / "NLI-RE-Datasets.xlsx"
SOURCE = "RE'24 NLI dataset (Fazelnia et al., IEEE RE 2024), Zenodo 11000349, CC-BY-4.0, task 3"
sys.path.insert(0, str(ROOT / "pipeline"))
from split import sentences  # noqa: E402  (same splitting as the pipeline, so the ids match)


def clean(t):
    t = re.sub(r"\s+", " ", str(t).replace("•", "")).strip()
    return re.sub(r"(?<=[.!?])\s+(?=[A-Z])", "; ", t)      # keep one requirement = one sentence


def sheet(wb, name):
    rows = list(wb[name].iter_rows(values_only=True))
    head = [str(h).strip() if h is not None else "" for h in rows[0]]
    return [dict(zip(head, r)) for r in rows[1:] if any(v is not None for v in r)]


def write(name, reqs, pairs):
    """reqs: requirement texts in order. pairs: (text_a, text_b) of labelled conflicts."""
    reqs = list(dict.fromkeys(r for r in reqs if r))           # drop empty lines and exact repeats
    doc = ROOT / "data" / "valid" / name / "docs"
    doc.mkdir(parents=True, exist_ok=True)
    text = f"# {name} requirements\n" + "\n".join(reqs) + "\n"
    (doc / f"{name}-requirements.md").write_text(text)
    split = [s for _, s in sentences(text)]
    if len(split) != len(reqs):
        raise SystemExit(f"{name}: {len(reqs)} requirements but split.py found {len(split)} sentences")
    rid = {r: f"{name}-requirements:{i}" for i, r in enumerate(reqs, start=1)}
    gold, seen, missing = [], set(), 0
    for a, b in pairs:
        if a not in rid or b not in rid:
            missing += 1
            continue
        key = tuple(sorted((rid[a], rid[b])))
        if key[0] != key[1] and key not in seen:
            seen.add(key)
            gold.append({"a": key[0], "b": key[1], "type": "labelled_conflict"})
    json.dump({"source": SOURCE, "contradictions": gold, "traps": []},
              open(ROOT / "data" / "valid" / name / "gold.json", "w"), indent=1)
    print(f"{name}: {len(reqs)} requirements, {len(gold)} conflicts" + (f" ({missing} not found)" if missing else ""))


def main():
    wb = load_workbook(XLSX, read_only=True)

    # PROMISE projects 2, 6, 10 and Broker: conflicts are given as sentence texts
    lists = {"promise-p2": ("task3-project2", "RequirementText"), "promise-p6": ("task3-project6", "RequirementText"),
             "promise-p10": ("task3-project10", "RequirementText"), "broker": ("task3-Broker-All", "Requirements")}
    conflicts = {name: [] for name in lists}
    for r in sheet(wb, "task3-conflicts-p2-p6-p10"):
        if r.get("Requirement1") and r.get("project-ID") is not None:
            conflicts[f"promise-p{int(r['project-ID'])}"].append((clean(r["Requirement1"]), clean(r["Requirement2"])))
    for r in sheet(wb, "task3-conflicts-Broker"):
        if r.get("Requirement1"):
            conflicts["broker"].append((clean(r["Requirement1"]), clean(r["Requirement2"])))
    for name, (sh, col) in lists.items():
        write(name, [clean(r[col]) for r in sheet(wb, sh) if r.get(col)], conflicts[name])

    # CoffeeMachine: conflicts are given as requirement ids
    by_id = {int(r["ID"]): clean(r["Requirements"]) for r in sheet(wb, "task3-Coffee-GOLD") if r.get("Requirements")}
    pairs = [(by_id[int(r["R1"])], by_id[int(r["R2"])]) for r in sheet(wb, "task3-Coffee-GOLD-Conflict")
             if r.get("R1") is not None and int(r["R1"]) in by_id and int(r["R2"]) in by_id]
    write("coffee", [by_id[i] for i in sorted(by_id)], pairs)


if __name__ == "__main__":
    main()
