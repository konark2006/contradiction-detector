"""Topic groups: Qwen reads whole groups of related requirements at once, the way an LLM reads a document.

The pair-by-pair screens (DeBERTa, Kev) only see two sentences at a time, so they miss conflicts that need
context or are worded very differently ("each player may take only one shot per turn" vs "after a hit the player
may define another shot"). Here:
  1. MiniLM vectors group the requirements by topic: the list is split in two by meaning (2-means) again and again
     until every group has at most GROUP requirements. A requirement that is almost as close to a second group is
     also put in that group, so conflicts on a group border are not lost.
  2. Each group goes to Qwen in ONE prompt: "list every pair in this list that cannot both be satisfied".
     The groups are asked in batches (no step-by-step thinking, to stay fast).
The pairs it finds are a new candidate source: alice.py sends them to Judge 1 and Judge 2 like every other
candidate, and report.py names the branch ("topic group") in the explanation.
Output: runs/<dataset>/doc_llm.json
Usage:  python pipeline/doc_llm.py promise-p10      (Kev must be stopped: Qwen needs the memory)
"""
import json
import re
import time

import torch

from candidates import sentence_vectors
from common import CRITERIA, QWEN, dataset_arg, limit_mlx_memory, load, out_dir, pair_key, save

GROUP = 16          # at most this many requirements per group (small enough for a 9B model to compare all pairs)
BORDER = 0.03       # also add a requirement to its second-closest group if it is within this similarity
EXTRA = 6           # ... but a group grows by at most this many border requirements
BATCH = 4
PROMPT = """Below is a numbered list of related software requirements.
List every pair of requirements in this list that contradict each other.
A contradiction means: {contradicts}.
Not a contradiction: {compatible}; or the two are about different things.
Think about what each requirement allows, forbids or requires, including conflicts that are worded differently
(for example "only one X" vs "allow another X", "at any time" vs "not while Y").
Reply with JSON only, like [{{"a": 1, "b": 4, "reason": "..."}}], or [] if there are none.

{listing}"""


def split_by_meaning(idx, vectors, size=GROUP):
    """Split a list of sentence indices into groups of at most GROUP, by repeated 2-means on the vectors."""
    if len(idx) <= size:
        return [idx]
    x = vectors[idx]
    far = int(torch.argmin(x @ x[0]))                        # two seeds far apart
    centres = torch.stack([x[0], x[far]])
    for _ in range(20):
        side = (x @ centres.T).argmax(1)
        if side.min() == side.max():
            break
        centres = torch.nn.functional.normalize(torch.stack([x[side == k].mean(0) for k in (0, 1)]), dim=1)
    side = (x @ centres.T).argmax(1).tolist()
    left = [i for i, s in zip(idx, side) if s == 0]
    right = [i for i, s in zip(idx, side) if s == 1]
    if not left or not right:                                # all on one side: split in the middle
        left, right = idx[: len(idx) // 2], idx[len(idx) // 2:]
    return split_by_meaning(left, vectors, size) + split_by_meaning(right, vectors, size)


def topic_groups(vectors, size=GROUP):
    groups = split_by_meaning(list(range(len(vectors))), vectors, size)
    centres = torch.nn.functional.normalize(torch.stack([vectors[g].mean(0) for g in groups]), dim=1)
    sims = vectors @ centres.T
    extra = [[] for _ in groups]
    for i in range(len(vectors)):
        own = next(k for k, g in enumerate(groups) if i in g)
        order = sims[i].argsort(descending=True).tolist()
        second = next(k for k in order if k != own) if len(groups) > 1 else None
        if second is not None and sims[i][second] >= sims[i][own] - BORDER and len(extra[second]) < EXTRA:
            extra[second].append(i)
    return [sorted(g + e) for g, e in zip(groups, extra)]


def parse(out, size):
    """Read every {"a": .., "b": .., "reason": ..} entry on its own: Qwen sometimes breaks the list around them."""
    text = out.split("</think>")[-1]
    pairs = []
    for m in re.finditer(r"\{[^{}]*\}", text):
        try:
            f = json.loads(m.group(0))
            a, b = int(f["a"]), int(f["b"])
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            continue
        if 1 <= a <= size and 1 <= b <= size and a != b:
            pairs.append((a, b, str(f.get("reason", ""))[:200]))
    return pairs if pairs or re.search(r"\[\s*\]", text) else None


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    reqs = load(run / "requirements.json")
    t0 = time.time()
    vectors = sentence_vectors([r["text"] for r in reqs])
    groups = topic_groups(vectors)
    print(f"topic groups: {len(reqs)} requirements in {len(groups)} groups "
          f"(sizes {sorted(len(g) for g in groups)})", flush=True)

    from mlx_lm import batch_generate, load as load_model
    limit_mlx_memory(8.0)
    model, tok = load_model(QWEN)

    def prompt(group):
        listing = "\n".join(f"{n}: {reqs[i]['text']}" for n, i in enumerate(group, start=1))
        text = PROMPT.format(contradicts=CRITERIA["contradicts"], compatible=CRITERIA["compatible"],
                             listing=listing)
        return tok.apply_chat_template([{"role": "user", "content": text}], add_generation_prompt=True,
                                       tokenize=True, enable_thinking=False)

    found, unparsed = {}, 0
    for start in range(0, len(groups), BATCH):
        chunk = groups[start:start + BATCH]
        outs = batch_generate(model, tok, [prompt(g) for g in chunk], max_tokens=700).texts
        for group, out in zip(chunk, outs):
            pairs = parse(out, len(group))
            if pairs is None:
                unparsed += 1
                continue
            for a, b, reason in pairs:
                key = pair_key(reqs[group[a - 1]]["id"], reqs[group[b - 1]]["id"])
                found.setdefault(key, reason)
        print(f"topic groups: {min(start + BATCH, len(groups))}/{len(groups)} groups asked "
              f"({time.time() - t0:.0f}s)", flush=True)

    secs = round(time.time() - t0, 1)
    save(run / "doc_llm.json", {"model": "Qwen3.5-9B", "group_size": GROUP, "seconds": secs,
                                "groups": [[reqs[i]["id"] for i in g] for g in groups], "unparsed_groups": unparsed,
                                "pairs": [{"a": a, "b": b, "reason": r} for (a, b), r in sorted(found.items())]})
    print(f"topic groups: {len(found)} candidate pairs from {len(groups)} groups in {secs}s"
          + (f" ({unparsed} unreadable answers)" if unparsed else ""))


if __name__ == "__main__":
    main()
