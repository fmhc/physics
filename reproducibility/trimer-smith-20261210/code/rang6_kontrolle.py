# Schritt 5: zweite, anders geschriebene Rechnung des Rangs aus (S3): sympy-Ableitungen und Rang ueber GF(3).
import pickle, sys
from sympy import symbols, Poly, ZZ, GF, diff
from sympy.polys.matrices import DomainMatrix
x,y,z=symbols('x y z'); cols,U=pickle.load(open(sys.argv[1],'rb')); ci={c:i for i,c in enumerate(cols)}
F=GF(3); vecs=[]
for u in U:
    r=[0]*5
    for c,p in u: r[ci[c]]=sum(v*x**k[0]*y**k[1]*z**k[2] for k,v in p)
    v=[]
    for e in r:
        e0=e.subs({x:1,y:1,z:1}) if e!=0 else 0
        assert e0%3==0
        v.append(int(e0)//3)
        for s in (x,y,z): v.append(int(diff(e,s).subs({x:1,y:1,z:1})) if e!=0 else 0)
    vecs.append([F(a) for a in v])
print('Rang ueber GF(3):',DomainMatrix(vecs,(len(vecs),20),F).rank())
