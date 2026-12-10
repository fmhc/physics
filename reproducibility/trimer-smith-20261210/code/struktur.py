# Struktur des Restmoduls M = R^5 / Zeilenraum(P) am Punkt m = (3, x-1, y-1, z-1).
# Aufruf: struktur.py P.pkl S.json
# Teil 1: Bild der Zeilen von P in m R^5 / m^2 R^5 (F_3-Raum der Dimension 4*5 = 20).
# Teil 3: translationsinvariante Gewichte: Kern von S(1,1,1) modulo 3 und ueber Q.
import pickle, sys, json
from fractions import Fraction
cols,U=pickle.load(open(sys.argv[1],'rb'))
ci={c:i for i,c in enumerate(cols)}
def rank_mod(rows,p):
    rows=[[a%p for a in r] for r in rows]; rk=0; n=len(rows[0]) if rows else 0; piv=[]
    for c in range(n):
        s=next((i for i in range(rk,len(rows)) if rows[i][c]),None)
        if s is None: continue
        rows[rk],rows[s]=rows[s],rows[rk]; inv=pow(rows[rk][c],-1,p)
        rows[rk]=[a*inv%p for a in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[rk])]
        piv.append(c); rk+=1
    return rk,rows[:rk],piv
vecs=[]; ok=True
for u in U:
    v=[0]*20
    for c,p in u:
        j=ci[c]; val=sum(co for k,co in p)
        if val%3: ok=False
        v[4*j]=(val//3)%3
        for a in range(3): v[4*j+1+a]=sum(co*k[a] for k,co in p)%3
    vecs.append(v)
print('Zeilen',len(U),'| alle Eintraege bei (1,1,1) durch 3 teilbar:',ok)
rk,basis,_=rank_mod(vecs,3)
print('Rang des Bildes W in m R^5/m^2 R^5 (dim 20):',rk)
# Kontraktionen: W in V (x) k^5, V = m/m^2 (dim 4). U_ = Spann aller Kontraktionen mit V*.
con=[[b[4*j+a] for j in range(5)] for b in basis for a in range(4)]
rU,bU,pU=rank_mod(con,3)
print('Dimension des Kontraktionsraums U in k^5:',rU,'| W = V(x)U genau dann, wenn Rang W = 4*dim U:',rk==4*rU)
print('Basis von U (Spalten in Reihenfolge der Resttypen',cols,'):',bU)
# Teil 3
D=json.load(open(sys.argv[2]))
S1=[]
for row in D:
    r=[0]*24
    for e in row: r[e[2]]+=e[4]
    S1.append(r)
r3,_,_=rank_mod(S1,3)
# Rang ueber Q ueber grosse Primzahl und exakt
def rank_q(rows):
    rows=[[Fraction(a) for a in r] for r in rows]; rk=0
    for c in range(len(rows[0])):
        s=next((i for i in range(rk,len(rows)) if rows[i][c]),None)
        if s is None: continue
        rows[rk],rows[s]=rows[s],rows[rk]
        for i in range(rk+1,len(rows)):
            if rows[i][c]:
                f=rows[i][c]/rows[rk][c]; rows[i]=[a-f*b for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk
rq=rank_q(S1)
print('S(1,1,1): Rang ueber Q',rq,'-> ganzzahlige invariante Gewichte: Dimension',24-rq)
print('S(1,1,1): Rang mod 3',r3,'-> Gewichte mod 3: Dimension',24-r3,'| Ueberschuss',(24-r3)-(24-rq))
for q in (2,5,7): print('  Rang mod',q,rank_mod(S1,q)[0])
