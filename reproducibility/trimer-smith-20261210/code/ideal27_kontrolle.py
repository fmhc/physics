# Kontrollcode fuer Ergebnis A, getrennt geschrieben: Rechnung in Z[x,y,z] mit sympy-Ringelementen (PolyRing),
# Pivotwahl spaltenweise (andere Reihenfolge als elim.py), andere Zeilenauswahl fuer die Minoren,
# Probe der Identitaet durch Ausmultiplizieren.
import json, sys, itertools
from math import lcm
from sympy import ring, ZZ, QQ, Integer
from sympy.polys.matrices import DomainMatrix
R,x,y,z=ring('x,y,z',ZZ)
D=json.load(open(sys.argv[1])); OFF=3
S=[[R.zero for _ in range(24)] for _ in D]
for i,row in enumerate(D):
    for e in row:
        u=e[3]; S[i][e[2]]+=e[4]*x**(u[0]+OFF)*y**(u[1]+OFF)*z**(u[2]+OFF)
def ismon(p): return len(p)==1 and abs(list(p.values())[0])==1
def kuerze(r):
    ts=[m for e in r for m in e.keys()]
    if not ts: return r
    mn=tuple(min(m[i] for m in ts) for i in range(3))
    if not any(mn): return r
    return [R.from_dict({(m[0]-mn[0],m[1]-mn[1],m[2]-mn[2]):c for m,c in e.items()}) for e in r]
rows=[kuerze(r) for r in S]; frei=list(range(24)); npiv=0
while True:
    gef=None
    for c in frei:
        kand=[i for i,r in enumerate(rows) if ismon(r[c])]
        if kand: gef=(min(kand,key=lambda i:sum(len(e) for e in rows[i])),c); break
    if not gef: break
    i,c=gef; pr=rows[i]; pm=pr[c]; neu=[]
    for k,r in enumerate(rows):
        if k==i: continue
        if r[c]:
            f=r[c]; r=kuerze([pm*r[j]-f*pr[j] for j in range(24)])
        if any(r): neu.append(r)
    rows=neu; frei.remove(c); npiv+=1
    print('  Pivot',npiv,'Spalte',c,'Zeilen',len(rows),'max Terme',max(len(e) for r in rows for e in r),flush=True)
k=22-npiv
print('Pivots',npiv,'Restspalten',frei,'Restzeilen',len(rows),'Minorengroesse',k,flush=True)
Q=[[r[c] for c in frei] for r in rows]
print('alle Eintraege der Restmatrix bei (1,1,1) durch 3 teilbar:',all(e(1,1,1)%3==0 for r in Q for e in r),flush=True)
def det(a):
    n=len(a)
    if n==1: return a[0][0]
    return sum(((-1)**j)*a[0][j]*det([row[:j]+row[j+1:] for row in a[1:]]) for j in range(n) if a[0][j])
def prim(p):
    mn=tuple(min(m[i] for m in p.keys()) for i in range(3))
    return R.from_dict({(m[0]-mn[0],m[1]-mn[1],m[2]-mn[2]):c for m,c in p.items()})
grad=lambda r:max(sum(m) for e in r for m in e.keys())
order=sorted(range(len(Q)),key=lambda i:(grad(Q[i]),sum(len(e) for e in Q[i]),i))
NSEL=int(sys.argv[2]) if len(sys.argv)>2 else 7; NGEN=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
sel=order[1:1+NSEL]                     # andere Zeilenauswahl als ganzzahl.py
gens=[]
for Rw in itertools.combinations(sel,k):
    for C in itertools.combinations(range(len(frei)),k):
        d=det([[Q[i][j] for j in C] for i in Rw])
        if d:
            d=prim(d)
            if d not in gens and -d not in gens: gens.append(d)
dg=lambda g:max(sum(m) for m in g.keys())
gens=sorted(gens,key=lambda g:(dg(g),len(g)))[:NGEN]
print('Erzeuger',len(gens),'Grade',sorted({dg(g) for g in gens}),flush=True)
for Dg in range(3,12):
    mons=[m for m in itertools.product(range(Dg+1),repeat=3) if sum(m)<=Dg]; idx={m:i for i,m in enumerate(mons)}
    prod=[(g,s) for g in gens for s in mons if sum(s)+dg(g)<=Dg]
    if not prod: continue
    A=[[0]*(len(prod)+1) for _ in mons]
    for j,(g,s) in enumerate(prod):
        for m,c in g.items(): A[idx[(m[0]+s[0],m[1]+s[1],m[2]+s[2])]][j]=int(c)
    A[idx[(0,0,0)]][len(prod)]=1
    Rr,piv=DomainMatrix([[QQ(v) for v in r] for r in A],(len(mons),len(prod)+1),QQ).rref()
    if len(prod) in piv: print('Grad',Dg,': 1 nicht im Erzeugnis',flush=True); continue
    Rr=Rr.to_Matrix(); sol=[Integer(0)]*len(prod)
    for r,pc in enumerate(piv): sol[pc]=Rr[r,len(prod)]
    N=1
    for v in sol: N=lcm(N,int(v.q))
    tot=R.zero
    for v,(g,s) in zip(sol,prod):
        if v: tot+=int(v*N)*x**s[0]*y**s[1]*z**s[2]*g
    print('Grad',Dg,': Hauptnenner',N,' Probe Summe == N:',tot==R(N),' benutzte Produkte',sum(1 for v in sol if v),flush=True)
    from sympy import factorint, GF
    for q in factorint(N):
        Fq=GF(q); Mq=DomainMatrix([[Fq(v) for v in r] for r in A],(len(mons),len(prod)+1),Fq)
        _,pq=Mq.rref()
        print('   modulo',q,': 1 im Erzeugnis der Produkte bis Grad',Dg,':',len(prod) not in pq,flush=True)
    break
