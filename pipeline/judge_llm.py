"""Optional step (Thorough mode): Qwen3.5-9B gives its own opinion on the pairs the router sent to it
(contradicts / compatible / unrelated, with the same definitions as Kev in common.py).

It answers fast first; only when that says "contradicts" does it check again with step-by-step thinking
(Qwen's typical mistake is a false alarm, and that is what the slow check catches).
The answer is saved after every pair, so a stopped run continues where it left off.
Output: runs/<dataset>/judge_llm.json
Usage:  python pipeline/judge_llm.py uav      (Kev must be stopped: Qwen needs the memory)
"""
import re
import time

from mlx_lm import generate, load as load_model
from mlx_lm.sample_utils import make_sampler

from common import CRITERIA, INSTRUCTIONS, LABELS, QWEN, dataset_arg, limit_mlx_memory, load, out_dir, save, texts

PROMPT_VERSION = 2
PROMPT = ("You check software requirements for contradictions.\n\nRequirement A: {a}\nRequirement B: {b}\n\n"
          + INSTRUCTIONS + "\n" + "\n".join(f"- {k}: {v}" for k, v in CRITERIA.items()) + "\n\n{ending}")
THINK_ENDING = 'Think it through briefly, then end with JSON only, like {"label": "<contradicts|compatible|unrelated>"}.'
FAST_ENDING = 'Answer with JSON only, like {"label": "<contradicts|compatible|unrelated>"}.'


def read_label(output):
    """The label after the reasoning ('<think> ... </think> {"label": "contradicts"}'), or None."""
    found = re.findall(r'\{\s*"label"\s*:\s*"(\w+)"\s*\}', output.split("</think>")[-1])
    return found[-1] if found and found[-1] in LABELS else None


def ask(model, tokenizer, a, b, thinking):
    message = PROMPT.format(a=a, b=b, ending=THINK_ENDING if thinking else FAST_ENDING)
    prompt = tokenizer.apply_chat_template([{"role": "user", "content": message}], add_generation_prompt=True,
                                           tokenize=False, enable_thinking=thinking)
    out = generate(model, tokenizer, prompt=prompt, max_tokens=1500 if thinking else 60,
                   sampler=make_sampler(temp=0.0), verbose=False)     # temp 0: same pair -> same answer
    return read_label(out)


def judge(model, tokenizer, a, b):
    """-> (label or None, how it was decided)"""
    fast = ask(model, tokenizer, a, b, False)
    if fast != "contradicts":
        return fast, "fast"
    label = ask(model, tokenizer, a, b, True)
    return (label, "fast, then confirmed by thinking") if label else (fast, "fast (thinking ran out of room)")


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    out_file = run / "judge_llm.json"
    text = texts(run)
    pairs = [(d["a"], d["b"]) for d in load(run / "route.json")["decisions"] if d["decision"] == "llm"]
    print(f"Qwen judges {len(pairs)} pairs", flush=True)
    earlier = {}
    if out_file.exists() and load(out_file).get("prompt_version") == PROMPT_VERSION:
        earlier = {(r["a"], r["b"]): r for r in load(out_file)["results"] if r["parsed"]}

    results = []
    model = tokenizer = None
    for n, (a, b) in enumerate(pairs, start=1):
        if (a, b) in earlier:
            results.append(earlier.pop((a, b)))
        else:
            if model is None:
                limit_mlx_memory(8.0)
                model, tokenizer = load_model(QWEN)
            start = time.time()
            label, how = judge(model, tokenizer, text[a], text[b])
            results.append({"a": a, "b": b, "label": label or "compatible", "parsed": label is not None,
                            "how": how, "seconds": round(time.time() - start, 2)})
            save(out_file, {"model": "Qwen3.5-9B", "prompt_version": PROMPT_VERSION,
                            "results": results + list(earlier.values())})
        print(f"Qwen: {n}/{len(pairs)}", flush=True)

    results += list(earlier.values())        # keep old answers for pairs not asked this time
    total = sum(r["seconds"] for r in results)
    save(out_file, {"model": "Qwen3.5-9B", "prompt_version": PROMPT_VERSION, "seconds": round(total, 1),
                    "results": results})
    print(f"Qwen: {len(results)} pairs in {total:.0f}s, {sum(not r['parsed'] for r in results)} unparsed")


if __name__ == "__main__":
    main()
