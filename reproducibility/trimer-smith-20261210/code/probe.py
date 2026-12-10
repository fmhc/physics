import pickle, sys, itertools, numpy as np
cols,U=pickle.load(open(sys.argv[1],'rb'))
ci={c:i for i,c in enumerate(cols)}
# Terme: (zeile, spalte, ex,ey,ez, koeff)
T=np.array([(r,ci[c],k[0],k[1],k[2],v) for r,u in enumerate(U) for c,p in u for k,v in p],dtype=np.int64)
nr=len(U)
def rank_mod(A,p):
    A=A.copy()%p; r=0; n,m=A.shape
    for c in range(m):
        piv=None
        for i in range(r,n):
            if A[i,c]: piv=i;break
        if piv is None: continue
        A[[r,piv]]=A[[piv,r]]
        A[r]=(A[r]*pow(int(A[r,c]),-1,p))%p
        nz=np.nonzero(A[:,c])[0]
        for i in nz:
            if i!=r: A[i]=(A[i]-A[i,c]*A[r])%p
        r+=1
    return r
for p in [2,3,5,7,11,13,17,19,23]:
    pw=np.array([[pow(a,e,p) for e in range(8)] for a in range(p)],dtype=np.int64)
    bad=[]
    for mu in itertools.product(range(1,p),repeat=3):
        val=(T[:,5]*pw[mu[0],T[:,2]]*pw[mu[1],T[:,3]]%p*pw[mu[2],T[:,4]])%p
        A=np.zeros((nr,5),dtype=np.int64); np.add.at(A,(T[:,0],T[:,1]),val)
        rk=rank_mod(A,p)
        if rk<3: bad.append((mu,rk))
    print(p,'Punkte',(p-1)**3,'Rangabfall bei',bad[:12],len(bad),flush=True)
