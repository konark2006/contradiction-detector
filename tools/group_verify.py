"""Step 1.2 of docs/speed_plan.md: group judging. Instead of one gpt-oss question per pair (and order), ONE question
per batch of up to PAIRS candidate pairs from the same topic group: the requirements are shown once, and the model
answers one line per pair. Literature: labelling each item in a group prompt loses ~3 points vs one prompt per item
(arXiv 2406.10786); asking to LIST conflicts loses much more (our whole-file test).
Same candidates (runs/<ds>/pv_qwen.json), same pairs skipped (tools/reverify.py settled()), same decide().
  python tools/group_verify.py broker [models/gpt-oss-20b-mxfp4-q4]     -> runs/<ds>/pv.json
"""
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from alice import word_similarity  # noqa: E402
from common import load, save  # noqa: E402
from propose_verify import FREQ, MARK  # noqa: E402
from report_pv import decide  # noqa: E402
from text_rules import pair_rules  # noqa: E402

PAIRS = int(os.environ.get("PAIRS", 6))
BATCH = 4
WEAK_VARIANT = 0.75

PROMPT = """Context: {brief}

Requirements:
{reqs}

For each numbered pair below, decide if the two requirements CONFLICT. Read them literally, the way a tester checks
them: is there ONE system behaviour that passes a literal test of both? Not allowed: inventing exceptions, user
groups, modes or copies the text does not mention, or obeying one only "in spirit". Allowed: offering both options
when neither says "only"; a stricter limit that also meets the other; situations the text keeps apart. If there is no
such behaviour, it is a conflict. If the two are about different subjects, it is never a conflict.
Check each pair in both directions. Examples (other systems): "at least 8 characters" / "at least 12 characters": no
conflict (one is stricter). "Only managers may approve refunds" / "Support agents approve refunds under 20 EUR":
conflict. "Uploaded files are stored unencrypted" / "All stored files must be encrypted": conflict.

Pairs:
{pairs}

Answer with exactly one line per pair, in this format and nothing else:
P1: conflict=yes|no; same_subject=yes|no; why=<at most 12 words>"""

LINE = re.compile(r"P(\d+)\s*:\s*conflict\s*=\s*(yes|no)\s*[;|,]\s*same_subject\s*=\s*(yes|no)\s*[;|,]?\s*(?:why\s*=\s*(.*))?",
                  re.I)


def final_text(out):
    for m in ("<|channel|>final<|message|>", "final<|message|>"):
        if m in out:
            return out.split(m)[-1]
    return ""


def main():
    ds = sys.argv[1]
    model_dir = sys.argv[2] if len(sys.argv) > 2 else "models/gpt-oss-20b-mxfp4-q4"
    run = ROOT / "runs" / ds
    pv = load(run / "pv_qwen.json")
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    for r in pv["results"]:
        r["rules"] = pair_rules(text[r["a"]], text[r["b"]])
        r.update({"verify_ab": None, "verify_ba": None, "raw_ab": None, "raw_ba": None})

    def settled(r):          # identical to tools/reverify.py
        ta, tb = text[r["a"]], text[r["b"]]
        marked = bool(MARK.search(ta)) != bool(MARK.search(tb))
        fa, fb = ({m.group(0).lower() for m in FREQ.finditer(t)} for t in (ta, tb))
        if r["variant"] and not r["proposed_in"] and not r.get("neighbour") and not marked and \
                not (fa and fb and fa != fb) and word_similarity(ta, tb) < WEAK_VARIANT:
            return True
        yes = {"conflict": True, "witness": None, "same_subject": True, "why": ""}
        rep = lambda x: decide(x) in ("confirmed", "likely")
        return rep(dict(r, verify_ab=yes, verify_ba=yes)) == rep(dict(r, verify_ab=None, verify_ba=None))

    need = [r for r in pv["results"] if not settled(r)]
    gid = {i: g for g, ids in enumerate(pv["groups"]) for i in ids}
    need.sort(key=lambda r: (gid.get(r["a"], 99) if gid.get(r["a"]) == gid.get(r["b"]) else 99, r["a"], r["b"]))
    chunks, cur = [], []
    for r in need:                                   # pairs of the same topic group go together
        same = gid.get(r["a"]) == gid.get(r["b"])
        key = gid.get(r["a"]) if same else 99
        if cur and (len(cur) == PAIRS or key != cur[0][0]):
            chunks.append([x for _, x in cur])
            cur = []
        cur.append((key, r))
    if cur:
        chunks.append([x for _, x in cur])

    prompts = []
    for ch in chunks:
        ids = list(dict.fromkeys(i for r in ch for i in (r["a"], r["b"])))
        num = {i: n for n, i in enumerate(ids, start=1)}
        reqs = "\n".join(f"R{num[i]}: {text[i]}" for i in ids)
        pairs = "\n".join(f"P{k}: R{num[r['a']]} and R{num[r['b']]}" for k, r in enumerate(ch, start=1))
        prompts.append(PROMPT.format(brief=pv["brief"], reqs=reqs, pairs=pairs))

    import mlx.core as mx
    from mlx_lm import batch_generate, load as load_model
    mx.set_memory_limit(int(13e9))
    mx.set_cache_limit(int(0.5e9))
    model, tok = load_model(str(ROOT / model_dir))
    enc = lambda p: tok.apply_chat_template([{"role": "user", "content": p}], add_generation_prompt=True,
                                            tokenize=True, reasoning_effort="low")
    t0 = time.time()
    outs = []
    for i in range(0, len(prompts), BATCH):
        part = prompts[i:i + BATCH]
        mt = [400 + 120 * len(chunks[i + j]) for j in range(len(part))]
        outs += batch_generate(model, tok, [enc(p) for p in part], max_tokens=mt).texts
        print(f"group_verify: {len(outs)}/{len(prompts)} prompts ({time.time() - t0:.0f}s)", flush=True)
    secs = round(time.time() - t0, 1)

    unread = 0
    for ch, out in zip(chunks, outs):
        got = {int(m.group(1)): m for m in LINE.finditer(final_text(out))}
        for k, r in enumerate(ch, start=1):
            m = got.get(k)
            r["raw_ab"] = out[-600:]
            if not m:
                unread += 1
                continue
            c, same = m.group(2).lower() == "yes", m.group(3).lower() == "yes"
            r["verify_ab"] = {"conflict": c, "same_subject": same, "witness": None if c else "model: compatible",
                              "why": (m.group(4) or "").strip()}
    pv["verifier"] = {"model": model_dir, "mode": "group", "pairs_per_prompt": PAIRS, "prompts": len(prompts),
                      "pairs_asked": len(need), "verify_s": secs, "unreadable": unread}
    pv["timing"]["verify"] = secs
    save(run / "pv.json", pv)
    print(f"group_verify: {len(pv['results'])} pairs, {len(need)} asked in {len(prompts)} prompts, {unread} "
          f"unreadable, {secs}s")


if __name__ == "__main__":
    main()
