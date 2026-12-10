# Schritt 2: Windungsfunktionale w_x, w_y, w_z (lattice.tex) an der Katalogmatrix: Erhaltung modulo 3 und
# Unabhaengigkeit von U = Spann(M, 1) fuer L mit und ohne Teiler 3.  Aufruf: windungen.py 4,5,6
import sys, itertools, numpy as np
def aufbau(L):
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
            for q in {add(p,d) for d in NN}&{add(p2,d) for d in NN}:
                t=frozenset((sid[p],sid[p2],sid[q]))
                if len(t)==3: tris.add(t)
    tris=sorted(tris,key=sorted)
    # Sechser und Zerlegungen: alle Paare disjunkter Dreiecke nach Vereinigung gruppieren (nur nahe Paare)
    durch=[[] for _ in sites]
    for n,t in enumerate(tris):
        for v in t: durch[v].append(n)
    nb=[]
    for s in sites:
        q={sid[add(s,d)] for d in NN}
        for a in range(3):
            for sg in (2,-2):
                e=[0,0,0]; e[a]=sg; q.add(sid[add(s,e)])
        nb.append(q)
    zer={}
    for n,t in enumerate(tris):
        kand=set()
        for v in t:
            for w in nb[v]: kand.update(durch[w])
        for k in kand:
            if k>n and not (tris[k]&t): zer.setdefault(t|tris[k],set()).add((n,k))
    rows=[]
    for h,zs in zer.items():
        zs=sorted(zs)
        if len(zs)>=2:
            for zj in zs[1:]: rows.append((zs[0],zj))
    D=np.zeros((len(rows),len(tris)),dtype=np.int64)
    for r,(z0,zj) in enumerate(rows):
        for t in zj: D[r,t]+=1
        for t in z0: D[r,t]-=1
    M=np.zeros((len(sites),len(tris)),dtype=np.int64)
    w=np.zeros((3,len(tris)),dtype=np.int64)
    for n,t in enumerate(tris):
        vs=sorted(t); p0=sites[vs[0]]
        for v in vs:
            M[v,n]=1; p=sites[v]
            for a in range(3):
                d=(p[a]-p0[a])%m
                if d>m//2: d-=m
                w[a,n]+=(p0[a]+d)//m      # floor der gehobenen Koordinate / (2L)
    return len(sites),len(tris),D,M,w%3
def rang3(A):
    A=A.copy()%3; r=0
    for c in range(A.shape[1]):
        nz=np.nonzero(A[r:,c])[0]
        if len(nz)==0: continue
        i=r+nz[0]; A[[r,i]]=A[[i,r]]
        if A[r,c]==2: A[r]=(A[r]*2)%3
        o=np.nonzero(A[:,c])[0]; o=o[o!=r]
        if len(o): A[o]=(A[o]-np.outer(A[o,c],A[r]))%3
        r+=1
        if r==A.shape[0]: break
    return r
for L in [int(a) for a in sys.argv[1].split(',')]:
    N,F,D,M,w=aufbau(L)
    verl=[int(np.count_nonzero((D@w[a])%3)) for a in range(3)]
    eins=np.ones((1,F),dtype=np.int64)
    rU=rang3(np.vstack([M,eins])); rUW=rang3(np.vstack([M,eins,w])); rMW=rang3(np.vstack([M,w]))
    print(f"L={L} N={N} |F|={F} Zeilen={D.shape[0]} | Zeilen mit D2*w_a != 0 mod 3: {verl} | dim U={rU} (soll {N}) | dim(U+W)={rUW} (N+3={N+3}) | Rang[M;w]={rMW}",flush=True)
