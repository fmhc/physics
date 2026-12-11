# Aufbau von Plaetzen, Dreiecken, M und w, woertlich aus windungen.py uebernommen (ohne Sechser und D2).
import itertools, numpy as np
def aufbau_klein(L):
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
    return len(sites),len(tris),sites,tris,M,w%3
