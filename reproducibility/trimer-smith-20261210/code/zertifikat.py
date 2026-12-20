# Erzeugt pruefbare Zertifikate fuer (S4):  (a) 27 * Monom = Summe ganzzahliger Vielfacher von 3x3-Minoren von P,
# (b) modulo 3: Monom * (t_a - 1)^3 = Summe von Vielfachen von 3x3-Minoren, fuer a = x, y, z.
# Aufruf: zertifikat.py P.pkl zertifikat.json [NSEL_a=6] [NSEL_b=10] [DMAX=5]
# Polynome als dict {Exponententripel: Koeffizient}; keine Computeralgebra-Bibliothek. Pruefung getrennt: pruefe_zertifikat.py
import pickle, sys, itertools, json
from fractions import Fraction
from math import lcm
def mul(a,b):
    r={}
    for m,c in a.items():
        for n,d in b.items():
            k=(m[0]+n[0],m[1]+n[1],m[2]+n[2]); r[k]=r.get(k,0)+c*d
    return {k:v for k,v in r.items() if v}
def add(a,b,s=1):
    r=dict(a)
    for k,v in b.items(): r[k]=r.get(k,0)+s*v
    return {k:v for k,v in r.items() if v}
def det3(a):
    t=lambda i,j,k: mul(a[0][i],add(mul(a[1][j],a[2][k]),mul(a[1][k],a[2][j]),-1))
    return add(add(t(0,1,2),t(1,0,2),-1),t(2,0,1))
cols,U=pickle.load(open(sys.argv[1],'rb')); ci={c:i for i,c in enumerate(cols)}
rows=[]
for u in U:
    r=[{} for _ in range(5)]
    for c,p in u: r[ci[c]]={tuple(k):int(v) for k,v in p}
    rows.append(r)
deg=lambda r:max(sum(m) for e in r for m in e); nt=lambda r:sum(len(e) for e in r)
order=sorted(range(len(rows)),key=lambda i:(deg(rows[i]),nt(rows[i])))
NA=int(sys.argv[3]) if len(sys.argv)>3 else 6; NB=int(sys.argv[4]) if len(sys.argv)>4 else 10; DMAX=int(sys.argv[5]) if len(sys.argv)>5 else 5
def minoren(sel):
    out=[]; seen=set()
    for R in itertools.combinations(sel,3):
        for C in itertools.combinations(range(5),3):
            d=det3([[rows[i][j] for j in C] for i in R])
            if not d: continue
            mn=tuple(min(m[i] for m in d) for i in range(3))
            key=tuple(sorted(((m[0]-mn[0],m[1]-mn[1],m[2]-mn[2]),c) for m,c in d.items())); neg=tuple((m,-c) for m,c in key)
            if key in seen or neg in seen: continue
            seen.add(key); out.append((R,C,mn,dict(key)))
    return out
def macaulay(gens,D):
    mons=[m for m in itertools.product(range(D+1),repeat=3) if sum(m)<=D]; idx={m:i for i,m in enumerate(mons)}
    R=[]; tag=[]
    for g,(Rw,C,mn,d) in enumerate(gens):
        dg=max(sum(m) for m in d)
        for s in mons:
            if sum(s)+dg<=D:
                R.append({idx[(m[0]+s[0],m[1]+s[1],m[2]+s[2])]:c for m,c in d.items()}); tag.append((g,s))
    return mons,idx,R,tag
def loese(R,ziel,p=None):
    # sucht c mit Summe c_i R_i = ziel; Elimination ueber Q (p=None) oder F_p, mit Buchfuehrung der Kombination
    F=(lambda v:Fraction(v)) if p is None else (lambda v:v%p)
    inv=(lambda v:1/v) if p is None else (lambda v:pow(v,-1,p))
    red=(lambda v:v) if p is None else (lambda v:v%p)
    basis={}   # Pivotspalte -> (Zeile, Kombination)
    def reduziere(v,k):
        v={j:F(c) for j,c in v.items() if F(c)}; k=dict(k)
        while v:
            j=min(v)
            if j not in basis: return v,k
            bv,bk=basis[j]; f=v[j]
            for jj,c in bv.items():
                nv=red(v.get(jj,0)-f*c)
                if nv: v[jj]=nv
                else: v.pop(jj,None)
            for ii,c in bk.items():
                nk=red(k.get(ii,0)-f*c)
                if nk: k[ii]=nk
                else: k.pop(ii,None)
        return v,k
    for i,r in enumerate(R):
        v,k=reduziere(r,{i:F(1)})
        if v:
            j=min(v); f=inv(v[j]); basis[j]=({jj:red(c*f) for jj,c in v.items()},{ii:red(c*f) for ii,c in k.items()})
    v,k=reduziere(ziel,{})
    if v: return None
    return {i:red(-c) for i,c in k.items()}
cert={'beschreibung':'Terme [Zeilen R von P (Index in P.pkl), Spalten C, Verschiebung s, Koeffizient c]: Summe c * t^(s-mn) * det(P[R,C]) = rechte Seite; mn = komponentenweise kleinster Exponent des Minors'}
# (a)
gens=minoren(order[:NA]); gef=None
for D in range(3,DMAX+1):
    mons,idx,R,tag=macaulay(gens,D)
    for t in sorted(mons,key=sum):
        c=loese(R,{idx[t]:1})
        if c is not None: gef=(D,t,c,tag); break
    print('(a) Grad',D,'Erzeuger',len(gens),'Zeilen',len(R),'gefunden' if gef else 'nichts',flush=True)
    if gef: break
if gef is None: sys.exit('(a) keine Identitaet bis Grad DMAX gefunden')
D,t,c,tag=gef; N=1
for v in c.values(): N=lcm(N,v.denominator)
if 27%N: sys.exit(f'(a) Nenner {N} teilt 27 nicht')
N=27
cert['a']={'nenner':N,'monom':list(t),'terme':[[list(gens[tag[i][0]][0]),list(gens[tag[i][0]][1]),list(tag[i][1]),int(v*N)] for i,v in sorted(c.items())]}
print('(a) Nenner',N,'Monom',t,'Terme',len(c),flush=True)
# (b)
gens=minoren(order[:NB]); cert['b']={}
for a_ in range(3):
    gef=None
    for D in range(3,DMAX+1):
        mons,idx,R,tag=macaulay(gens,D)
        for u in sorted(mons,key=sum):
            if sum(u)+3>D: continue
            z={}
            for i,co in enumerate((-1,3,-3,1)):
                e=list(u); e[a_]+=i; z[idx[tuple(e)]]=co%3
            z={j:v for j,v in z.items() if v}
            c=loese(R,z,3)
            if c is not None: gef=(u,c,tag); break
        if gef: break
    if gef is None: sys.exit('(b) keine Identitaet bis Grad DMAX gefunden')
    u,c,tag=gef
    cert['b']['xyz'[a_]]={'monom':list(u),'terme':[[list(gens[tag[i][0]][0]),list(gens[tag[i][0]][1]),list(tag[i][1]),int(v)] for i,v in sorted(c.items())]}
    print('(b)','xyz'[a_],'Grad',D,'Monom',u,'Terme',len(c),flush=True)
json.dump(cert,open(sys.argv[2],'w'))
