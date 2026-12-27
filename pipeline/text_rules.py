"""Text-level logic rules over the pairs ALICE judged (no model, under a second).

The Prolog rules (prolog_check.py) work on Qwen's fact cards, which drop details like "<" vs ">". These four rules
read the sentences themselves, and only fire on near-identical pairs, so they are precise:
  operator_flip         the same sentence with a comparison flipped: "<" vs ">", "at least" vs "at most",
                        "more than" vs "less than", "before" vs "after", "minimum" vs "maximum"     -> conflict
  only_list             one sentence says "only" and keeps part of the other's list:
                        "check ICD and CPT codes" vs "only check ICD codes"                          -> conflict
  opposite_conditions   the same rule under conditions that negate each other, so both never apply at once:
                        "If a UAV has pending plans" vs "If a UAV does not have any pending plans"  -> NOT a conflict
  identical_text        the same sentence twice (a duplicate, not a contradiction)                  -> NOT a conflict
Three more, chosen on the dev files (uav, small, promise-p2, broker) for the propose-verify mode:
  modality_flip         the same sentence, one with "not/never/cannot" (>= 85% the same words)    -> conflict
  both_prohibit         both forbid something, with no opposite word / number / "only" difference  -> NOT a conflict
  subset                one sentence's content words are all in the other, same polarity, no such
                        difference ("unique ID" vs "ID")                                             -> NOT a conflict
report.py uses them: the two conflict rules raise a pair the judges missed to "likely", the two
"not a conflict" rules move a finding down to "worth a look".
Output: runs/<dataset>/text_rules.json
Usage:  python pipeline/text_rules.py uav
"""
import re
import time
from collections import Counter

from common import checked_pairs, dataset_arg, load, out_dir, save, texts

OPS = [("at least", "MIN"), ("no less than", "MIN"), ("not less than", "MIN"), ("minimum", "MIN"),
       ("more than", "GT"), ("greater than", "GT"), ("above", "GT"), ("exceed", "GT"), ("over", "GT"),
       ("at most", "MAX"), ("no more than", "MAX"), ("not more than", "MAX"), ("maximum", "MAX"), ("up to", "MAX"),
       ("less than", "LT"), ("fewer than", "LT"), ("below", "LT"), ("under", "LT"),
       ("before", "BEFORE"), ("after", "AFTER"), (">=", "MIN"), ("<=", "MAX"), (">", "GT"), ("<", "LT")]
OPPOSITE = {("MIN", "MAX"), ("GT", "LT"), ("MIN", "LT"), ("GT", "MAX"), ("BEFORE", "AFTER")}
NEG = re.compile(r"\b(not|no|never|none|without|cannot|doesn't|don't|isn't)\b")
FILLER = {"not", "no", "any", "does", "do", "doesn't", "don't", "is", "are", "isn't", "a", "an", "the", "have", "has"}
COND = re.compile(r"^\s*(?:if|when|whenever|while|unless|once|in case)\b(.*?)(?:,|\bthen\b)", re.I)


def words(t):
    return re.findall(r"[a-z0-9]+|[<>=]+", t.lower())


OP_KIND = dict(OPS)
OP_RE = re.compile("|".join((re.escape(p) if not p[0].isalpha() else r"\b" + re.escape(p) + r"\b")
                            for p in sorted(OP_KIND, key=len, reverse=True)))


def skeleton(t):
    """Text with comparison phrases replaced by "opx", and the list of their kinds in order (longest phrase wins)."""
    t = t.lower()
    kinds = [OP_KIND[m.group(0)] for m in OP_RE.finditer(t)]
    return " ".join(words(OP_RE.sub(" opx ", t))), kinds


def operator_flip(a, b):
    sa, ka = skeleton(a)
    sb, kb = skeleton(b)
    if sa != sb or len(ka) != len(kb) or ka == kb:
        return None
    pairs = [(x, y) for x, y in zip(ka, kb) if x != y]
    if all((x, y) in OPPOSITE or (y, x) in OPPOSITE for x, y in pairs):
        return [f"{x} vs {y}" for x, y in pairs]
    return None


def only_list(a, b):
    for x, y in ((a, b), (b, a)):
        wx, wy = words(x), words(y)
        if "only" in wx and "only" not in wy:
            rest = set(wx) - {"only"}
            extra = set(wy) - rest
            if rest and rest <= set(wy) and 1 <= len(extra) <= 4 and len(rest) >= 0.7 * len(set(wy)):
                return sorted(extra)
    return None


def condition(t):
    m = COND.match(t)
    return m.group(1).strip() if m else None


def opposite_conditions(a, b):
    ca, cb = condition(a), condition(b)
    if not ca or not cb:
        return None
    na, nb = bool(NEG.search(ca.lower())), bool(NEG.search(cb.lower()))
    core = lambda c: {w for w in words(c) if w not in FILLER}
    if na != nb and core(ca) == core(cb):
        return [ca, cb]
    return None


def identical_text(a, b):
    return ["duplicate"] if words(a) == words(b) else None


# ---- the three rules added for propose-verify (pure text, no model)
NEG_ANY = re.compile(r"\b(not|never|no|cannot|can't|won't|shan't|mustn't|forbidden|prohibited|nor)\b|n't\b", re.I)
MODALS = {"shall", "must", "will", "should", "may", "can", "cannot", "would", "could", "need", "needs"}
NEGW = {"not", "never", "no", "cannot", "nor", "t", "forbidden", "prohibited"}
STOP = {"the", "a", "an", "to", "of", "and", "or", "in", "on", "for", "be", "is", "are", "by", "with", "that",
        "which", "its", "their", "all", "each", "any", "it", "this", "as", "at", "from", "able", "system"} | MODALS
NUMW = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
        "ten": 10, "twice": 2, "once": 1, "single": 1}
ANTONYMS = {frozenset(p) for p in [
    ("enable", "disable"), ("enabled", "disabled"), ("allow", "prevent"), ("allow", "forbid"), ("allow", "deny"),
    ("allowed", "forbidden"), ("permit", "prohibit"), ("automatic", "manual"), ("automatically", "manually"),
    ("mandatory", "optional"), ("required", "optional"), ("always", "never"), ("encrypted", "unencrypted"),
    ("public", "private"), ("visible", "hidden"), ("include", "exclude"), ("accept", "reject"), ("show", "hide"),
    ("lock", "unlock"), ("online", "offline"), ("minimum", "maximum"), ("before", "after"), ("first", "last"),
    ("increase", "decrease"), ("start", "stop"), ("same", "different"), ("automatically", "request")]}


def _toks(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def _sing(w):
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")) else w


def _neg(t):
    return bool(NEG_ANY.search(t))


def _content(t):
    return {_sing(w) for w in _toks(t) if w not in STOP and w not in NEGW and not w.isdigit() and w not in NUMW}


def _numbers(t):
    w = _toks(t)
    return [(float(x) if x.isdigit() else NUMW[x], _sing(w[i + 1]) if i + 1 < len(w) else "")
            for i, x in enumerate(w) if x.isdigit() or x in NUMW]


def _differs(a, b):
    """an opposite word, a different number for the same unit, or "only" in just one of them"""
    da, db = set(_toks(a)) - set(_toks(b)), set(_toks(b)) - set(_toks(a))
    if any(frozenset((x, y)) in ANTONYMS for x in da for y in db):
        return True
    if any(ua and ua == ub and va != vb for va, ua in _numbers(a) for vb, ub in _numbers(b)):
        return True
    return ("only" in _toks(a)) != ("only" in _toks(b))


def modality_flip(a, b):
    from difflib import SequenceMatcher
    strip = lambda t: [w for w in _toks(t) if w not in NEGW and w not in MODALS]
    if _neg(a) != _neg(b) and SequenceMatcher(None, strip(a), strip(b)).ratio() >= 0.85:
        return ["shall vs shall not"]
    return None


def both_prohibit(a, b):
    return ["both forbid it"] if _neg(a) and _neg(b) and not _differs(a, b) else None


def subset(a, b):
    ca, cb = _content(a), _content(b)
    if (ca < cb or cb < ca) and _neg(a) == _neg(b) and not _differs(a, b):
        return ["one is a narrower copy of the other"]
    return None


CONFLICT_RULES = ("operator_flip", "only_list", "modality_flip")
NO_CONFLICT_RULES = ("identical_text", "opposite_conditions", "both_prohibit", "subset")
PV_RULES = (("identical_text", identical_text), ("operator_flip", operator_flip), ("only_list", only_list),
            ("opposite_conditions", opposite_conditions), ("modality_flip", modality_flip),
            ("both_prohibit", both_prohibit), ("subset", subset))


def pair_rules(a, b):
    """All rules for the propose-verify mode: {rule name: evidence} for the rules that fire on texts a, b."""
    return {name: w for name, fn in PV_RULES if (w := fn(a, b))}


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    t0 = time.time()
    text = texts(run)
    found = []
    for pa, pb in checked_pairs(run):
        r = {"a": pa, "b": pb}
        a, b = text[pa], text[pb]
        for name, fn in (("identical_text", identical_text), ("operator_flip", operator_flip),
                         ("only_list", only_list), ("opposite_conditions", opposite_conditions)):
            w = fn(a, b)
            if w:
                found.append({"a": r["a"], "b": r["b"], "rule": name, "why": w})
    save(run / "text_rules.json", {"seconds": round(time.time() - t0, 3), "found": found})
    print(f"text rules: {len(found)} hits {dict(Counter(f['rule'] for f in found))}")


if __name__ == "__main__":
    main()
