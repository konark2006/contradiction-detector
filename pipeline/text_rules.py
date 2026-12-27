"""Text rules: simple checks that read two requirement sentences directly (no model, under a second).

Each rule gets two sentences and returns None (rule does not apply) or a short list explaining why it applies.

Rules that say "this IS a conflict":
  operator_flip   the same sentence with a comparison flipped
                  "at least 5 users" vs "at most 5 users", "before login" vs "after login"
  only_list       one sentence says "only" and keeps part of the other's list
                  "check ICD and CPT codes" vs "only check ICD codes"
  modality_flip   the same sentence, but one says "not / never / cannot" (at least 85% the same words)
                  "the system shall log errors" vs "the system shall not log errors"

Rules that say "this is NOT a conflict":
  identical_text       the same sentence twice (a duplicate)
  opposite_conditions  the same rule under conditions that can never both be true
                       "If a UAV has pending plans, ..." vs "If a UAV does not have pending plans, ..."
  both_prohibit        both sentences forbid something, and nothing else differs between them
  subset               one sentence is a shorter copy of the other ("unique ID" vs "ID")

pair_rules(a, b) runs all of them (used by the latest pipeline). Running this file on its own (the v7 pipeline):
  python pipeline/text_rules.py uav        -> runs/<dataset>/text_rules.json
"""
import re
import time
from collections import Counter
from difflib import SequenceMatcher

from common import checked_pairs, dataset_arg, load, out_dir, save, texts


# ---------------------------------------------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------------------------------------------

def words(text):
    """The words of a sentence in lower case, keeping comparison signs: "At most 5 >= x" -> ["at", "most", "5", ">=", "x"]"""
    return re.findall(r"[a-z0-9]+|[<>=]+", text.lower())


def plain_words(text):
    """Only letters and digits: "Users can't log in" -> ["users", "can", "t", "log", "in"]"""
    return re.findall(r"[a-z0-9]+", text.lower())


def singular(word):
    """A very simple singular: "users" -> "user" (but "access", "status" and "analysis" stay as they are)."""
    if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


# ---------------------------------------------------------------------------------------------------------------
# Rule 1: operator_flip  ("at least" vs "at most")
# ---------------------------------------------------------------------------------------------------------------

# Each comparison phrase and what kind of comparison it is
COMPARISONS = {
    "at least": "MIN", "no less than": "MIN", "not less than": "MIN", "minimum": "MIN", ">=": "MIN",
    "more than": "GT", "greater than": "GT", "above": "GT", "exceed": "GT", "over": "GT", ">": "GT",
    "at most": "MAX", "no more than": "MAX", "not more than": "MAX", "maximum": "MAX", "up to": "MAX", "<=": "MAX",
    "less than": "LT", "fewer than": "LT", "below": "LT", "under": "LT", "<": "LT",
    "before": "BEFORE", "after": "AFTER",
}
# Pairs of comparison kinds that point in opposite directions
OPPOSITE = {("MIN", "MAX"), ("GT", "LT"), ("MIN", "LT"), ("GT", "MAX"), ("BEFORE", "AFTER")}


def phrase_pattern(phrase):
    """A regex for one phrase: whole words for "at least", as-is for signs like ">="."""
    if phrase[0].isalpha():
        return r"\b" + re.escape(phrase) + r"\b"
    return re.escape(phrase)


# Longest phrases first, so "no less than" wins over "less than"
COMPARISON_RE = re.compile("|".join(phrase_pattern(p) for p in sorted(COMPARISONS, key=len, reverse=True)))


def skeleton(text):
    """The sentence with every comparison phrase replaced by "opx", and the list of comparison kinds found.
    "at least 5 users" -> ("opx 5 users", ["MIN"])"""
    text = text.lower()
    kinds = [COMPARISONS[match.group(0)] for match in COMPARISON_RE.finditer(text)]
    rest = " ".join(words(COMPARISON_RE.sub(" opx ", text)))
    return rest, kinds


def operator_flip(a, b):
    """Conflict if both sentences are the same except for comparisons that point in opposite directions."""
    rest_a, kinds_a = skeleton(a)
    rest_b, kinds_b = skeleton(b)
    if rest_a != rest_b or len(kinds_a) != len(kinds_b) or kinds_a == kinds_b:
        return None
    changed = [(x, y) for x, y in zip(kinds_a, kinds_b) if x != y]
    for x, y in changed:
        if (x, y) not in OPPOSITE and (y, x) not in OPPOSITE:
            return None
    return [f"{x} vs {y}" for x, y in changed]


# ---------------------------------------------------------------------------------------------------------------
# Rule 2: only_list  ("check ICD and CPT codes" vs "only check ICD codes")
# ---------------------------------------------------------------------------------------------------------------

def only_list(a, b):
    """Conflict if one sentence says "only" and keeps just part of what the other sentence lists."""
    for x, y in ((a, b), (b, a)):
        words_x, words_y = set(words(x)), set(words(y))
        if "only" in words_x and "only" not in words_y:
            kept = words_x - {"only"}                # what the "only" sentence still allows
            dropped = words_y - kept                 # what the other sentence has in addition
            if kept and kept <= words_y and 1 <= len(dropped) <= 4 and len(kept) >= 0.7 * len(words_y):
                return sorted(dropped)
    return None


# ---------------------------------------------------------------------------------------------------------------
# Rule 3: opposite_conditions  ("If a UAV has plans" vs "If a UAV does not have plans")
# ---------------------------------------------------------------------------------------------------------------

CONDITION_RE = re.compile(r"^\s*(?:if|when|whenever|while|unless|once|in case)\b(.*?)(?:,|\bthen\b)", re.I)
NEGATION_RE = re.compile(r"\b(not|no|never|none|without|cannot|doesn't|don't|isn't)\b")
FILLER = {"not", "no", "any", "does", "do", "doesn't", "don't", "is", "are", "isn't", "a", "an", "the", "have", "has"}


def condition(text):
    """The "if ..." part at the start of a sentence, or None. "If it rains, stay inside" -> "it rains" """
    match = CONDITION_RE.match(text)
    if match:
        return match.group(1).strip()
    return None


def opposite_conditions(a, b):
    """NOT a conflict if the two rules apply under conditions that negate each other (they never apply together)."""
    cond_a, cond_b = condition(a), condition(b)
    if not cond_a or not cond_b:
        return None
    negated_a = bool(NEGATION_RE.search(cond_a.lower()))
    negated_b = bool(NEGATION_RE.search(cond_b.lower()))
    core_a = {w for w in words(cond_a) if w not in FILLER}
    core_b = {w for w in words(cond_b) if w not in FILLER}
    if negated_a != negated_b and core_a == core_b:
        return [cond_a, cond_b]
    return None


# ---------------------------------------------------------------------------------------------------------------
# Rule 4: identical_text  (a duplicate)
# ---------------------------------------------------------------------------------------------------------------

def identical_text(a, b):
    """NOT a conflict: the same sentence twice."""
    if words(a) == words(b):
        return ["duplicate"]
    return None


# ---------------------------------------------------------------------------------------------------------------
# Rules 5-7 (chosen on the dev files for the latest pipeline): modality_flip, both_prohibit, subset
# ---------------------------------------------------------------------------------------------------------------

NEGATIVE_RE = re.compile(r"\b(not|never|no|cannot|can't|won't|shan't|mustn't|forbidden|prohibited|nor)\b|n't\b", re.I)
MODAL_WORDS = {"shall", "must", "will", "should", "may", "can", "cannot", "would", "could", "need", "needs"}
NEGATIVE_WORDS = {"not", "never", "no", "cannot", "nor", "t", "forbidden", "prohibited"}
STOP_WORDS = {"the", "a", "an", "to", "of", "and", "or", "in", "on", "for", "be", "is", "are", "by", "with", "that",
              "which", "its", "their", "all", "each", "any", "it", "this", "as", "at", "from", "able",
              "system"} | MODAL_WORDS
NUMBER_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
                "ten": 10, "twice": 2, "once": 1, "single": 1}
OPPOSITE_WORDS = {frozenset(pair) for pair in [
    ("enable", "disable"), ("enabled", "disabled"), ("allow", "prevent"), ("allow", "forbid"), ("allow", "deny"),
    ("allowed", "forbidden"), ("permit", "prohibit"), ("automatic", "manual"), ("automatically", "manually"),
    ("mandatory", "optional"), ("required", "optional"), ("always", "never"), ("encrypted", "unencrypted"),
    ("public", "private"), ("visible", "hidden"), ("include", "exclude"), ("accept", "reject"), ("show", "hide"),
    ("lock", "unlock"), ("online", "offline"), ("minimum", "maximum"), ("before", "after"), ("first", "last"),
    ("increase", "decrease"), ("start", "stop"), ("same", "different"), ("automatically", "request")]}


def is_negative(text):
    """True if the sentence says "not", "never", "cannot", "forbidden", ..."""
    return bool(NEGATIVE_RE.search(text))


def content_words(text):
    """The meaningful words (no stop words, no negations, no numbers), in singular."""
    result = set()
    for w in plain_words(text):
        if w in STOP_WORDS or w in NEGATIVE_WORDS or w.isdigit() or w in NUMBER_WORDS:
            continue
        result.add(singular(w))
    return result


def numbers_with_units(text):
    """Every number with the word after it: "keep 30 days, max 2 copies" -> [(30.0, "day"), (2, "copie")]"""
    tokens = plain_words(text)
    result = []
    for i, token in enumerate(tokens):
        if token.isdigit() or token in NUMBER_WORDS:
            value = float(token) if token.isdigit() else NUMBER_WORDS[token]
            unit = singular(tokens[i + 1]) if i + 1 < len(tokens) else ""
            result.append((value, unit))
    return result


def something_differs(a, b):
    """True if the sentences differ in a way that matters: an opposite word ("enable" vs "disable"),
    a different number for the same unit ("5 users" vs "10 users"), or "only" in just one of them."""
    only_in_a = set(plain_words(a)) - set(plain_words(b))
    only_in_b = set(plain_words(b)) - set(plain_words(a))
    for x in only_in_a:
        for y in only_in_b:
            if frozenset((x, y)) in OPPOSITE_WORDS:
                return True
    for value_a, unit_a in numbers_with_units(a):
        for value_b, unit_b in numbers_with_units(b):
            if unit_a and unit_a == unit_b and value_a != value_b:
                return True
    return ("only" in plain_words(a)) != ("only" in plain_words(b))


def modality_flip(a, b):
    """Conflict: one sentence is negative, the other is not, and otherwise they are at least 85% the same."""
    def without_modals(text):
        return [w for w in plain_words(text) if w not in NEGATIVE_WORDS and w not in MODAL_WORDS]
    if is_negative(a) != is_negative(b):
        if SequenceMatcher(None, without_modals(a), without_modals(b)).ratio() >= 0.85:
            return ["shall vs shall not"]
    return None


def both_prohibit(a, b):
    """NOT a conflict: both forbid something and nothing important differs."""
    if is_negative(a) and is_negative(b) and not something_differs(a, b):
        return ["both forbid it"]
    return None


def subset(a, b):
    """NOT a conflict: one sentence's words are all inside the other (a narrower copy), same polarity."""
    words_a, words_b = content_words(a), content_words(b)
    one_inside_other = words_a < words_b or words_b < words_a
    if one_inside_other and is_negative(a) == is_negative(b) and not something_differs(a, b):
        return ["one is a narrower copy of the other"]
    return None


# ---------------------------------------------------------------------------------------------------------------
# All rules together
# ---------------------------------------------------------------------------------------------------------------

CONFLICT_RULES = ("operator_flip", "only_list", "modality_flip")
NO_CONFLICT_RULES = ("identical_text", "opposite_conditions", "both_prohibit", "subset")
ALL_RULES = [
    ("identical_text", identical_text),
    ("operator_flip", operator_flip),
    ("only_list", only_list),
    ("opposite_conditions", opposite_conditions),
    ("modality_flip", modality_flip),
    ("both_prohibit", both_prohibit),
    ("subset", subset),
]
PV_RULES = ALL_RULES   # older name, kept so old scripts still work


def pair_rules(a, b):
    """Run every rule on sentences a and b. Returns {rule name: why} for the rules that apply."""
    found = {}
    for name, rule in ALL_RULES:
        why = rule(a, b)
        if why:
            found[name] = why
    return found


# ---------------------------------------------------------------------------------------------------------------
# The v7 pipeline step (the first four rules on the pairs the judges checked)
# ---------------------------------------------------------------------------------------------------------------

def main():
    ds = dataset_arg()
    run = out_dir(ds)
    start = time.time()
    text = texts(run)
    v7_rules = [("identical_text", identical_text), ("operator_flip", operator_flip),
                ("only_list", only_list), ("opposite_conditions", opposite_conditions)]
    found = []
    for id_a, id_b in checked_pairs(run):
        for name, rule in v7_rules:
            why = rule(text[id_a], text[id_b])
            if why:
                found.append({"a": id_a, "b": id_b, "rule": name, "why": why})
    save(run / "text_rules.json", {"seconds": round(time.time() - start, 3), "found": found})
    print(f"text rules: {len(found)} hits {dict(Counter(f['rule'] for f in found))}")


if __name__ == "__main__":
    main()
