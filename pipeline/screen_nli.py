"""Step 3a: DeBERTa-v3-large (an NLI cross-encoder) screens every candidate pair.

NLI models answer contradiction / entailment / neutral; we map them to contradicts / compatible / unrelated,
ask in both orders and average. p_contra is the averaged probability of "contradiction".
Output: runs/<dataset>/screen_nli.json
Usage:  python pipeline/screen_nli.py small
"""
import os
import time

# cap PyTorch's GPU memory pool on a Mac: on a large document it grew to 4 GB
os.environ.setdefault("PYTORCH_MPS_HIGH_WATERMARK_RATIO", "0.4")
os.environ.setdefault("PYTORCH_MPS_LOW_WATERMARK_RATIO", "0.25")
import torch  # noqa: E402
from transformers import AutoModelForSequenceClassification, AutoTokenizer  # noqa: E402

from common import DEBERTA, dataset_arg, load, out_dir, save, texts  # noqa: E402

MAP = {"contradiction": "contradicts", "entailment": "compatible", "neutral": "unrelated"}
BATCH = 8           # long pairs at 16 needed more than 3.5 GB of GPU memory


def main():
    ds = dataset_arg()
    run = out_dir(ds)
    text = texts(run)
    cands = load(run / "candidates.json")
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    tok = AutoTokenizer.from_pretrained(DEBERTA)
    model = AutoModelForSequenceClassification.from_pretrained(DEBERTA).to(device).eval()
    labels = [MAP[model.config.id2label[i].lower()] for i in range(model.config.num_labels)]

    def probs(firsts, seconds):
        out = []
        for i in range(0, len(firsts), BATCH):
            enc = tok(firsts[i:i + BATCH], seconds[i:i + BATCH], padding=True, truncation=True, max_length=256,
                      return_tensors="pt").to(device)
            with torch.no_grad():
                p = torch.softmax(model(**enc).logits.float(), dim=-1).cpu().tolist()
            out += [dict(zip(labels, row)) for row in p]
            if device == "mps" and (i // BATCH) % 10 == 0:
                torch.mps.empty_cache()
        return out

    t0 = time.time()
    A = [text[c["a"]] for c in cands]
    B = [text[c["b"]] for c in cands]
    results = []
    for c, pab, pba in zip(cands, probs(A, B), probs(B, A)):
        avg = {k: round((pab[k] + pba[k]) / 2, 4) for k in labels}
        results.append({"a": c["a"], "b": c["b"], "probs": avg, "p_contra": avg["contradicts"],
                        "label": max(avg, key=avg.get)})
    secs = round(time.time() - t0, 1)
    save(run / "screen_nli.json", {"model": "DeBERTa-v3-large NLI", "seconds": secs, "results": results})
    print(f"NLI: {len(cands)} pairs, {2 * len(cands)} calls in {secs}s on {device}")


if __name__ == "__main__":
    main()
