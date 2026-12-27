"""Two candidate rules that ignore similarity (idea from github.com/ParthAgrawal-07/AI-Requirements-Conflict-Detector,
backend/app/search/rule_checker.py; rewritten here as plain text patterns, no model):
  only_actor  one requirement says "only X <modal> <verb> ..." and another one has a different actor doing the same
              verb on overlapping words, or on at least 2 shared object words ("only the seller agent shall mark ... sold" vs "the system automatically
              changes ... to sold" counts the system as an actor)
  quantity    two requirements give different numbers for the same kind of thing (the noun after the number), and
              share at least one more content word ("up to 10 locations" vs "50 library locations")
They only ADD candidates for the verifier, they never decide.
Chosen on dev: promise-p2 0.64 -> 0.69 (+1 real conflict, no new false alarm), broker 0.70 -> 0.70, uav/small no
new pairs. Used by propose_verify.py (step 4); for saved runs:
  python pipeline/rule_candidates.py uav small promise-p2 broker   # offline: new candidates and real conflicts
  python pipeline/rule_candidates.py --add promise-p6              # add them to a saved run, then tools/reverify.py
"""
import json
import re
import sys
from itertools import combinations
from pathlib import Path

import sys as _s
_s.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent.parent / 'pipeline'))
from common import data_dir  # noqa: E402
ROOT = Path(__file__).resolve().parent.parent
MODAL = r"(?:shall|must|will|may|can|should|is able to|are able to|be able to|has to|have to)"
ONLY = re.compile(r"\bonly\s+(?:the\s+|an?\s+)?([a-z][a-z_ \-]{1,40}?)\s+" + MODAL + r"\b\s*(?:be able to\s+)?(?:not\s+)?"
                  r"([a-z]+)(.*)", re.I)
SUBJ = re.compile(r"^(?:if [^,]*,\s*|when [^,]*,\s*|once [^,]*,\s*)?(?:the\s+|an?\s+|each\s+|every\s+|all\s+)?"
                  r"([a-z][a-z_ \-]{1,40}?)\s+(?:automatically\s+)?" + MODAL + r"?\s*(?:automatically\s+)?([a-z]+)", re.I)
NUM = re.compile(r"\b(\d+(?:[.,]\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty|hundred)\s+"
                 r"(?:[a-z]+\s+)?([a-z]{3,})", re.I)
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
         "twelve": 12, "twenty": 20, "hundred": 100}
STOP = {"the", "a", "an", "to", "of", "and", "or", "in", "on", "for", "be", "is", "are", "by", "with", "that", "shall",
        "must", "will", "may", "can", "should", "system", "product", "user", "users", "all", "each", "any", "able",
        "only", "not", "their", "his", "her", "its", "this", "from", "at", "as", "it", "when", "if", "per"}
TIME = {"second", "minute", "hour", "day", "week", "month", "year", "time", "percent"}


def sing(w):
    w = w.lower()
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")) else w


def stem(w):
    w = sing(w)
    for suf in ("ing", "ed", "es", "e"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[:-len(suf)]
    return w


def content(t):
    return {sing(w) for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP and len(w) > 2}


def only_actor(a, b):
    for x, y in ((a, b), (b, a)):
        m = ONLY.search(x)
        if not m or re.search(r"\bonly\b", y, re.I):
            continue
        who = content(m.group(1))
        verb, rest = stem(m.group(2)), content(m.group(3))
        s = SUBJ.search(y)
        if not s or not who:
            continue
        other = content(s.group(1)) or {"system"}
        verbs_y = {stem(w) for w in re.findall(r"[a-z]+", y.lower())}
        if who & other:
            continue
        shared = rest & content(y)
        if (verb in verbs_y and len(shared) >= 1) or len(shared) >= 2:
            return f"only {' '.join(sorted(who))} vs {' '.join(sorted(other))}: {verb}"
    return None


def quantities(t):
    out = []
    for m in NUM.finditer(t):
        v = m.group(1).lower()
        out.append((WORDS.get(v, None) if v in WORDS else float(v.replace(",", "")), sing(m.group(2))))
    return out


def quantity(a, b):
    qa, qb = quantities(a), quantities(b)
    for va, ua in qa:
        for vb, ub in qb:
            if ua == ub and va != vb and ua not in TIME and len((content(a) & content(b)) - {ua}) >= 1:
                return f"{va:g} vs {vb:g} {ua}"
    return None


def rule_pairs(reqs):
    out = {}
    for x, y in combinations(reqs, 2):
        for name, fn in (("only_actor", only_actor), ("quantity", quantity)):
            if (w := fn(x["text"], y["text"])):
                out[tuple(sorted((x["id"], y["id"])))] = f"{name}: {w}"
                break
    return out


def add(ds):
    """Add the rule pairs as candidates (flag "rule") to runs/<ds>/pv_qwen.json and pv.json; then run reverify."""
    run = ROOT / "runs" / ds
    pairs = rule_pairs(json.loads((run / "requirements.json").read_text()))
    for name in ("pv_qwen.json", "pv.json"):
        pv = json.loads((run / name).read_text())
        have = {tuple(sorted((r["a"], r["b"]))): r for r in pv["results"]}
        for k, r in have.items():
            r["rule"] = pairs.get(k)
        for (a, b), why in sorted(pairs.items()):
            if (a, b) not in have:
                pv["results"].append({"a": a, "b": b, "proposed_in": [], "neighbour": False, "rule": why,
                                      "clash": None, "variant": False, "rules": {}, "verify_ab": None,
                                      "verify_ba": None, "raw_ab": None, "raw_ba": None})
        (run / name).write_text(json.dumps(pv, indent=1))
    print(f"{ds}: {len(pairs)} rule pairs added or marked")


def main():
    if sys.argv[1] == "--add":
        for ds in sys.argv[2:]:
            add(ds)
        return
    for ds in sys.argv[1:]:
        run = ROOT / "runs" / ds
        reqs = json.loads((run / "requirements.json").read_text())
        gold = {tuple(sorted((g["a"], g["b"]))) for g in
                json.loads((data_dir(ds) / "gold.json").read_text())["contradictions"]}
        have = {tuple(sorted((r["a"], r["b"]))) for r in json.loads((run / "pv.json").read_text())["results"]}
        pairs = rule_pairs(reqs)
        new = set(pairs) - have
        by = {k: sum(1 for p in new if pairs[p].startswith(k)) for k in ("only_actor", "quantity")}
        print(f"{ds:12} rule pairs {len(pairs):3} (real {len(set(pairs) & gold)}) | new candidates {len(new):3} {by} "
              f"-> new real conflicts {len(new & gold)} | still missing {len(gold - have - new)}")
        for p in sorted(new & gold):
            print("     NEW REAL:", pairs[p])


if __name__ == "__main__":
    main()
