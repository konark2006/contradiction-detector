"""Knowledge-graph candidate source for propose-verify mode. TESTED, NOT USED: on the dev files (promise-p2, broker)
it added 63 pairs and 0 new real conflicts (test files: 130 pairs, 2 real conflicts; no multi-hop chains anywhere).
 (no LLM here; the fact cards come from
pipeline/facts.py, which runs Qwen once per new sentence and caches the cards).

Graph: the things requirements talk about become nodes: each card's object and target, plus its subject when
it is not a broad word like "system". Names that mean the same thing are merged (word normalisation, then
MiniLM cosine >= MERGE: "room equipment" / "equipment"). Each requirement is an edge subject -> object,
carrying its modality, "only", limit, quantity and manner.
Pairs: two requirements that touch the same thing AND differ in a way that can clash:
  - one says only / must not / a restriction word, the other does not
  - their modalities differ (must vs must_not / may)
  - both give a limit or quantity, and they differ
Things touched by more than MAX_SLOT requirements are too general and are skipped. Unlike the old graph
(contradiction_proto/kg.py, every pair on the same slot: UAV 126 extra pairs, no new real conflict), only
pairs with such a difference are added. This catches pairs far apart in the document
("display room equipment to employees" vs "room equipment may only be shown to managers").
It also lists multi-hop chains (S must not reach T, but S -> A -> T over other requirements), for the report.

Adds the new pairs to runs/<ds>/pv_qwen.json and pv.json (flag "kg"), so tools/reverify.py verifies them.
  python pipeline/facts.py promise-p2 && python tools/kg_candidates.py promise-p2
"""
import itertools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import networkx as nx  # noqa: E402
from candidates import sentence_vectors  # noqa: E402
from common import load, pair_key, save  # noqa: E402
from prolog_check import BROAD_SUBJECTS, norm_text  # noqa: E402
from propose_verify import MARK  # noqa: E402

MERGE = 0.85
MAX_SLOT = 12
DEP_ACTIONS = {"call", "use", "access", "read", "send", "forward", "depend", "query", "write", "connect"}


def entity(text):
    t = re.sub(r"\s+", " ", norm_text(text)).strip() if text else ""
    return t or None


def broad(name):
    return not name or any(w in BROAD_SUBJECTS for w in name.split())


def merge(names):
    names = sorted(names)
    if len(names) < 2:
        return {n: n for n in names}
    vec = sentence_vectors(names)
    sim = vec @ vec.T
    parent = list(range(len(names)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, j in itertools.combinations(range(len(names)), 2):
        if sim[i, j] >= MERGE:
            parent[root(i)] = root(j)
    groups = {}
    for i, n in enumerate(names):
        groups.setdefault(root(i), []).append(n)
    return {m: min(ms, key=lambda x: (len(x), x)) for ms in groups.values() for m in ms}


def build(facts, text):
    raw = {}
    for rid, f in facts.items():
        if f:
            raw[rid] = {"s": entity(f.get("subject")), "o": entity(f.get("object")), "t": entity(f.get("target")),
                        "f": f}
    canon = merge({x for r in raw.values() for x in (r["s"], r["o"], r["t"]) if x})
    g = nx.MultiDiGraph()
    touches = {}
    for rid, r in raw.items():
        f = r["f"]
        s = canon.get(r["s"]) if r["s"] else "system"
        info = {"req": rid, "action": entity(f.get("action")) or "do",
                "modality": str(f.get("modality") or "must").lower().replace(" ", "_"),
                "only": f.get("only") is True or bool(re.search(r"\bonly\b", text[rid], re.I)),
                "restrict": bool(MARK.search(text[rid])),
                "amount": (str(f.get("limit") or "") + "|" + str(f.get("quantity") or "")).lower()
                if (f.get("limit") or f.get("quantity")) else None}
        things = {canon[x] for x in (r["o"], r["t"]) if x} | ({s} if not broad(s) else set())
        for o in things:
            touches.setdefault(o, []).append(info)
        if r["o"]:
            g.add_edge(s, canon[r["o"]], **info)
    return g, touches


def clash(x, y):
    if x["restrict"] != y["restrict"] or x["only"] != y["only"]:
        return "restriction"
    if x["modality"] != y["modality"]:
        return "modality"
    if x["amount"] and y["amount"] and x["amount"] != y["amount"]:
        return "amount"
    return None


def kg_pairs(touches):
    out = {}
    for thing, infos in touches.items():
        if len(infos) > MAX_SLOT:
            continue
        for x, y in itertools.combinations(infos, 2):
            if x["req"] != y["req"] and (why := clash(x, y)):
                out.setdefault(pair_key(x["req"], y["req"]), f"{thing}: {why}")
    return out


def chains(g):
    pos = nx.DiGraph()
    for s, o, d in g.edges(data=True):
        if d["modality"] == "must" and d["action"].split()[0] in DEP_ACTIONS and s != o:
            pos.add_edge(s, o, req=d["req"])
    found = []
    for s, t, d in g.edges(data=True):
        if d["modality"] == "must_not" and d["action"].split()[0] in DEP_ACTIONS and s in pos and t in pos \
                and nx.has_path(pos, s, t):
            path = nx.shortest_path(pos, s, t)
            if len(path) > 2:
                found.append({"forbidden": d["req"], "path": path,
                              "chain": [pos[u][v]["req"] for u, v in zip(path, path[1:])]})
    return found


def main():
    ds = sys.argv[1]
    run = ROOT / "runs" / ds
    text = {r["id"]: r["text"] for r in load(run / "requirements.json")}
    g, touches = build(load(run / "facts.json"), text)
    pairs = kg_pairs(touches)
    src = run / "pv_qwen.json" if (run / "pv_qwen.json").exists() else run / "pv.json"
    pv = load(src)
    have = {pair_key(r["a"], r["b"]): r for r in pv["results"]}
    for k, r in have.items():
        r["kg"] = pairs.get(k)
    added = 0
    for (a, b), why in sorted(pairs.items()):
        if (a, b) not in have:
            pv["results"].append({"a": a, "b": b, "proposed_in": [], "neighbour": False, "kg": why, "clash": None,
                                  "variant": False, "rules": {}, "verify_ab": None, "verify_ba": None,
                                  "raw_ab": None, "raw_ba": None})
            added += 1
    ch = chains(g)
    save(src, pv)
    save(run / "pv.json", pv)
    save(run / "kg.json", {"pairs": [{"a": a, "b": b, "why": w} for (a, b), w in pairs.items()], "chains": ch,
                           "things": {k: [i["req"] for i in v] for k, v in touches.items()}})
    print(f"{ds}: graph {g.number_of_nodes()} things, {g.number_of_edges()} edges; {len(pairs)} kg pairs, "
          f"{added} new candidates -> {len(pv['results'])}; {len(ch)} multi-hop chains")


if __name__ == "__main__":
    main()
