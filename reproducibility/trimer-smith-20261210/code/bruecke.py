# Schritt 3: Anschluss Katalog <-> periodisiertes Symbol ueber Z, Sechser fuer Sechser.
# Fuer jedes L: Sechser (als Platzmengen) und ihre Zerlegungsmengen aus (a) dem Katalog nach Definition und
# (b) den 90*L^3 periodisierten Symbolzeilen. Gleichheit => gleicher Z-Zeilenraum (lem:rowspace).
# Aufruf: bruecke.py S.json 3,4,5,6
import json, sys, itertools
D=json.load(open(sys.argv[1]))
NN=list(itertools.product((1,-1),repeat=3))
def addi(p,d): return (p[0]+d[0],p[1]+d[1],p[2]+d[2])
pts=[p for p in itertools.product(range(-4,6),repeat=3) if len({c%2 for c in p})==1]
ti=set()
for p in pts:
    for a in range(3):
        e=[0,0,0]; e[a]=2; p2=addi(p,tuple(e))
        for q in {addi(p,d) for d in NN}&{addi(p2,d) for d in NN}: ti.add(tuple(sorted((p,p2,q))))
typen=sorted(t for t in ti if t[0] in ((0,0,0),(1,1,1)))
for L in [int(a) for a in sys.argv[2].split(',')]:
    m=2*L; red=lambda p:(p[0]%m,p[1]%m,p[2]%m)
    sites=[(2*i,2*j,2*k) for i in range(L) for j in range(L) for k in range(L)]+[(2*i+1,2*j+1,2*k+1) for i in range(L) for j in range(L) for k in range(L)]
    add=lambda p,d:red(addi(p,d))
    tris=set()
    for p in sites:
        for a in range(3):
            e=[0,0,0]; e[a]=2; p2=add(p,e)
            for q in {add(p,d) for d in NN}&{add(p2,d) for d in NN}:
                t=frozenset((p,p2,q))
                if len(t)==3: tris.add(t)
    tl=sorted(tris,key=sorted); durch={}
    for t in tl:
        for v in t: durch.setdefault(v,[]).append(t)
    kat={}
    for t in tl:
        kand=set()
        for v in t:
            for d in NN+[(2,0,0),(-2,0,0),(0,2,0),(0,-2,0),(0,0,2),(0,0,-2)]:
                kand.update(durch[add(v,d)])
        for k in kand:
            if not (k&t): kat.setdefault(t|k,set()).add(frozenset((t,k)))
    kat={h:z for h,z in kat.items() if len(z)>=2}
    sym={}; entartet=0; fremd=0
    for u0 in itertools.product(range(L),repeat=3):
        for row in D:
            plus=[];minus=[]
            for cl,j,typ,u,sg in row:
                t=frozenset(red((p[0]+2*(u[0]+u0[0]),p[1]+2*(u[1]+u0[1]),p[2]+2*(u[2]+u0[2]))) for p in typen[typ])
                if len(t)<3 or t not in tris: fremd+=1
                (plus if sg>0 else minus).append(t)
            zp=frozenset(plus); zm=frozenset(minus)
            hp=frozenset().union(*plus); hm=frozenset().union(*minus)
            if hp!=hm or len(hp)!=6 or len(zp)!=2 or len(zm)!=2: entartet+=1; continue
            sym.setdefault(hp,set()).update((zp,zm))
    gleich=(set(kat)==set(sym)) and all(kat[h]==sym[h] for h in kat)
    kv={}
    for z in kat.values(): kv[len(z)]=kv.get(len(z),0)+1
    nur_kat=len(set(kat)-set(sym)); nur_sym=len(set(sym)-set(kat)); versch=sum(1 for h in set(kat)&set(sym) if kat[h]!=sym[h])
    print(f"L={L} |F|={len(tl)} Sechser Katalog={len(kat)} {dict(sorted(kv.items()))} | Symbol={len(sym)} | entartete Symbolzeilen={entartet} fremde Dreiecke={fremd} | nur Katalog={nur_kat} nur Symbol={nur_sym} andere Zerlegungsmenge={versch} | GLEICH={gleich}",flush=True)
