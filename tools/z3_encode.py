"""Experiment: Qwen writes small logic encodings, Z3 decides (tools/z3_check.py). No gpt-oss.
Two variants, both from ONE Qwen load:
  group  one encoding per topic group (the groups of runs/<ds>/pv_qwen.json), then Z3 checks every pair in it
  pair   one encoding per PV candidate pair
Each encoding is written twice (greedy + one sample at temperature 0.7); a pair counts as a conflict only
when both encodings say so ("conflict" or "dead").
Output: runs/<ds>/z3.json (raw encodings + verdicts). Score with tools/score_z3.py.
  python tools/z3_encode.py promise-p2
"""
import json
import re
import sys
import time
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "tools"))
from common import QWEN, limit_mlx_memory, load, save  # noqa: E402
from propose_verify import BATCH  # noqa: E402
from z3_check import judge  # noqa: E402

PROMPT = """Context: {brief}

Translate these requirements into a tiny logic model so a solver can check them. Output ONE JSON object:
{{"sit": {{...}}, "dec": {{...}}, "req": {{"R1": "...", ...}}}}
- sit: things the system does NOT control (who acts, user choices, states, inputs). Each is "bool", a list of
  names like ["a", "b"], or an int range like [0, 5].
- dec: what the system does or allows, chosen separately in every situation. Each is "bool", "int" or a list of names.
- req: one constraint per requirement, using only those variables, numbers, names from the lists and
  == != <= >= < > ! & | -> ( ). "C -> X" means "whenever C holds, X holds".
How to read the text, literally:
- "shall allow / shall do X" -> X is true (in the situations the sentence names).
- "only ...", "never", "prevent", "shall not" -> the opposite is false.
- Use ONE shared variable only when two requirements talk about exactly the same thing; otherwise use
  separate variables. Do not add exceptions or assumptions the text does not state.
- Every requirement gets a constraint, even one that shares nothing with the others.
Example (another system):
1: Only managers may approve refunds.
2: Support agents shall approve refunds under 20 EUR.
3: The app shall send a receipt by e-mail after every purchase.
4: Receipts shall never be sent by e-mail.
{{"sit": {{"actor": ["manager", "agent"], "small": "bool", "purchase": "bool"}}, "dec": {{"may_approve": "bool", "email_receipt": "bool"}}, "req": {{"R1": "may_approve -> actor == manager", "R2": "actor == agent & small -> may_approve", "R3": "purchase -> email_receipt", "R4": "!email_receipt"}}}}
Requirements:
{listing}
JSON:"""


def parse(out):
    out = out.split("</think>")[-1]
    m = re.search(r"\{.*\}", out, re.S)
    if not m:
        return None
    try:
        enc = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    return enc if isinstance(enc, dict) and isinstance(enc.get("req"), dict) else None


def verdicts(enc, idmap, pairs):
    """idmap: requirement id -> "R<n>" used in this encoding"""
    out = {}
    for a, b in pairs:
        ra, rb = idmap[a], idmap[b]
        if enc is None or ra not in enc["req"] or rb not in enc["req"]:
            out[(a, b)] = "error"
        else:
            out[(a, b)] = judge(enc, ra, rb)
    return out


def main():
    ds = sys.argv[1]
    run = ROOT / "runs" / ds
    pv = load(run / "pv_qwen.json")
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    cands = [(r["a"], r["b"]) for r in pv["results"]]

    import mlx.core as mx
    from mlx_lm import batch_generate, load as load_model
    from mlx_lm.sample_utils import make_sampler
    limit_mlx_memory(8.0)
    mx.random.seed(0)
    t0 = time.time()
    model, tok = load_model(QWEN)
    load_s = round(time.time() - t0, 1)

    def gen(prompts, max_tokens, temp):
        outs, ntok = [], 0
        for i in range(0, len(prompts), BATCH):
            ids = [tok.apply_chat_template([{"role": "user", "content": p}], add_generation_prompt=True,
                                           tokenize=True, enable_thinking=False) for p in prompts[i:i + BATCH]]
            texts = batch_generate(model, tok, ids, max_tokens=max_tokens, sampler=make_sampler(temp=temp)).texts
            outs += texts
            ntok += sum(len(tok.encode(t)) for t in texts)
        return outs, ntok

    def prompt(ids):
        listing = "\n".join(f"{n}: {text[i]}" for n, i in enumerate(ids, start=1))
        return PROMPT.format(brief=pv["brief"], listing=listing), {i: f"R{n}" for n, i in enumerate(ids, start=1)}

    result = {"load_s": load_s}
    for variant, units, max_tokens in (("group", pv["groups"], 1400), ("pair", [list(p) for p in cands], 300)):
        made = [prompt(u) for u in units]
        t = time.time()
        greedy, n1 = gen([p for p, _ in made], max_tokens, 0.0)
        sampled, n2 = gen([p for p, _ in made], max_tokens, 0.7)
        gen_s = round(time.time() - t, 1)
        t = time.time()
        rows, encs = {}, []
        for u, (_, idmap), o1, o2 in zip(units, made, greedy, sampled):
            e1, e2 = parse(o1), parse(o2)
            encs.append({"ids": u, "enc": [e1, e2], "raw": [o1[-3000:], o2[-3000:]]})
            pairs = list(combinations(sorted(u), 2)) if variant == "group" else [tuple(u)]
            v1, v2 = verdicts(e1, idmap, pairs), verdicts(e2, idmap, pairs)
            for p in pairs:
                rows[p] = [v1[p], v2[p]]
        z3_s = round(time.time() - t, 1)
        result[variant] = {"gen_s": gen_s, "z3_s": z3_s, "out_tokens": n1 + n2,
                           "parse_fail": sum(e is None for x in encs for e in x["enc"]), "encodings": encs,
                           "verdicts": [{"a": a, "b": b, "v": v} for (a, b), v in rows.items()]}
        print(f"z3 {variant}: {len(units)} encodings x2 in {gen_s}s ({n1 + n2} tokens), "
              f"{result[variant]['parse_fail']} unreadable, Z3 on {len(rows)} pairs in {z3_s}s", flush=True)
    save(run / "z3.json", result)


if __name__ == "__main__":
    main()
