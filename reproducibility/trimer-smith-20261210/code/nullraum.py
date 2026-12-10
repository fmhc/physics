# Sucht Q in R^{5x2} mit P*Q = 0 (R = Z[x^+-1,y^+-1,z^+-1]) per Ansatz mit Exponenten in einem Kasten.
# Aufruf: nullraum.py P.pkl lo hi Q.pkl
import pickle, sys, itertools
from sympy import QQ
from sympy.polys.matrices import DomainMatrix
cols,U=pickle.load(open(sys.argv[1],'rb')); lo,hi=int(sys.argv[2]),int(sys.argv[3])
ci={c:i for i,c in enumerate(cols)}
box=list(itertools.product(range(lo,hi+1),repeat=3)); nb=len(box)
var={(j,b):j*nb+n for j in range(5) for n,b in enumerate(box)}
eqs={}
for r,u in enumerate(U):
    for c,p in u:
        j=ci[c]
        for k,co in p:
            for b in box:
                key=(r,k[0]+b[0],k[1]+b[1],k[2]+b[2])
                eqs.setdefault(key,{})
                eqs[key][var[(j,b)]]=eqs[key].get(var[(j,b)],0)+co
rows=sorted({tuple(sorted(e.items())) for e in eqs.values()})
print('Unbekannte',5*nb,'Gleichungen',len(rows),flush=True)
A=DomainMatrix([[QQ(dict(r).get(c,0)) for c in range(5*nb)] for r in rows],(len(rows),5*nb),QQ)
ns=A.nullspace().to_Matrix()
print('Dimension des Loesungsraums im Kasten:',ns.shape[0])
sol=[]
for i in range(ns.shape[0]):
    v=list(ns.row(i)); d=1
    from math import lcm, gcd
    for a in v: d=lcm(d,int(a.q))
    v=[int(a*d) for a in v]; g=0
    for a in v: g=gcd(g,a)
    v=[a//g for a in v]
    q=[{box[n]:v[j*nb+n] for n in range(nb) if v[j*nb+n]} for j in range(5)]
    sol.append(q)
    print(i,'Werte bei (1,1,1):',[sum(e.values()) for e in q],'Terme:',[len(e) for e in q])
pickle.dump((cols,sol),open(sys.argv[4],'wb'))
