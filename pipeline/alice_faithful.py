"""Step 8, Judge 2: Gärtner's original ALICE decision tree (TU Berlin PhD thesis 2024, chapter 5 and appendix
5.9), re-implemented as described there, run with Qwen3.5-9B on the pairs Judge 1 checked (alice.json).
When both judges flag a pair, the report marks it "confirmed".

  - Preprocessing (5.5.2): data reduction ("<" -> "is smaller than"), then trigger words find the condition;
    each requirement becomes condition / variable / action ("If the threshold is reached, the controller must
    limit the speed" -> condition "the threshold is reached", variable "the controller", action "must limit ...").
  - The decision tree (Figure 5-3), answered as in the appendix:
      Q1 same effect variable?       exact string match, otherwise the LLM ("are the words ... similar?")
      Q2 one action includes other?  not implemented (as in the thesis: subalterns count as contrary)
      Q3 actions mutually exclusive? a negation word in one action only -> remove it and ask "similar?"
      Q4 actions inconsistent?       the LLM: "could the following statements potentially contradict ...?"
      Q5 is there a condition?       grammar (the thesis found GPT-3 unreliable here)
      Q6 same condition?             string similarity >= 95%
      Q7 can conditions co-occur?    the LLM: "can the following states occur at the same time?"
    An answer counts as "yes" when "yes" appears in it (max 5 tokens, greedy), as in the thesis.
  - Differences: GPT-3 text-davinci-003 is retired, so Qwen3.5-9B answers the same prompts; the German ParZu
    parser is replaced by English trigger words and modal verbs.
Answers are cached per prompt (alice_faithful_cache.json), so a stopped run continues where it left off.
Output: runs/<dataset>/alice_faithful.json
Usage:  python pipeline/alice_faithful.py uav      (Kev must be stopped: Qwen needs the memory)
"""
import difflib
import re
import time

from common import QWEN, dataset_arg, limit_mlx_memory, load, out_dir, pair_key, save

BATCH = 8
SIM_CONDITION = 0.95                     # Q6 threshold from the thesis
NEGATIONS = ["not equal", "neither", "nowhere", "without", "never", "none", "only", "not"]
MODAL = re.compile(r"\b(shall|must|should|will|may|can|has to|have to|is required to|are required to|"
                   r"needs to|need to)\b", re.I)
TRIGGER = r"(if|when|whenever|while|once|as soon as|in case|unless|until|upon|during|after|before|" \
          r"provided that|in the event that|in the event of|given that)"
LEADING = re.compile(rf"^\s*{TRIGGER}\b", re.I)
TRAILING = re.compile(r",?\s+\b(if|when|whenever|while|once|as soon as|in case|unless|until|provided that)\b",
                      re.I)

PROMPTS = {   # verbatim from the thesis appendix (Figures 5-8 to 5-12)
    "q1": 'are the words "{}" similar to words "{}"? Yes or No?',
    "q3": "Are the following sentences similar to each other?:\n- {}\n- {}?",
    "q4": 'could the following statements potentially contradict each other?\n- "it must {}"\n- "it must {}"'
          "\n\nAnswer 1: ",
    "q7": "can the following states occur at the same time? Yes or no?:\n1. {} \n2. {}",
}

# ---------- preprocessing (grammar rules, no model) ----------

def reduce_text(t):
    """Data reduction (thesis 5.5.2): symbols to words, markup removed."""
    t = re.sub(r"_([A-Za-z0-9]+)_", r"\1", t)
    for a, b in (("<=", " is at most "), (">=", " is at least "), ("<", " is smaller than "),
                 (">", " is greater than "), ("!=", " is not equal to "), ("=", " equals "), ("&", " and ")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip().rstrip(".")


def constituents(text):
    """-> {condition, variable, action, bare}. bare = the action without its modal verb (for "it must {}")."""
    t = reduce_text(text)
    m = MODAL.search(t)
    condition = None
    if not m:
        return {"condition": None, "variable": "", "action": t, "bare": t}
    main = t
    if LEADING.match(t):                                    # "If X, [then when Y,] the Z shall ..."
        comma = t.rfind(",", 0, m.start())
        if comma > 0:
            condition, main = t[:comma].strip(), t[comma + 1:].strip()
            condition = LEADING.sub("", condition, count=1).strip(" ,")
            main = re.sub(r"^then\b\s*", "", main, flags=re.I)
    m = MODAL.search(main)
    variable, action = main[:m.start()].strip(" ,"), main[m.start():].strip()
    tail = TRAILING.search(action)                          # "... shall do X if Y"
    if tail and condition is None:
        condition, action = action[tail.end():].strip(" ,"), action[:tail.start()].strip(" ,")
    bare = MODAL.sub("", action, count=1).strip()
    return {"condition": condition or None, "variable": variable, "action": action, "bare": bare}


def has_negation(s):
    s = s.lower()
    return any(re.search(rf"\b{re.escape(n)}\b", s) for n in NEGATIONS)


def drop_negations(s):
    for n in NEGATIONS:
        s = re.sub(rf"\b{re.escape(n)}\b", " ", s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip()


def similar(a, b):
    return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()


# ---------- the LLM ----------

class Qwen:
    def __init__(self):
        from mlx_lm import batch_generate, load as load_model
        limit_mlx_memory(8.0)
        self.batch_generate = batch_generate
        self.model, self.tok = load_model(QWEN)

    def answer(self, items):
        """items: list of (kind, x, y) -> list of (yes?, raw text)"""
        prompts = [self.tok.apply_chat_template([{"role": "user", "content": PROMPTS[k].format(x, y)}],
                                                add_generation_prompt=True, tokenize=True, enable_thinking=False)
                   for k, x, y in items]
        outs = self.batch_generate(self.model, self.tok, prompts, max_tokens=5).texts   # greedy = temperature 0
        return [("yes" in o.lower(), o.strip()) for o in outs]


# ---------- the decision tree, asked in rounds so every round can be batched ----------

def main():
    ds = dataset_arg()
    run = out_dir(ds)
    reqs = load(run / "requirements.json")
    parts = {r["id"]: constituents(r["text"]) for r in reqs}
    pairs = sorted({pair_key(r["a"], r["b"]) for r in load(run / "alice.json")["results"]})
    out_file = run / "alice_faithful.json"
    cache_file = run / "alice_faithful_cache.json"
    cache = load(cache_file) if cache_file.exists() else {}
    model = None
    t0 = time.time()
    asked = [0]

    def ask(items, label):
        """Answer (kind, x, y) questions, from the cache where possible; returns {key: yes?}"""
        nonlocal model
        keys = {f"{k}|{x}|{y}": (k, x, y) for k, x, y in items}
        todo = [k for k in keys if k not in cache]
        print(f"{label}: {len(keys)} different questions, {len(todo)} new", flush=True)
        if todo and model is None:
            model = Qwen()
        for i in range(0, len(todo), BATCH):
            chunk = todo[i:i + BATCH]
            for k, (yes, raw) in zip(chunk, model.answer([keys[k] for k in chunk])):
                cache[k] = {"yes": yes, "raw": raw}
            asked[0] += len(chunk)
            if (i // BATCH) % 25 == 0 or i + BATCH >= len(todo):
                save(cache_file, cache)
                print(f"{label}: {min(i + BATCH, len(todo))}/{len(todo)} ({time.time() - t0:.0f}s)", flush=True)
        return {k: cache[k]["yes"] for k in keys}

    def key(kind, x, y):
        return f"{kind}|{x}|{y}"

    # Q1: same effect variable? (exact match, else the LLM)
    need = [("q1", parts[a]["variable"], parts[b]["variable"]) for a, b in pairs
            if parts[a]["variable"].lower() != parts[b]["variable"].lower()]
    q1 = ask(need, "Q1 same variable")
    res = {}
    for a, b in pairs:
        va, vb = parts[a]["variable"], parts[b]["variable"]
        res[(a, b)] = {"q1": va.lower() == vb.lower() or q1[key("q1", va, vb)]}
    alive = [p for p in pairs if res[p]["q1"]]

    # Q3: mutually exclusive? (negation in exactly one action -> drop negations, ask "similar?")
    def q3_item(p):
        xa, xb = parts[p[0]]["bare"], parts[p[1]]["bare"]
        if has_negation(xa) != has_negation(xb):
            return ("q3", drop_negations(xa), drop_negations(xb))
        return None
    q3 = ask([q3_item(p) for p in alive if q3_item(p)], "Q3 mutually exclusive")
    for p in alive:
        it = q3_item(p)
        res[p]["q3"] = bool(it) and q3[key(*it)]

    # Q4: mutually inconsistent? (only when Q3 is no)
    rest = [p for p in alive if not res[p]["q3"]]
    q4 = ask([("q4", parts[a]["bare"], parts[b]["bare"]) for a, b in rest], "Q4 inconsistent")
    for a, b in rest:
        res[(a, b)]["q4"] = q4[key("q4", parts[a]["bare"], parts[b]["bare"])]
    clash = [p for p in alive if res[p]["q3"] or res[p].get("q4")]

    # Q5-Q7: conditions
    q7_items = []
    for a, b in clash:
        ca, cb = parts[a]["condition"], parts[b]["condition"]
        r = res[(a, b)]
        r["q5"] = bool(ca or cb)
        if r["q5"]:
            r["q6"] = not (ca and cb) or similar(ca, cb) >= SIM_CONDITION     # only one conditional: Idem
            if not r["q6"]:
                q7_items.append(("q7", ca, cb))
    q7 = ask(q7_items, "Q7 conditions co-occur")
    found = []
    for a, b in clash:
        r = res[(a, b)]
        kind = "contradictory" if r["q3"] else "contrary"
        if not r["q5"]:
            situation = "simplex"
        elif r["q6"]:
            situation = "idem"
        else:
            r["q7"] = q7[key("q7", parts[a]["condition"], parts[b]["condition"])]
            situation = "alius" if r["q7"] else None
        if situation:
            r["type"] = f"{situation} {kind}"
            found.append({"a": a, "b": b, "type": r["type"]})
    secs = round(time.time() - t0, 1)
    save(cache_file, cache)
    save(out_file, {"method": "ALICE (Gärtner 2024), re-implemented", "model": "Qwen3.5-9B",
                    "pairs_checked": len(pairs), "seconds": secs, "new_questions": asked[0],
                    "constituents": parts, "found": found,
                    "answers": [{"a": a, "b": b, **res[(a, b)]} for a, b in pairs if res[(a, b)]["q1"]]})
    print(f"ALICE tree (Qwen): {len(pairs)} pairs, {len(alive)} same variable, {len(clash)} clashing actions, "
          f"{len(found)} contradictions; {asked[0]} new questions in {secs}s")


if __name__ == "__main__":
    main()
