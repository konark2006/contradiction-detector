"""Collect the saved runs into results/ (runs/ is not in git): one score table and every report.

For each dataset in data/valid and data/others: runs/<ds>/report.md -> results/reports/<ds>.md, and
results/scores.md with precision, recall and F1 next to plain Claude (results/claude_baseline/f1.json).
No model is started.
  python tools/collect_results.py
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import load, pair_key  # noqa: E402

ROLE = {"uav": "dev", "small": "dev", "promise-p2": "dev", "broker": "dev", "promise-p6": "test",
        "promise-p10": "test", "library": "test", "coffee": "unseen", "etcs": "unseen", "worldvista": "unseen",
        "pure": "unseen"}


def score(dataset_dir, run_dir):
    """(precision, recall, F1, correct, in key) of runs/<run>/report.json, or None."""
    report = run_dir / "report.json"
    if not report.exists() or not (dataset_dir / "gold.json").exists():
        return None
    gold = {pair_key(g["a"], g["b"]) for g in load(dataset_dir / "gold.json")["contradictions"]}
    found = {pair_key(c["a"]["id"], c["b"]["id"]) for c in load(report)["contradictions"]}
    correct = len(found & gold)
    p = correct / len(found) if found else 0.0
    r = correct / len(gold)
    return p, r, (2 * p * r / (p + r) if p + r else 0.0), correct, len(gold)


def cell(s):
    return f"{s[2]:.2f} (P {s[0]:.0%}, R {s[3]}/{s[4]})" if s else "–"


def main():
    claude = load(ROOT / "results" / "claude_baseline" / "f1.json")["f1"]
    out = ROOT / "results" / "reports"
    out.mkdir(parents=True, exist_ok=True)
    rows, ours, claude_f1 = [], [], []
    datasets = [d for folder in ("valid", "others") for d in sorted((ROOT / "data" / folder).iterdir()) if d.is_dir()]
    for dataset_dir in sorted(datasets, key=lambda d: list(ROLE).index(d.name) if d.name in ROLE else 99):
        ds = dataset_dir.name
        result = score(dataset_dir, ROOT / "runs" / ds)
        if (ROOT / "runs" / ds / "report.md").exists():
            shutil.copy(ROOT / "runs" / ds / "report.md", out / f"{ds}.md")
        if result and ds in claude:
            ours.append(result[2]), claude_f1.append(claude[ds])
        claude_cell = f"{claude[ds]:.2f}" if ds in claude else "–"
        rows.append(f"| {ds} | {ROLE.get(ds, '')} | {cell(result)} | {claude_cell} |")
    mean = lambda xs: sum(xs) / len(xs) if xs else 0
    text = ["# Results", "",
            "F1 against each dataset's answer key (P = precision, R = real contradictions found / in the key).",
            "Our pipeline = Qwen proposes, Kev gate, gpt-oss verifies (`./run_all.sh <ds>`). "
            "Plain Claude = Claude reads the whole list once (`tools/claude_baseline.py`). "
            "The formal approach has its own table in `formal/results/scores.md`.", "",
            "| Dataset | Role | Our pipeline | Plain Claude |", "|---|---|---|---|", *rows,
            f"| **Mean** ({len(ours)} files) | | {mean(ours):.2f} | {mean(claude_f1):.2f} |", "",
            "Every report is in `reports/<dataset>.md`.", ""]
    (ROOT / "results" / "scores.md").write_text("\n".join(text))
    print("\n".join(text))


if __name__ == "__main__":
    main()
