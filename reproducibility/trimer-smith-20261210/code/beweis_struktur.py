# Prueft exakt: (a) P*Q = 0, (b) die 2x2-Minoren von Q erzeugen m = (3,x-1,y-1,z-1) (ueber explizite Identitaeten),
# (d) modulo 3 liegen Potenzen von (x-1),(y-1),(z-1) im Ideal der 3x3-Minoren von P (Macaulay-Matrix ueber F_3).
# Aufruf: beweis_struktur.py P.pkl NSEL DMAX
import pickle, sys, itertools, numpy as np
from sympy import symbols, Poly, ZZ, expand
x,y,z=symbols('x y z')
cols,U=pickle.load(open(sys.argv[1],'rb')); NSEL=int(sys.argv[2]); DMAX=int(sys.argv[3])
ci={c:i for i,c in enumerate(cols)}
rows=[]
for u in U:
    r=[Poly(0,x,y,z,domain=ZZ)]*5
    for c,p in u: r[ci[c]]=Poly({k:v for k,v in p},x,y,z,domain=ZZ)
    rows.append(r)
q1=[1+x, 1+x, x*y*z, x*(1+z), x*y*z]
q2=[-x, z-1-x, y*z*(1+z-x), y*z-x-x*z, y*z]
Q=[[Poly(a,x,y,z,domain=ZZ),Poly(b,x,y,z,domain=ZZ)] for a,b in zip(q1,q2)]
print('(a) P*Q = 0:',all(sum((r[j]*Q[j][c] for j in range(5)),Poly(0,x,y,z,domain=ZZ)).is_zero for r in rows for c in (0,1)))
print('    Q(1,1,1) =',[[int(e.eval({x:1,y:1,z:1})) for e in r] for r in Q])
def mn(i,j): return (Q[i][0]*Q[j][1]-Q[i][1]*Q[j][0]).as_expr()
m12,m35,m15,m25,m45=mn(0,1),mn(2,4),mn(0,4),mn(1,4),mn(3,4)
print('(b) m12 =',m12.factor(),'| m35 =',m35.factor(),'| m15 =',m15.factor(),'| m25 =',m25.factor(),'| m45 =',m45.factor())
a=x-z; b=1+x+x**2; c=1+2*x+x**2-x*z; d=1+z-y*z+x+x*z   # = m35/(x y^2 z^2), m15/(yz), m25/(yz), m45/(xyz)
print('    Kofaktoren stimmen:',expand(m35-x*y**2*z**2*a)==0,expand(m15-y*z*b)==0,expand(m25-y*z*c)==0,expand(m45-x*y*z*d)==0)
e=c-x*a                      # = 1+2x
drei=4*b-e*e                 # = 3
zwei=drei-e                  # = 2(1-x)
xm1=(x-1)*drei+zwei          # = x-1
print('    1+2x:',expand(e-(1+2*x))==0,'| 3 im Ideal:',expand(drei)==3,'| x-1 im Ideal:',expand(xm1-(x-1))==0)
zm1=expand((x-1)-a)          # z-1
ym1=expand(d-(1+z-y*z+x+x*z))  # 0; d bei x=z=1: 4-y
print('    z-1 = (x-1)-(x-z):',zm1,'| d - (4-y) liegt in (x-1,z-1):',expand(d.subs({x:1,z:1})-(4-y))==0,'| y-1 = 3-(4-y)')
print('    alle 2x2-Minoren bei (1,1,1) durch 3 teilbar:',all(int(Poly(mn(i,j),x,y,z).eval({x:1,y:1,z:1}))%3==0 for i in range(5) for j in range(i+1,5)))
# (d)
deg=[max(e_.total_degree() for e_ in r) for r in rows]; nt=[sum(len(e_.terms()) for e_ in r) for r in rows]
order=sorted(range(len(rows)),key=lambda i:(deg[i],nt[i]))
def det3(R,C):
    A=[[rows[i][j] for j in C] for i in R]
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
gens={}
for R in itertools.combinations(order[:NSEL],3):
    for C in itertools.combinations(range(5),3):
        dd=det3(R,C)
        t=[(m,int(co)%3) for m,co in dd.terms() if int(co)%3]
        if not t: continue
        mi=tuple(min(m[i] for m,_ in t) for i in range(3))
        key=tuple(sorted(((m[0]-mi[0],m[1]-mi[1],m[2]-mi[2]),co) for m,co in t))
        gens[min(key,tuple((m,(-co)%3) for m,co in key))]=1
gens=sorted(gens,key=lambda g:max(sum(m) for m,_ in g))
print('(d) Erzeuger mod 3:',len(gens),'Grade',sorted({max(sum(m) for m,_ in g) for g in gens}),flush=True)
def rref(M):
    M=M%3; r=0; piv=[]
    for c in range(M.shape[1]):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        i=r+nz[0]; M[[r,i]]=M[[i,r]]
        if M[r,c]==2: M[r]=(M[r]*2)%3
        o=np.nonzero(M[:,c])[0]; o=o[o!=r]
        if len(o): M[o]=(M[o]-np.outer(M[o,c],M[r]))%3
        piv.append(c); r+=1
        if r==M.shape[0]: break
    return M[:r],piv
def reduziert(v,E,piv):
    v=v%3
    for i,c in enumerate(piv):
        if v[c]: v=(v-v[c]*E[i])%3
    return not v.any()
from math import comb
done={}   # Achse -> kleinster gefundener Exponent (Korrektur 2026-12-11 nach Gegenlesung: vorher Menge von Paaren)
for D in range(3,DMAX+1):
    mons=[m for m in itertools.product(range(D+1),repeat=3) if sum(m)<=D]; idx={m:i for i,m in enumerate(mons)}
    R=[]
    for g in gens:
        dg=max(sum(m) for m,_ in g)
        for s in mons:
            if sum(s)+dg<=D:
                v=np.zeros(len(mons),dtype=np.int64)
                for m,co in g: v[idx[(m[0]+s[0],m[1]+s[1],m[2]+s[2])]]=co
                R.append(v)
    E,piv=rref(np.stack(R))
    for a_ in range(3):
        for k in range(1,D+1):
            if a_ in done: break
            v=np.zeros(len(mons),dtype=np.int64)
            for i in range(k+1):
                e_=[0,0,0]; e_[a_]=i; v[idx[tuple(e_)]]=comb(k,i)*(-1)**(k-i)
            if reduziert(v,E,piv):
                print(f'    Grad {D}: ({"xyz"[a_]}-1)^{k} liegt modulo 3 im Ideal',flush=True); done[a_]=k; break
    print('    D',D,'Rang',len(piv),'von',len(mons),flush=True)
    if len(done)==3: break
print('    Ergebnis (d):',{'xyz'[a_]:k for a_,k in sorted(done.items())},'-> alle drei Achsen gefunden, Nullstellenmenge modulo 3 ist nur (1,1,1):',set(done)=={0,1,2})
