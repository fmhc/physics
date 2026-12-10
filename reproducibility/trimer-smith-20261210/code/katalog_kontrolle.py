# Kontrollcode, getrennt geschrieben: Katalogmatrix D_2(L) direkt aus den Definitionen (lattice.tex),
# ohne Symbol und ohne Einheitspivot-Reduktion. Smith-Bewertungen bei 3 und Raenge mod q.
import sys, itertools, time, numpy as np
def katalog(L):
    m=2*L
    sites=[(2*i,2*j,2*k) for i in range(L) for j in range(L) for k in range(L)]+\
          [(2*i+1,2*j+1,2*k+1) for i in range(L) for j in range(L) for k in range(L)]
    sid={s:n for n,s in enumerate(sites)}
    add=lambda p,d:((p[0]+d[0])%m,(p[1]+d[1])%m,(p[2]+d[2])%m)
    NN=list(itertools.product((1,-1),repeat=3))
    tris=set()
    for p in sites:
        for a in range(3):
            e=[0,0,0]; e[a]=2; p2=add(p,e)
            nb1={add(p,d) for d in NN}; nb2={add(p2,d) for d in NN}
            for q in nb1&nb2:
                t=frozenset((sid[p],sid[p2],sid[q]))
                if len(t)==3: tris.add(t)
    tris=sorted(tris,key=sorted); tid={t:n for n,t in enumerate(tris)}
    durch=[[] for _ in sites]
    for n,t in enumerate(tris):
        for v in t: durch[v].append(n)
    nachbarn=[]
    for s in sites:
        nb={sid[add(s,d)] for d in NN}
        for a in range(3):
            for sg in (2,-2):
                e=[0,0,0]; e[a]=sg; nb.add(sid[add(s,e)])
        nachbarn.append(nb)
    zer={}
    for n,t in enumerate(tris):
        kand=set()
        for v in t:
            for w in nachbarn[v]:
                kand.update(durch[w])
        for k in kand:
            if k>n and not (tris[k]&t):
                zer.setdefault(t|tris[k],set()).add((n,k))
    hex_={h:sorted(z) for h,z in zer.items() if len(z)>=2}
    kvert={}
    for z in hex_.values(): kvert[len(z)]=kvert.get(len(z),0)+1
    rows=[]
    for h in sorted(hex_,key=sorted):
        z=hex_[h]
        for zj in z[1:]: rows.append((z[0],zj))
    D=np.zeros((len(rows),len(tris)),dtype=np.int64)
    for r,(z0,zj) in enumerate(rows):
        for t in zj: D[r,t]+=1
        for t in z0: D[r,t]-=1
    return len(sites),len(tris),len(hex_),kvert,D
def stufen(D,p,K):
    # Bewertungen der Invariantenfaktoren bei p bis Stufe K: wiederholt alle Einheitspivots, dann durch p teilen
    mod=p**K; M=D%mod; out=[]
    for lvl in range(K):
        z=0
        while True:
            mask=(M%p)!=0
            if not mask.any(): break
            sp=np.argmax(mask.any(axis=0)); ze=np.argmax(mask[:,sp])
            pr=(M[ze]*pow(int(M[ze,sp]),-1,mod))%mod
            f=M[:,sp].copy(); f[ze]=0; idx=np.nonzero(f)[0]; nz=np.nonzero(pr)[0]
            if len(idx): M[np.ix_(idx,nz)]=(M[np.ix_(idx,nz)]-np.outer(f[idx],pr[nz]))%mod
            M=np.delete(M,ze,axis=0); M=np.delete(M,sp,axis=1); z+=1
            keep=M.any(axis=1)
            if not keep.all(): M=M[keep]
        out.append(z)
        if M.size==0 or not M.any(): break
        M=M//p; mod//=p
    return out
for L in [int(a) for a in sys.argv[1].split(',')]:
    t=time.time(); N,F,H,kv,D=katalog(L)
    print(f"L={L} N={N} |F|={F} (soll {24*L**3}) Sechser={H} k-Verteilung={dict(sorted(kv.items()))} Zeilen={D.shape[0]}",flush=True)
    st=stufen(D,3,6)
    print(f"   Stufen bei 3 (Anzahl Faktoren mit Bewertung 0,1,2,...): {st}  Summe={sum(st)} soll |F|-N={F-N}",flush=True)
    for q in [int(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else []:
        print(f"   Rang mod {q}: {stufen(D,q,1)[0]}",flush=True)
    print(f"   [{time.time()-t:.0f}s]",flush=True)
