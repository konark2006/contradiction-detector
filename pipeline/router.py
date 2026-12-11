"""Step 5: the router. For every candidate pair it decides who has the final say, using two screeners
that fail in different ways: DeBERTa (catches one-word changes, but falls for look-alike traps) and
Kev (handles traps, but on one document called near-identical requirements "compatible").

  DeBERTa clearly says no (p < 0.2, Kev did not check it)  -> fine
  Kev unsure (between 1 - tau and tau)                      -> Qwen
  Kev's two orders gave different answers                   -> Qwen
  Kev says contradiction (>= tau) and DeBERTa agrees (>= 0.5)  -> contradiction
  Kev says contradiction, DeBERTa disagrees                    -> Qwen
  Kev says fine (<= 1 - tau) but DeBERTa is very sure (>= 0.95)
    and the two sentences are nearly identical (similarity >= 0.7) -> Qwen
  Kev says fine, DeBERTa does not object                         -> fine

It also checks whether Kev looked reliable on this document (health), and the report shows a warning if not.
Output: runs/<dataset>/route.json
Usage:  python pipeline/router.py small [tau]
"""
import sys

from common import dataset_arg, load, out_dir, save

TAU = 0.8
NLI_AGREE = 0.5          # DeBERTa backs Kev's "contradiction" from here
NLI_OBJECT = 0.95        # DeBERTa objects to Kev's "fine" only when it is this sure (it is often over-confident)
NEAR_DUPLICATE = 0.7     # ... and only on near-identical sentences: Kev's known blind spot (one changed word).
                         # Elsewhere DeBERTa's objections were mostly wrong: on one real document it was >= 0.95
                         # sure about 479 pairs, 10 of them real conflicts; with this condition 32 pairs, the same 10.


def decide(kev, p_nli, similarity, tau):
    """-> (decision, reason). decision: "contradiction", "fine" or "llm"."""
    if kev is None:
        if p_nli >= 0.2:
            return "fine", f"facts: the two requirements are about different things (DeBERTa {p_nli:.2f})"
        return "fine", f"DeBERTa: clearly no contradiction ({p_nli:.2f})"
    p = kev["p_contra"]
    if 1 - tau < p < tau:
        return "llm", f"Kev unsure ({p:.2f})"
    if kev.get("orders_agree") is False:
        return "llm", f"Kev's two orders disagreed ({p:.2f})"
    if p >= tau:
        if p_nli >= NLI_AGREE:
            return "contradiction", f"Kev ({p:.2f}) and DeBERTa ({p_nli:.2f}) agree"
        return "llm", f"Kev says contradiction ({p:.2f}), DeBERTa disagrees ({p_nli:.2f})"
    if p_nli >= NLI_OBJECT and similarity >= NEAR_DUPLICATE:
        return "llm", f"DeBERTa says contradiction ({p_nli:.2f}), Kev disagrees ({p:.2f})"
    return "fine", f"Kev: no contradiction ({p:.2f})"


def health(kev_results, decisions, tau):
    """Signs that Kev was unreliable on this document. Returns (stats, warnings)."""
    if not kev_results:
        return {"kev_checked": 0}, []
    ps = [r["p_contra"] for r in kev_results]
    both = [r for r in kev_results if r["both_orders"]]
    agree = sum(r["orders_agree"] for r in both) / len(both) if both else 1.0
    objections = sum(d["reason"].startswith("DeBERTa says contradiction") for d in decisions)
    stats = {"kev_checked": len(kev_results), "kev_max": round(max(ps), 3), "order_agreement": round(agree, 3),
             "deberta_objections": objections, "objection_rate": round(objections / len(kev_results), 3)}
    warnings = []
    if max(ps) < tau:
        warnings.append(f"Kev was never sure about any contradiction (its highest score was {max(ps):.2f}); on "
                        "unfamiliar documents it can be confidently wrong, so every finding here was checked by Qwen.")
    if len(both) >= 5 and agree < 0.7:        # fewer pairs say too little
        warnings.append(f"Kev gave different answers for the two orders of a pair in {1 - agree:.0%} of unclear "
                        "pairs; its scores on this document are less reliable.")
    if stats["objection_rate"] > 0.1:
        warnings.append(f"DeBERTa strongly disagreed with Kev on {objections} pairs "
                        f"({stats['objection_rate']:.0%} of the pairs Kev checked); all of them were sent to Qwen.")
    return stats, warnings


def main():
    ds = dataset_arg()
    tau = float(sys.argv[2]) if len(sys.argv) > 2 else TAU
    run = out_dir(ds)
    pairs = load(run / "candidates.json")
    nli = {(r["a"], r["b"]): r["p_contra"] for r in load(run / "screen_nli.json")["results"]}
    kev_file = run / "screen_kev.json"
    kev_results = load(kev_file)["results"] if kev_file.exists() else []
    kev = {(r["a"], r["b"]): r for r in kev_results}

    decisions = []
    for p in pairs:
        k = (p["a"], p["b"])
        decision, reason = decide(kev.get(k), nli[k], p["similarity"], tau)
        decisions.append({"a": p["a"], "b": p["b"], "decision": decision, "reason": reason, "p_nli": nli[k],
                          "p_kev": kev[k]["p_contra"] if k in kev else None})
    stats, warnings = health(kev_results, decisions, tau)
    count = {d: sum(x["decision"] == d for x in decisions) for d in ("contradiction", "llm", "fine")}
    save(run / "route.json", {"tau": tau, "counts": count, "health": stats, "warnings": warnings,
                              "decisions": decisions})
    print(f"router: {count['contradiction']} contradictions, {count['llm']} pairs for Qwen, {count['fine']} fine")
    for w in warnings:
        print("warning:", w)


if __name__ == "__main__":
    main()
