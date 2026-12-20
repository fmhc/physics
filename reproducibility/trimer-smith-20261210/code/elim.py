import json, sys, pickle
from collections import defaultdict
D=json.load(open(sys.argv[1]))
# Zeile: Liste von [klasse, j, typ, [ux,uy,uz], sg]
def padd(a,b,c=1):
    r=dict(a)
    for k,v in b.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def pmul(a,b):
    r=defaultdict(int)
    for (k1,v1) in a.items():
        for (k2,v2) in b.items():
            r[(k1[0]+k2[0],k1[1]+k2[1],k1[2]+k2[2])]+=v1*v2
    return {k:v for k,v in r.items() if v}
S=[]
for row in D:
    r={}
    for e in row:
        typ=e[2]; u=tuple(e[3]); sg=e[4]
        r[typ]=padd(r.get(typ,{}),{u:sg})
    S.append({c:p for c,p in r.items() if p})
print('Zeilen',len(S),'Spalten',sorted({c for r in S for c in r}))
print('Terme je Zeile',sorted({sum(len(p) for p in r.values()) for r in S}))
rows=[dict(r) for r in S]; piv=[]; cols=set(range(24)); ids=list(range(len(S))); plog=[]   # ids, plog: Pivotprotokoll (20.12.2026)
while True:
    best=None
    for i,r in enumerate(rows):
        for c,p in r.items():
            if len(p)==1 and abs(next(iter(p.values())))==1:
                w=len(r)
                if best is None or w<best[0]: best=(w,i,c)
    if best is None: break
    _,i,c=best; plog.append([ids.pop(i),c]); pr=rows.pop(i); (m,e),=pr[c].items(); piv.append(c); cols.discard(c)
    inv={(-m[0],-m[1],-m[2]):e}
    new=[]; nid=[]
    for r,rid in zip(rows,ids):
        if c in r:
            f=pmul(r[c],inv)
            r2=dict(r); del r2[c]
            for c2,p2 in pr.items():
                if c2==c: continue
                q=padd(r2.get(c2,{}),pmul(f,p2),-1)
                if q: r2[c2]=q
                elif c2 in r2: del r2[c2]
            r=r2
        if r: new.append(r); nid.append(rid)
    rows=new; ids=nid
print('Pivots',len(piv),'Restspalten',sorted(cols),'Restzeilen',len(rows))
# normieren: Monomverschiebung, Vorzeichen; Duplikate entfernen
def norm(r):
    ks=[k for p in r.values() for k in p]
    mn=tuple(min(k[i] for k in ks) for i in range(3))
    q={c:{(k[0]-mn[0],k[1]-mn[1],k[2]-mn[2]):v for k,v in p.items()} for c,p in r.items()}
    key=tuple(sorted((c,tuple(sorted(p.items()))) for c,p in q.items()))
    neg=tuple(sorted((c,tuple(sorted((k,-v) for k,v in p.items()))) for c,p in q.items()))
    return min(key,neg)
U=sorted(set(norm(r) for r in rows))
print('verschiedene Restzeilen',len(U))
def show(p):
    return ' + '.join(f"{v}*x^{k[0]}y^{k[1]}z^{k[2]}" for k,v in p)
for u in U[:12]:
    print({c:show(p) for c,p in u})
print('max Terme pro Eintrag',max(len(p) for u in U for c,p in u),'max Koeff',max(abs(v) for u in U for c,p in u for k,v in p))
pickle.dump((sorted(cols),U),open(sys.argv[2],'wb'))
if len(sys.argv)>3:   # Pivotprotokoll [urspruengliche Zeile, Spalte] und P als JSON, fuer kette.py
    json.dump({'pivots':plog,'spalten':sorted(cols),'P':[[[c,[[list(k),v] for k,v in p]] for c,p in u] for u in U]},open(sys.argv[3],'w'))
