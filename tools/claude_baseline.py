"""Plain-LLM baseline: give Claude the whole requirement list in one prompt and ask for every contradicting pair.
Scored on the same answer keys as the pipeline, so the two can be compared directly.

  python tools/claude_baseline.py library                    ask Claude (needs ANTHROPIC_API_KEY, pip install anthropic)
  python tools/claude_baseline.py library --runs 3           ask 3 times, report each run and the mean
  python tools/claude_baseline.py library --from results/claude_baseline/library.json
                                                             score saved answers without calling the API
  python tools/claude_baseline.py library --print-prompt     print the prompt to paste into claude.ai; save the
                                                             JSON reply to a file and score it with --from

The requirement texts are sent to Anthropic's API. The datasets in data/ are public; do not use this on
confidential documents. Ids and splitting are the same as the pipeline's (pipeline/split.py).
Output: runs/<dataset>/claude_baseline.json and one line per run in runs/scores.md.
"""
import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import CRITERIA, data_dir, load, out_dir, pair_key, save  # noqa: E402
from split import sentences  # noqa: E402

MODEL = "claude-opus-5-5"
PROMPT = """Below is a list of software requirements, one per line, each with a number.

Find every pair of requirements that contradict each other.
A contradiction means: {contradicts}.
Not a contradiction: {compatible}; or the two are simply about different things.
Check every pair, including requirements that are far apart in the list. If the same requirement appears twice,
list its conflicts with each copy.

Reply with JSON only, a list like:
[{{"a": 3, "b": 17, "reason": "at most 5 vs at least 10 books"}}]
Reply [] if there are none.

Requirements:
{listing}"""


def requirements(ds):
    """[(id, text)] exactly as split.py numbers them."""
    docs = sorted(p for p in (data_dir(ds) / "docs").glob("*") if p.suffix.lower() in (".md", ".txt"))
    return [(f"{doc.stem}:{i}", s) for doc in docs
            for i, (_, s) in enumerate(sentences(doc.read_text(errors="replace")), start=1)]


def build_prompt(reqs):
    listing = "\n".join(f"{n}: {text}" for n, (_, text) in enumerate(reqs, start=1))
    return PROMPT.format(contradicts=CRITERIA["contradicts"], compatible=CRITERIA["compatible"], listing=listing)


def from_numbers(reqs, found):
    """[{"a": 3, "b": 17, "reason": ...}] (numbers as in the prompt) -> [[id_a, id_b, reason]]"""
    out = []
    for f in found:
        a, b = int(f["a"]), int(f["b"])
        if 1 <= a <= len(reqs) and 1 <= b <= len(reqs) and a != b:
            out.append([reqs[a - 1][0], reqs[b - 1][0], f.get("reason", "")])
    return out


def ask_claude(reqs, model):
    import anthropic
    prompt = build_prompt(reqs)
    client = anthropic.Anthropic()
    with client.messages.stream(model=model, max_tokens=32000, thinking={"type": "adaptive"},
                                messages=[{"role": "user", "content": prompt}]) as stream:
        msg = stream.get_final_message()
    text = "".join(b.text for b in msg.content if b.type == "text")
    found = json.loads(text[text.find("["): text.rfind("]") + 1])
    return from_numbers(reqs, found), {"input_tokens": msg.usage.input_tokens, "output_tokens": msg.usage.output_tokens}


def score(ds, found):
    gold = {pair_key(g["a"], g["b"]) for g in load(data_dir(ds) / "gold.json")["contradictions"]}
    pairs = {pair_key(a, b) for a, b, *_ in found}
    tp = len(pairs & gold)
    p = tp / len(pairs) if pairs else 0.0
    r = tp / len(gold) if gold else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return {"found": len(pairs), "correct": tp, "gold": len(gold), "precision": round(p, 3), "recall": round(r, 3),
            "f1": round(f1, 3), "missed": sorted(gold - pairs), "false_alarms": sorted(pairs - gold)}


def log_score(ds, label, s):
    scores = ROOT / "runs" / "scores.md"
    if not scores.exists():
        scores.parent.mkdir(exist_ok=True)
        scores.write_text("| time | dataset | label | precision | recall | F1 | traps flagged |\n"
                          "|---|---|---|---|---|---|---|\n")
    with open(scores, "a") as f:
        f.write(f"| {datetime.now():%Y-%m-%d %H:%M} | {ds} | {label} | {s['precision']:.0%} | {s['recall']:.0%} "
                f"({s['correct']}/{s['gold']}) | {s['f1']:.2f} | - |\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--from", dest="saved", help="score saved answers instead of calling the API: either "
                    "[[id_a, id_b, reason], ...] or the prompt's format [{\"a\": 3, \"b\": 17, ...}]")
    ap.add_argument("--print-prompt", action="store_true",
                    help="only print the prompt, to paste into claude.ai or a fresh Claude Code session")
    args = ap.parse_args()
    ds = args.dataset
    reqs = requirements(ds)
    if args.print_prompt:
        print(build_prompt(reqs))
        return
    runs = []
    if args.saved:
        found = load(args.saved)
        if found and isinstance(found[0], dict):          # answer pasted back from a chat: numbers -> ids
            found = from_numbers(reqs, found)
        runs.append({"source": args.saved, "answers": found, "score": score(ds, found)})
    else:
        for n in range(args.runs):
            t0 = time.time()
            found, usage = ask_claude(reqs, args.model)
            runs.append({"model": args.model, "seconds": round(time.time() - t0, 1), "usage": usage,
                         "answers": found, "score": score(ds, found)})
    for n, run in enumerate(runs, start=1):
        s = run["score"]
        print(f"{ds} run {n}: found {s['found']}, correct {s['correct']}/{s['gold']}, "
              f"P {s['precision']:.2f} R {s['recall']:.2f} F1 {s['f1']:.2f}"
              + (f", {run['seconds']} s" if "seconds" in run else ""))
        log_score(ds, f"plain Claude ({run.get('model', 'saved answers')})", s)
    if len(runs) > 1:
        print(f"{ds} mean F1 over {len(runs)} runs: {sum(r['score']['f1'] for r in runs) / len(runs):.2f}")
    save(out_dir(ds) / "claude_baseline.json", {"dataset": ds, "requirements": len(reqs), "runs": runs})


if __name__ == "__main__":
    main()
