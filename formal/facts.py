"""Formal pipeline, step 2: Qwen3.5-9B turns every requirement into ONE structured "fact card" for the Prolog
rules (prolog_check.py).

Fields: subject, modality (must / must_not / may), action, object, qualifiers, quantity, manner, target,
condition, only, limit. 8 sentences are generated at once. Every card is cached by sentence text in
formal/facts_cache.json, so a sentence is never extracted twice, even across uploads.
Output: runs/<dataset>/facts.json  {requirement id: fact or null}
Usage:  python formal/facts.py uav   (or formal/run_formal.sh uav)
"""
import json
import re
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))   # shared helpers of the main pipeline

from common import QWEN, dataset_arg, limit_mlx_memory, load, out_dir, save  # noqa: E402

FACTS_CACHE = Path(__file__).resolve().parent / "facts_cache.json"   # every card, by sentence text

PROMPT_VERSION = "p1"
BATCH = 8                    # 16 at once grew too large on a 16 GB Mac

PROMPT = """You turn one software requirement into a structured fact. Reply with JSON only, with exactly these keys:
- "subject": the component or actor that must do the action, as written (drop underscores). If the sentence is passive and names no actor, use "system".
- "modality": "must", "must_not" or "may".
- "action": the main verb in base form, lowercase (e.g. "transmit", "display", "assign"). Keep "accept and activate" style pairs together.
- "object": the core thing acted on, singular, lowercase, WITHOUT numbers, quantifiers, adjectives or negation (e.g. "location", "notification", "id", "flight plan").
- "qualifiers": list of lowercase words/short phrases that describe or restrict the object or result (adjectives like "unique", "current", "exact", "editable", "not editable", "pre-defined"); [] if none.
- "quantity": how many, as written ("one", "up to three", "all", "multiple", "each") or null.
- "manner": how or in what way the action is done ("automatically", "upon request", "concurrently", "vertically") or null.
- "target": the receiver or destination of the action (e.g. "gcs middleware", "uav") or null.
- "condition": the when/if trigger, short and lowercase, or null.
- "only": true if the sentence says ONLY this subject may do the action, else false.
- "limit": a numeric limit as {"kind": "max"|"min"|"exact", "value": number, "unit": "..."} or null.

Example: "When a payment fails, the BillingService shall retry the charge at most 3 times automatically."
{"subject": "billingservice", "modality": "must", "action": "retry", "object": "charge", "qualifiers": [], "quantity": null, "manner": "automatically", "target": null, "condition": "payment fails", "only": false, "limit": {"kind": "max", "value": 3, "unit": "times"}}

Example: "Only the AdminPanel may delete archived user accounts."
{"subject": "adminpanel", "modality": "may", "action": "delete", "object": "user account", "qualifiers": ["archived"], "quantity": null, "manner": null, "target": null, "condition": null, "only": true, "limit": null}

Requirement: "{text}"
"""


def key(text):
    return PROMPT_VERSION + "|" + text.strip()


def parse(out):
    m = re.search(r"\{.*\}", out.split("</think>")[-1], flags=re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError:
        return None


def main():
    ds = dataset_arg()
    reqs = load(out_dir(ds) / "requirements.json")
    cache = load(FACTS_CACHE) if FACTS_CACHE.exists() else {}
    todo = list(dict.fromkeys(r["text"] for r in reqs if key(r["text"]) not in cache))
    print(f"facts: {len(reqs)} requirements, {len(todo)} new to extract", flush=True)
    if todo:
        from mlx_lm import batch_generate, generate, load as load_model
        from mlx_lm.sample_utils import make_sampler
        limit_mlx_memory(8.0)
        model, tok = load_model(QWEN)

        def encode(text, tokenize=True):
            return tok.apply_chat_template([{"role": "user", "content": PROMPT.replace("{text}", text)}],
                                           add_generation_prompt=True, tokenize=tokenize, enable_thinking=False)
        t0 = time.time()
        for i in range(0, len(todo), BATCH):
            chunk = todo[i:i + BATCH]
            outs = batch_generate(model, tok, [encode(t) for t in chunk], max_tokens=260).texts
            for text, out in zip(chunk, outs):
                fact = parse(out)
                if fact is None:     # rare: try once more on its own
                    out = generate(model, tok, prompt=encode(text, False), max_tokens=260,
                                   sampler=make_sampler(temp=0.0), verbose=False)
                    fact = parse(out)
                cache[key(text)] = {"fact": fact, "raw": None if fact else out}
            save(FACTS_CACHE, cache)
            print(f"facts: {min(i + BATCH, len(todo))}/{len(todo)} ({time.time() - t0:.0f}s)", flush=True)
    facts = {r["id"]: (cache.get(key(r["text"])) or {}).get("fact") for r in reqs}
    save(out_dir(ds) / "facts.json", facts)
    print(f"facts: {sum(f is not None for f in facts.values())}/{len(facts)} extracted")


if __name__ == "__main__":
    main()
