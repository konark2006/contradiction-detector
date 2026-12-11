"""Step 6: Prolog rules over the fact cards (facts.py), plus the fact filter used before Kev (same_topic).

Each fact is normalised (lowercase, singular, synonyms, "not editable" -> not_editable, numbers -> words) and
written as a Prolog fact req(Id, Subject, Action, Object, Modality, Condition, Qualifiers, Quantity, Manner,
Target, Only). rules.pl then finds conflicts, each with the rule that fired:
  modality_clash, negated_qualifier, exclusive_values, different_spec, only_violation, numeric_limit,
  forbidden_chain (multi-hop)
The rules run in well under a second. Needs SWI-Prolog (brew install swi-prolog); without it the step is skipped.
Output: runs/<dataset>/prolog.json
Usage:  python pipeline/prolog_check.py uav
"""
import re
import shutil
import subprocess
import time
from pathlib import Path

from common import dataset_arg, load, out_dir, save

BROAD_SUBJECTS = {"system", "service", "all", "every", "each", "component", "platform"}

ARTICLES = {"a", "an", "the", "its", "their", "uav's", "his", "her"}
NUMBERS = {"a": "one", "an": "one", "one": "one", "single": "one", "1": "one", "two": "two", "2": "two",
           "three": "three", "3": "three", "four": "four", "five": "five", "each": "all", "every": "all",
           "all": "all", "any": "all", "multiple": "multiple", "several": "multiple", "many": "multiple"}
# synonyms so that rules can match (generic, small)
SYN = {"drone": "uav", "uavs": "uav", "plans": "plan", "identifier": "id", "upon request": "on request",
       "when requested": "on request", "on demand": "on request", "automatic": "automatically",
       "predefined": "pre defined", "pre-defined": "pre defined", "user-defined": "user defined",
       "approximately": "approximate", "exactly": "exact"}
# generic mutually exclusive values (domain-independent antonyms)
EXCLUSIVE = [("current", "past"), ("automatically", "on_request"), ("automatically", "manually"),
             ("specific", "all"), ("some", "all"), ("exact", "approximate"), ("different", "same"),
             ("pre_defined", "user_defined"), ("one", "multiple"), ("one", "all"), ("concurrently", "sequentially"),
             ("synchronous", "asynchronous"), ("encrypted", "plain_text"), ("enabled", "disabled"),
             ("mandatory", "optional"), ("public", "private"), ("local", "remote"), ("visible", "hidden"),
             ("minimum", "maximum"), ("before", "after"), ("first", "last"), ("ground", "air"),
             ("all", "most"), ("all", "none"), ("all", "several"), ("always", "never"), ("always", "sometimes"),
             ("full", "partial"), ("required", "optional")]


def sing(w):
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def norm_text(s, drop_articles=True):
    if s is None:
        return ""
    s = str(s).lower().replace("_", " ")
    for a, b in SYN.items():
        s = re.sub(rf"\b{re.escape(a)}\b", b, s)
    s = re.sub(r"[^a-z0-9 \-]", " ", s).replace("-", " ")
    words = [sing(w) for w in s.split() if not (drop_articles and w in ARTICLES)]
    return " ".join(SYN.get(w, w) for w in words)


def atom(s):
    s = norm_text(s).strip().replace(" ", "_")
    return s or "none"


def subject(s):
    s = norm_text(s)
    if s.endswith(" system") and s != "system":
        s = s[: -len(" system")]
    return s.replace(" ", "") or "system"


def obj_head(s):
    w = norm_text(s).split()
    return w[-1] if w else "none"


def quantity(q):
    if q in (None, "", "null"):
        return "none"
    t = norm_text(q, drop_articles=False)
    if t in NUMBERS:
        return NUMBERS[t]
    return t.replace(" ", "_") or "none"


def condition(c):
    if not c:
        return "none"
    stop = {"is", "are", "be", "been", "when", "if", "a", "an", "the", "then", "of", "to"}
    return "_".join(w for w in norm_text(c).split() if w not in stop) or "none"


def q(x):
    """Prolog-quoted atom."""
    return "'" + str(x).replace("\\", "\\\\").replace("'", "\\'") + "'"


def write_pl(ds, facts):
    """Facts + lexicon (negations, exclusive values) as a Prolog file."""
    lines = [":- style_check(-discontiguous)."]
    all_quals = set()
    for f in facts:
        all_quals |= set(f["quals"])
        ql = "[" + ",".join(q(x) for x in f["quals"]) + "]"
        lines.append(f"req({f['id']},{q(f['s'])},{q(f['a'])},{q(f['o'])},{f['m']},{q(f['c'])},{ql},"
                     f"{q(f['n'])},{q(f['mn'])},{q(f['t'])},{f['only']}).")
        lim = f["limit"]
        if isinstance(lim, dict) and lim.get("kind") in ("max", "min", "exact"):
            try:
                lines.append(f"limit({f['id']},{lim['kind']},{float(lim['value'])}).")
            except (TypeError, ValueError):
                pass
        if f["m"] == "must" and f["a"] in ("call", "use", "depend", "depend_on", "send", "forward", "access"):
            tgt = f["t"] if f["t"] != "none" else f["o"]
            lines.append(f"depends({q(f['s'])},{q(tgt)},{f['id']}).")
    for qual in sorted(all_quals):
        if not qual.startswith("not_"):
            lines.append(f"neg_of({q(qual)},{q('not_' + qual)}).")
    for a, b in EXCLUSIVE:
        lines.append(f"exclusive({a},{b}).")
    # different numbers are exclusive quantities
    nums = ["one", "two", "three", "four", "five", "up_to_three", "up_to_two", "multiple"]
    for i, a in enumerate(nums):
        for b in nums[i + 1:]:
            lines.append(f"exclusive({a},{b}).")
    path = out_dir(ds) / "facts.pl"
    path.write_text("\n".join(lines) + "\n")
    return path


def normalise(rid_to_fact):
    """{requirement id: raw fact} -> list of normalised records (missing facts are skipped)."""
    facts = []
    for n, (rid, f) in enumerate(rid_to_fact.items(), 1):
        if not f:
            continue
        mod = str(f.get("modality") or "must").lower().replace(" ", "_")
        mod = mod if mod in ("must", "must_not", "may") else "must"
        quals = set()
        for x in f.get("qualifiers") or []:
            t = norm_text(x)
            if t.startswith("not ") or t.startswith("non "):
                t = "not_" + t.split(" ", 1)[1].replace(" ", "_")
            quals.add(t.replace(" ", "_"))
        quals.discard("")
        facts.append(dict(id=f"r{n}", rid=rid, s=subject(f.get("subject")), a=atom(f.get("action")),
                          o=obj_head(f.get("object")), m=mod, c=condition(f.get("condition")), quals=sorted(quals),
                          n=quantity(f.get("quantity")), mn=atom(f.get("manner")),
                          t=subject(f.get("target")) if f.get("target") else "none",
                          only="true" if f.get("only") is True else "false", limit=f.get("limit"),
                          obj_words=set(norm_text(f.get("object")).split())))
    return facts


def topic(fact):
    """What a requirement is about, for the fact filter: its subject and the words of its object."""
    if not fact:
        return None
    return {"subject": subject(fact.get("subject")), "object": set(norm_text(fact.get("object")).split())}


def same_topic(ta, tb):
    """Could two requirements be about the same thing? Lenient on purpose: a missing fact, or a broad subject
    ("the system", "all services"), always counts as possibly the same."""
    if ta is None or tb is None:
        return True
    if any(w in BROAD_SUBJECTS for w in re.findall(r"[a-z]+", ta["subject"] + " " + tb["subject"])):
        return True
    return ta["subject"] == tb["subject"] or bool(ta["object"] & tb["object"])


def run_rules(facts_path):
    goal = ("all_conflicts(L), forall(member(c(X,Y,R,W),L), "
            "(format('~w\t~w\t~w\t', [X,Y,R]), print(W), nl)), halt.")
    rules = Path(__file__).parent / "rules.pl"
    res = subprocess.run(["swipl", "-q", "-g", goal, "-t", "halt(1)", str(rules), str(facts_path)],
                         capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit("Prolog failed: " + res.stderr[-500:])
    return [line.split("	", 3) for line in res.stdout.strip().splitlines() if line]


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    if not shutil.which("swipl"):
        save(run / "prolog.json", {"skipped": "SWI-Prolog is not installed", "conflicts": []})
        print("warning: SWI-Prolog not installed (brew install swi-prolog); Prolog step skipped")
        return
    t0 = time.time()
    facts = normalise(load(run / "facts.json"))
    path = write_pl(ds, facts)
    rid = {f["id"]: f["rid"] for f in facts}
    found = {}
    for x, y, rule, why in run_rules(path):
        a, b = sorted((rid[x], rid[y]))
        found.setdefault((a, b), []).append({"rule": rule, "why": why})
    conflicts = [{"a": a, "b": b, "rules": rules} for (a, b), rules in sorted(found.items())]
    save(run / "prolog.json", {"seconds": round(time.time() - t0, 2), "facts": len(facts), "conflicts": conflicts})
    print(f"Prolog: {len(facts)} facts, {len(conflicts)} conflicting pairs in {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
