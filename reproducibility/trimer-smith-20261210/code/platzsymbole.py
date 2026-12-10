# Schritt 1: Platzsymbole m_A, m_B aus der Gitterdefinition; Abgleich mit S (S*m = 0) und mit Q aus Ergebnis E.
# Aufruf: platzsymbole.py S.json
import json, sys, itertools
from sympy import symbols, Poly, ZZ, expand, factor, Matrix, simplify
x,y,z=symbols('x y z')
NN=list(itertools.product((1,-1),repeat=3))
def add(p,d): return (p[0]+d[0],p[1]+d[1],p[2]+d[2])
pts=[p for p in itertools.product(range(-4,6),repeat=3) if len({c%2 for c in p})==1]
tris=set()
for p in pts:
    for a in range(3):
        e=[0,0,0]; e[a]=2; p2=add(p,tuple(e))
        for q in {add(p,d) for d in NN}&{add(p2,d) for d in NN}:
            tris.add(tuple(sorted((p,p2,q))))
typen=sorted(t for t in tris if t[0] in ((0,0,0),(1,1,1)))
print('Typen:',len(typen))
def mon(p):
    c=tuple((v-(p[0]%2))//2 for v in p); return x**c[0]*y**c[1]*z**c[2]
mA=[sum(mon(p) for p in t if p[0]%2==0) for t in typen]
mB=[sum(mon(p) for p in t if p[0]%2==1) for t in typen]
D=json.load(open(sys.argv[1]))
def lin(m):
    bad=0
    for row in D:
        s=0
        for cl,j,typ,u,sg in row: s+=sg*x**u[0]*y**u[1]*z**u[2]*m[typ]
        if expand(s)!=0: bad+=1
    return bad
print('Zeilen von S mit S*m_A != 0:',lin(mA),'| S*m_B != 0:',lin(mB),'(von',len(D),')')
res=[6,8,13,16,23]
q1=[1+x,1+x,x*y*z,x*(1+z),x*y*z]; q2=[-x,z-1-x,y*z*(1+z-x),y*z-x-x*z,y*z]
a=[mA[i] for i in res]; b=[mB[i] for i in res]
print('m_A (Resttypen):',a); print('m_B (Resttypen):',b)
# g mit [m_A m_B] = Q*g aus zwei Zeilen loesen, dann alle Zeilen pruefen
def solve(v):
    M=Matrix([[q1[2],q2[2]],[q1[4],q2[4]]]); r=M.LUsolve(Matrix([v[2],v[4]]))
    return [factor(simplify(e)) for e in r]
gA=solve(a); gB=solve(b)
print('m_A = Q*',gA,'| stimmt in allen 5 Zeilen:',all(expand(simplify(q1[i]*gA[0]+q2[i]*gA[1]-a[i]))==0 for i in range(5)))
print('m_B = Q*',gB,'| stimmt in allen 5 Zeilen:',all(expand(simplify(q1[i]*gB[0]+q2[i]*gB[1]-b[i]))==0 for i in range(5)))
print('det g =',factor(simplify(gA[0]*gB[1]-gA[1]*gB[0])))
