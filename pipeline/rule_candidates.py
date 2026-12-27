"""Rule candidates: two text patterns that find suspicious pairs that look different (no model).

  only_actor  one requirement says "only X can do something", and another one has a different actor doing it
              "Only the seller agent shall mark a listing as sold" vs "The system automatically changes it to sold"
  quantity    two requirements give different numbers for the same kind of thing, and share another word
              "up to 10 locations" vs "50 library locations"

These rules never decide anything: they only ADD pairs for gpt-oss to check.
Idea from github.com/ParthAgrawal-07/AI-Requirements-Conflict-Detector (backend/app/search/rule_checker.py).
Chosen on dev: promise-p2 0.64 -> 0.69 (+1 real conflict, no new false alarm); broker, uav, small unchanged.

Used by propose_verify.py. On saved runs:
  python pipeline/rule_candidates.py uav small promise-p2 broker   # how many new candidates and real conflicts
  python pipeline/rule_candidates.py --add promise-p6              # add them to a saved run (then tools/reverify.py)
"""
import json
import re
import sys
from itertools import combinations
from pathlib import Path

from common import data_dir

ROOT = Path(__file__).resolve().parent.parent

MODAL = r"(?:shall|must|will|may|can|should|is able to|are able to|be able to|has to|have to)"
# "only <actor> <modal> <verb> <rest>"  e.g. "Only the seller agent shall mark the house as sold"
ONLY_RE = re.compile(r"\bonly\s+(?:the\s+|an?\s+)?([a-z][a-z_ \-]{1,40}?)\s+" + MODAL
                     + r"\b\s*(?:be able to\s+)?(?:not\s+)?([a-z]+)(.*)", re.I)
# "<actor> <modal> <verb>" at the start of a sentence (after an optional "If ..., ")
SUBJECT_RE = re.compile(r"^(?:if [^,]*,\s*|when [^,]*,\s*|once [^,]*,\s*)?(?:the\s+|an?\s+|each\s+|every\s+|all\s+)?"
                        r"([a-z][a-z_ \-]{1,40}?)\s+(?:automatically\s+)?" + MODAL
                        + r"?\s*(?:automatically\s+)?([a-z]+)", re.I)
# a number followed by (one optional word and) the thing it counts: "10 locations", "50 library locations"
NUMBER_RE = re.compile(r"\b(\d+(?:[.,]\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty|hundred)\s+"
                       r"(?:[a-z]+\s+)?([a-z]{3,})", re.I)
NUMBER_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
                "ten": 10, "twelve": 12, "twenty": 20, "hundred": 100}
STOP_WORDS = {"the", "a", "an", "to", "of", "and", "or", "in", "on", "for", "be", "is", "are", "by", "with", "that",
              "shall", "must", "will", "may", "can", "should", "system", "product", "user", "users", "all", "each",
              "any", "able", "only", "not", "their", "his", "her", "its", "this", "from", "at", "as", "it", "when",
              "if", "per"}
TIME_UNITS = {"second", "minute", "hour", "day", "week", "month", "year", "time", "percent"}   # too common to count


def singular(word):
    """"locations" -> "location" (but "access", "status", "analysis" stay)."""
    word = word.lower()
    if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


def stem(word):
    """A rough word stem, so "marks", "marked" and "marking" match: "marked" -> "mark"."""
    word = singular(word)
    for ending in ("ing", "ed", "es", "e"):
        if word.endswith(ending) and len(word) - len(ending) >= 3:
            return word[:-len(ending)]
    return word


def content_words(text):
    """The meaningful words of a sentence, in singular."""
    return {singular(w) for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP_WORDS and len(w) > 2}


def only_actor(a, b):
    """Suspicious if one says "only X can <verb>" and the other has a different actor doing <verb>."""
    for x, y in ((a, b), (b, a)):
        only = ONLY_RE.search(x)
        if not only or re.search(r"\bonly\b", y, re.I):
            continue
        actor = content_words(only.group(1))                # who may do it ("seller agent")
        verb = stem(only.group(2))                          # what they do ("mark")
        rest = content_words(only.group(3))                 # what it is about ("listing", "sold")
        subject = SUBJECT_RE.search(y)
        if not subject or not actor:
            continue
        other_actor = content_words(subject.group(1)) or {"system"}
        if actor & other_actor:                             # same actor: no problem
            continue
        verbs_in_y = {stem(w) for w in re.findall(r"[a-z]+", y.lower())}
        shared = rest & content_words(y)
        if (verb in verbs_in_y and len(shared) >= 1) or len(shared) >= 2:
            return f"only {' '.join(sorted(actor))} vs {' '.join(sorted(other_actor))}: {verb}"
    return None


def quantities(text):
    """Every number with what it counts: "up to 10 locations" -> [(10.0, "location")]"""
    result = []
    for match in NUMBER_RE.finditer(text):
        number = match.group(1).lower()
        if number in NUMBER_WORDS:
            value = NUMBER_WORDS[number]
        else:
            value = float(number.replace(",", ""))
        result.append((value, singular(match.group(2))))
    return result


def quantity(a, b):
    """Suspicious if both give a different number for the same thing and share at least one other word."""
    for value_a, thing_a in quantities(a):
        for value_b, thing_b in quantities(b):
            if thing_a != thing_b or value_a == value_b or thing_a in TIME_UNITS:
                continue
            other_shared = (content_words(a) & content_words(b)) - {thing_a}
            if len(other_shared) >= 1:
                return f"{value_a:g} vs {value_b:g} {thing_a}"
    return None


def rule_pairs(reqs):
    """Check every pair of requirements. Returns {(id_a, id_b): "rule: why"} for the suspicious ones."""
    found = {}
    for x, y in combinations(reqs, 2):
        for name, rule in (("only_actor", only_actor), ("quantity", quantity)):
            why = rule(x["text"], y["text"])
            if why:
                found[tuple(sorted((x["id"], y["id"])))] = f"{name}: {why}"
                break
    return found


def add(ds):
    """Add the rule pairs as candidates (flag "rule") to runs/<ds>/pv_qwen.json and pv.json; then run reverify."""
    run = ROOT / "runs" / ds
    pairs = rule_pairs(json.loads((run / "requirements.json").read_text()))
    for name in ("pv_qwen.json", "pv.json"):
        pv = json.loads((run / name).read_text())
        have = {tuple(sorted((r["a"], r["b"]))): r for r in pv["results"]}
        for key, row in have.items():
            row["rule"] = pairs.get(key)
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
        gold_rows = json.loads((data_dir(ds) / "gold.json").read_text())["contradictions"]
        gold = {tuple(sorted((g["a"], g["b"]))) for g in gold_rows}
        have = {tuple(sorted((r["a"], r["b"]))) for r in json.loads((run / "pv.json").read_text())["results"]}
        pairs = rule_pairs(reqs)
        new = set(pairs) - have
        by_rule = {name: sum(1 for p in new if pairs[p].startswith(name)) for name in ("only_actor", "quantity")}
        print(f"{ds:12} rule pairs {len(pairs):3} (real {len(set(pairs) & gold)}) | new candidates {len(new):3} "
              f"{by_rule} -> new real conflicts {len(new & gold)} | still missing {len(gold - have - new)}")
        for p in sorted(new & gold):
            print("     NEW REAL:", pairs[p])


if __name__ == "__main__":
    main()
