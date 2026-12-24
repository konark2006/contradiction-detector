"""Fast mode, step 5 (instead of Kev): choose the pairs the judges look at without any Kev call.

Kev took about 6 of the 10.6 minutes on PROMISE p10 (server start, the screen and Judge 1). Fast mode drops it and
uses only cheap or already-computed signals to pick pairs:
  topic group   Qwen found the pair when reading a whole topic group (doc_llm.py)
  prolog        a Prolog rule over the fact cards fired (prolog_check.py, well under a second)
  deberta       DeBERTa is almost sure the two contradict (>= 0.95) and the two are near-duplicates (MiniLM >= 0.7):
                the router's own rule (NLI_OBJECT, NEAR_DUPLICATE), chosen on the dev files. DeBERTa alone is
                over-confident (>= 0.95 on 261 of 1413 pairs of PROMISE p10).
  variant       the two sentences are mostly the same words (>= 0.6), where the text rules can fire
Output: runs/<dataset>/checked.json (for text_rules.py and alice_faithful.py) and route.json (why each candidate
pair was or was not checked, for score_report.py)
Usage:  python pipeline/select_fast.py promise-p10
"""
import time

from alice import VARIANT, word_similarity
from router import NEAR_DUPLICATE, NLI_OBJECT
from common import dataset_arg, load, out_dir, pair_key, save, texts



def main():
    ds = dataset_arg()
    run = out_dir(ds)
    t0 = time.time()
    text = texts(run)
    nli = {(r["a"], r["b"]): r["p_contra"] for r in load(run / "screen_nli.json")["results"]}
    groups = {pair_key(p["a"], p["b"]) for p in load(run / "doc_llm.json")["pairs"]}
    prolog = {pair_key(c["a"], c["b"]) for c in load(run / "prolog.json")["conflicts"]}
    cands = load(run / "candidates.json")
    pairs = [pair_key(p["a"], p["b"]) for p in cands]
    sim = {pair_key(p["a"], p["b"]): p["similarity"] for p in cands}
    sure = {k for k in pairs if nli.get(k, 0) >= NLI_OBJECT and sim[k] >= NEAR_DUPLICATE}
    pairs += sorted(groups - set(pairs))           # topic-group pairs that were not candidates (the point of it)

    decisions, checked = [], []
    for k in pairs:
        why = (["topic group"] if k in groups else []) + (["prolog"] if k in prolog else []) + \
              ([f"deberta {nli[k]:.2f}"] if k in sure else []) + \
              (["variant"] if word_similarity(text[k[0]], text[k[1]]) >= VARIANT else [])
        if why:
            checked.append(k)
        decisions.append({"a": k[0], "b": k[1], "decision": "check" if why else "fine",
                          "reason": ", ".join(why) if why else f"no signal (DeBERTa {nli.get(k, 0):.2f})",
                          "p_nli": nli.get(k, 0.0), "p_kev": None})
    save(run / "checked.json", checked)
    save(run / "route.json", {"tau": None, "counts": {"contradiction": 0, "llm": 0, "fine": len(pairs) - len(checked),
                                                      "check": len(checked)},
                              "health": {"kev_checked": 0}, "warnings": [], "decisions": decisions,
                              "seconds": round(time.time() - t0, 2)})
    print(f"fast select: {len(checked)} of {len(pairs)} pairs go to the judges "
          f"({len(groups)} from topic groups, {len(prolog)} Prolog, "
          f"{len(sure)} DeBERTa sure on near-duplicates)")


if __name__ == "__main__":
    main()
