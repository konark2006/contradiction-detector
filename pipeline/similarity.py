"""Similarity helpers used by the propose step (no large model).

  sentence_vectors(sentences)   one MiniLM vector per sentence (meaning)
  topic_groups(vectors, size)   requirements grouped by topic, at most `size` per group
  word_similarity(a, b)         how many words two sentences share in the same order (0..1)
"""
import difflib
import re

import torch
from transformers import AutoModel, AutoTokenizer

MINILM = "sentence-transformers/all-MiniLM-L6-v2"
VARIANT = 0.6       # word similarity from which two sentences count as versions of the same requirement
BORDER = 0.03       # also put a requirement into its second-closest group if it is almost as close
EXTRA = 6           # ... but a group grows by at most this many border requirements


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


def split_by_meaning(idx, vectors, size):
    """Split a list of sentence indices into groups of at most `size`, by repeated 2-means on the vectors."""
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


def topic_groups(vectors, size):
    """Groups of similar requirements. A requirement on the border of two groups goes into both."""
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


def word_similarity(a, b):
    words = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    return difflib.SequenceMatcher(None, words(a), words(b)).ratio()
