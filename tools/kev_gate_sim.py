# Offline: Kev scores (tools/kev_score.py) joined with saved gpt-oss answers: gate / rescue / Kev-alone curves.
# Run from the repo root; the "fresh" runs live in the job tmp folder.
import json,sys; sys.path.insert(0,'pipeline')
from common import data_dir
from report_pv import decide
key=lambda a,b:tuple(sorted((a,b)))
J='/Users/Konark/.claude/jobs/8789dd71/tmp/'
runs={'broker':[('saved',f'runs/broker/pv.json'),('fresh',J+'fast_run/old.pv.json')],
      'promise-p2':[('saved','runs/promise-p2/pv.json'),('fresh',J+'step1p2/old.pv.json')]}
def f1(F,gold):
    tp=len(F&gold); P=tp/len(F) if F else 0; R=tp/len(gold); return tp,len(F),(2*P*R/(P+R) if P+R else 0)
def auc(pos,neg):
    if not pos or not neg: return float('nan')
    return sum((p>n)+0.5*(p==n) for p in pos for n in neg)/(len(pos)*len(neg))
for ds,vs in runs.items():
    gold={key(g['a'],g['b']) for g in json.load(open(data_dir(ds) / 'gold.json'))['contradictions']}
    ks=json.load(open(f'runs/{ds}/kev_scores.json'))['scores']; kev={key(*k.split('|')):v for k,v in ks.items()}
    pos=[v for k,v in kev.items() if k in gold]; neg=[v for k,v in kev.items() if k not in gold]
    print(f"\n== {ds}: Kev AUC on candidates {auc(pos,neg):.2f} | real conflicts' Kev scores: {sorted(round(p,2) for p in pos)}")
    for name,path in vs:
        rows=json.load(open(path))['results']
        ans=lambda r:(r['raw_ab'] is not None)+(r['raw_ba'] is not None)
        total=sum(ans(r) for r in rows)
        g=lambda r:max(r['verify_ab']['conflict'] if r['verify_ab'] else 0, r['verify_ba']['conflict'] if r['verify_ba'] else 0)
        gp=[float(g(r)) for r in rows if key(r['a'],r['b']) in gold]; gn=[float(g(r)) for r in rows if key(r['a'],r['b']) not in gold]
        base={key(r['a'],r['b']) for r in rows if decide(r) in('confirmed','likely')}
        tp,n,F=f1(base,gold)
        print(f" [{name} gpt-oss answers] gpt-oss: {total} answers, correct {tp}/{n}, F1 {F:.2f}")
        for t in (0.02,0.05,0.1,0.2,0.3):
            out=set(); saved=0
            for r in rows:
                k=key(r['a'],r['b'])
                if kev[k]<t:
                    saved+=ans(r); x=dict(r,verify_ab=None,verify_ba=None)
                else: x=r
                if decide(x) in('confirmed','likely'): out.add(k)
            tp,n,F=f1(out,gold)
            print(f"   gate t={t:<4} skips {saved:3}/{total} answers ({saved/total:4.0%}, ~{saved*4.5/60:.1f} min) -> correct {tp}/{n} F1 {F:.2f}")
        for t in (0.5,0.7,0.9):
            out=set(base)|{k for k in kev if kev[k]>=t}
            tp,n,F=f1(out,gold); print(f"   + Kev rescue p>={t}: correct {tp}/{n} F1 {F:.2f}")
    for t in (0.3,0.5,0.7):
        out={k for k in kev if kev[k]>=t}; tp,n,F=f1(out,gold); print(f"   Kev ALONE p>={t}: correct {tp}/{n} F1 {F:.2f} (no gpt-oss)")
