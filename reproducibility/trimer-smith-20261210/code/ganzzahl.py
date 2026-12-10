import pickle, sys, itertools, numpy as np
from math import lcm
from sympy import symbols, Poly, ZZ, QQ, factorint
from sympy.polys.matrices import DomainMatrix
x,y,z=symbols('x y z')
rows=pickle.load(open(sys.argv[1],'rb'))
NSEL=int(sys.argv[2]); DMAX=int(sys.argv[3])
deg=[max(e.total_degree() for e in r) for r in rows]; nt=[sum(len(e.terms()) for e in r) for r in rows]
order=sorted(range(len(rows)),key=lambda i:(deg[i],nt[i]))
def det3(R,C):
    a=[[rows[i][j] for j in C] for i in R]
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
gens={}
for R in itertools.combinations(order[:NSEL],3):
    for C in itertools.combinations(range(5),3):
        d=det3(R,C)
        if d.is_zero: continue
        t=d.terms(); mn=tuple(min(m[i] for m,_ in t) for i in range(3))
        key=tuple(sorted(((m[0]-mn[0],m[1]-mn[1],m[2]-mn[2]),int(c)) for m,c in t))
        neg=tuple((m,-c) for m,c in key)
        gens[min(key,neg)]=1
gens=sorted(gens,key=lambda g:(max(sum(m) for m,_ in g),len(g)))
print('Erzeuger',len(gens),'Grade',sorted({max(sum(m) for m,_ in g) for g in gens}))
P0=2147483629
def build(D):
    mons=[m for m in itertools.product(range(D+1),repeat=3) if sum(m)<=D]
    idx={m:i for i,m in enumerate(mons)}
    R=[]
    for gi,g in enumerate(gens):
        dg=max(sum(m) for m,_ in g)
        for s in mons:
            if sum(s)+dg>D: continue
            R.append((gi,s))
    return mons,idx,R
def rowvec(g,s,idx,n):
    v=np.zeros(n,dtype=np.int64)
    for m,c in g: v[idx[(m[0]+s[0],m[1]+s[1],m[2]+s[2])]]=c
    return v
def rref_mod(M,p):
    M=M%p; n,m=M.shape; piv=[]; used=[]; r=0
    rowid=np.arange(n)
    for c in range(m):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        i=r+nz[0]
        if i!=r: M[[r,i]]=M[[i,r]]; rowid[[r,i]]=rowid[[i,r]]
        M[r]=(M[r]*pow(int(M[r,c]),-1,p))%p
        nzr=np.nonzero(M[:,c])[0]; nzr=nzr[nzr!=r]
        if len(nzr): M[nzr]=(M[nzr]-np.outer(M[nzr,c],M[r]))%p
        piv.append(c); r+=1
        if r==n: break
    return M[:r],piv,rowid[:r]
def monome_im_raum(D,p):
    mons,idx,R=build(D); n=len(mons)
    M=np.stack([rowvec(gens[gi],s,idx,n) for gi,s in R])
    E,piv,rid=rref_mod(M,p)
    hit=[mons[piv[i]] for i in range(len(piv)) if np.count_nonzero(E[i])==1]
    return mons,idx,R,M,piv,rid,hit
found=None
for D in range(4,DMAX+1):
    mons,idx,R,M,piv,rid,hit=monome_im_raum(D,P0)
    print('D',D,'Monome',len(mons),'Zeilen',len(R),'Rang',len(piv),'Monome im Zeilenraum',len(hit),hit[:4],flush=True)
    if hit: found=(D,hit); break
if not found: sys.exit('kein Monom bis DMAX')
D,hit=found
tgt=min(hit,key=sum)
# exakte Loesung c*M[rid]=e_tgt ueber Q
A=M[rid]  # unabhaengige Zeilen (mod P0 => auch ueber Q)
A=A[:,piv]  # quadratisch, regulaer mod P0
b=[0]*len(piv); 
if tgt not in [mons[c] for c in piv]: sys.exit('Ziel nicht Pivot')
b[[mons[c] for c in piv].index(tgt)]=1
AT=DomainMatrix([[QQ(int(A[i,j])) for i in range(A.shape[0])] for j in range(A.shape[1])],(A.shape[1],A.shape[0]),QQ)
bb=DomainMatrix([[QQ(v)] for v in b],(len(b),1),QQ)
print('loese exakt, Groesse',A.shape,flush=True)
c=AT.lu_solve(bb)
cv=[c[i,0].element for i in range(len(b))]
# Probe auf allen Spalten
full=M[rid]
for j in range(full.shape[1]):
    s=sum(cv[i]*int(full[i,j]) for i in range(len(cv)) if full[i,j])
    assert s==(1 if mons[j]==tgt else 0), j
Dn=1
for v in cv: Dn=lcm(Dn,int(v.denominator))
print('Ziel-Monom',tgt,'Nenner D =',Dn,'Faktoren',factorint(Dn))
pickle.dump((gens,D,tgt,Dn),open(sys.argv[4],'wb'))
for q in factorint(Dn):
    for D2 in range(4,DMAX+1):
        h=monome_im_raum(D2,q)[-1]
        if h: print('Primzahl',q,': Monom im Ideal mod q ab Grad',D2,h[:2],'=> gut'); break
    else: print('Primzahl',q,': kein Monom bis Grad',DMAX,'=> Kandidat schlecht')
