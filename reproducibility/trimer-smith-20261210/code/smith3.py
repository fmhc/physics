# 3-adische Smith-Exponenten der periodisierten Restmatrix P auf R_L = Z[t]/(t_a^L-1); Kontrolle mod q
import pickle, sys, itertools, numpy as np, time
cols,U=pickle.load(open(sys.argv[1],'rb'))
ci={c:i for i,c in enumerate(cols)}
T=[(r,ci[c],k,v) for r,u in enumerate(U) for c,p in u for k,v in p]
def periodisiert(L):
    n=L**3; M=np.zeros((len(U)*n,5*n),dtype=np.int64)
    cells=list(itertools.product(range(L),repeat=3)); cid={c:i for i,c in enumerate(cells)}
    for r,c,k,v in T:
        for i,a in enumerate(cells):
            b=cid[((a[0]+k[0])%L,(a[1]+k[1])%L,(a[2]+k[2])%L)]
            M[r*n+i,c*n+b]+=v
    return M
def elim_einheiten(M,mod,p):
    # Zeilenelimination mit Einheitspivots; gibt Zahl der Pivots und Restmatrix (Zeilen ohne Pivot, Spalten ohne Pivot)
    n,m=M.shape; alive=np.ones(n,bool); colfree=np.ones(m,bool); cnt=0
    changed=True
    while changed:
        changed=False
        for c in np.nonzero(colfree)[0]:
            col=M[:,c]
            cand=np.nonzero(alive & (col%p!=0))[0]
            if len(cand)==0: continue
            # duennste Zeile als Pivot
            i=cand[np.argmin(np.count_nonzero(M[cand],axis=1))] if len(cand)<400 else cand[0]
            inv=pow(int(M[i,c]),-1,mod); prow=(M[i]*inv)%mod
            alive[i]=False
            tgt=np.nonzero(alive & (col!=0))[0]
            if len(tgt):
                nzc=np.nonzero(prow)[0]
                M[np.ix_(tgt,nzc)]=(M[np.ix_(tgt,nzc)]-np.outer(M[tgt,c],prow[nzc]))%mod
            colfree[c]=False; cnt+=1; changed=True
    return cnt,M[alive][:,colfree]
def exponenten(L,K=12):
    mod=3**K; M=periodisiert(L)%mod
    ncols=M.shape[1]; res=[]; total=0; lvl=0; cur=mod
    while M.size and lvl<K:
        cnt,M=elim_einheiten(M,cur,3)
        res.append((lvl,cnt)); total+=cnt
        M=M[np.any(M!=0,axis=1)]
        if M.size==0 or not np.any(M): break
        assert not np.any(M%3), 'Rest nicht durch 3 teilbar'
        M=M//3; cur//=3; lvl+=1
    return ncols,total,res
def rang_mod(L,q):
    M=periodisiert(L)%q
    cnt,_=elim_einheiten(M,q,q)
    return cnt
for L in [int(a) for a in sys.argv[2].split(',')]:
    t=time.time(); ncols,total,res=exponenten(L)
    ex=[lv for lv,c in res for _ in range(c) if lv>0]
    line=f"L={L} Spalten={ncols} Rang={total} (soll 3L^3={3*L**3}) Einheiten={res[0][1]} 3-Exponenten={ex}"
    if len(sys.argv)>3:
        line+=' Rang mod q: '+', '.join(f"{q}:{rang_mod(L,q)}" for q in [int(a) for a in sys.argv[3].split(',')])
    print(line,f"[{time.time()-t:.0f}s]",flush=True)
