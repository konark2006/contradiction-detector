"""Step 2: keep only the pairs of requirements that COULD contradict (they must be about the same thing).

A pair is kept if
  (1) both sentences mention the same component or data item, or
  (2) the two sentences mean similar things (MiniLM cosine similarity >= threshold, default 0.3).
Component names come from data/<dataset>/names.json if it exists, otherwise they are found in the text.
Output: runs/<dataset>/candidates.json
Usage:  python pipeline/candidates.py small [threshold]
"""
import re
import sys
from collections import Counter
from itertools import combinations

import torch
from transformers import AutoModel, AutoTokenizer

from common import MINILM, data_dir, dataset_arg, load, out_dir, pair_key, save

STOP = {"The", "A", "An", "If", "When", "Each", "All", "Only", "No", "Every", "Any", "This", "That", "In", "On",
        "For", "After", "Before", "While", "Once", "Upon", "Whenever", "Unless", "Given", "Where"}


def find_names(sentence, names):
    """"The Payment Service must never store full card numbers." -> {"payment_service", "card_number"}"""
    text = sentence.lower()
    found = set()
    spellings = sorted(((w.lower(), name) for kind in ("services", "data")
                        for name, words in names.get(kind, {}).items() for w in words),
                       key=lambda s: len(s[0]), reverse=True)             # longest first ("card number" before "card")
    for word, name in spellings:
        pattern = r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])"   # whole words only
        if re.search(pattern, text):
            found.add(name)
            text = re.sub(pattern, " " * len(word), text)                 # so "card" is not found again inside it
    if re.search(r"\b(all|every|each) services?\b", text):                # "All services must ..."
        found |= set(names.get("services", {}))
    return found


def auto_names(sentences):
    """Component names found in the text: marked text (_Name_, *Name*, `Name`) or two or more capitalised words
    in a row ("Payment Service"). Names in only one sentence cannot link two sentences, and names in more than
    20% of the sentences (like "UAV" in a drone document) link everything, so both are dropped."""
    found_per_sentence = []
    for s in sentences:
        found = {m.strip() for m in re.findall(r"[_*`]{1,2}([A-Za-z][\w /-]*?)[_*`]{1,2}", s)}
        for m in re.findall(r"\b[A-Z][A-Za-z0-9]*(?:\s+[A-Z][A-Za-z0-9]*)+\b", s):
            words = m.split()
            while words and words[0] in STOP:
                words = words[1:]
            if len(words) >= 2:
                found.add(" ".join(words))
        found_per_sentence.append(found)
    counts = Counter(n for found in found_per_sentence for n in found)
    keep = {n for n, c in counts.items() if 2 <= c <= max(2, 0.2 * len(sentences))}
    return {"services": {n.lower().replace(" ", "_"): [n] for n in keep}, "data": {}}


def sentence_vectors(sentences):
    """One normalised MiniLM vector per sentence (mean of the word-piece vectors)."""
    tokenizer = AutoTokenizer.from_pretrained(MINILM)
    model = AutoModel.from_pretrained(MINILM).eval()
    with torch.no_grad():
        tokens = tokenizer(sentences, padding=True, truncation=True, return_tensors="pt")
        word_vectors = model(**tokens).last_hidden_state
        real = tokens["attention_mask"].unsqueeze(-1).float()
        vectors = (word_vectors * real).sum(1) / real.sum(1)
    return torch.nn.functional.normalize(vectors, dim=1)


def main():
    ds = dataset_arg()
    threshold = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
    reqs = load(out_dir(ds) / "requirements.json")
    sentences = [r["text"] for r in reqs]
    names_file = data_dir(ds) / "names.json"
    names = load(names_file) if names_file.exists() else auto_names(sentences)
    mentions = [find_names(s, names) for s in sentences]
    vectors = sentence_vectors(sentences)
    similarity = (vectors @ vectors.T).tolist()

    candidates, total = [], 0
    for i, j in combinations(range(len(reqs)), 2):
        total += 1
        shared = sorted(mentions[i] & mentions[j])
        if shared or similarity[i][j] >= threshold:
            candidates.append({"a": reqs[i]["id"], "b": reqs[j]["id"], "shared_names": shared,
                               "similarity": round(similarity[i][j], 3)})
    save(out_dir(ds) / "candidates.json", candidates)
    print(f"{total} possible pairs -> {len(candidates)} kept (similarity threshold {threshold})")

    gold_file = data_dir(ds) / "gold.json"            # self-check: did a real contradiction get thrown away?
    if gold_file.exists():
        real = {pair_key(g["a"], g["b"]) for g in load(gold_file)["contradictions"]}
        kept = {pair_key(c["a"], c["b"]) for c in candidates}
        print(f"real contradictions kept: {len(real & kept)}/{len(real)}")


if __name__ == "__main__":
    main()
