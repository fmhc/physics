# Unabhaengige Probe der Zertifikate fuer (S4) durch Ausmultiplizieren mit ganzen Zahlen. Aufruf: pruefe_zertifikat.py P.pkl zertifikat.json
# Liest nur die Matrix P und das Zertifikat; eigene Polynomarithmetik (Listen von Termen), eigene Determinante (Leibniz-Formel).
import pickle, sys, json, itertools
def norm(t):
    d={}
    for m,c in t: d[m]=d.get(m,0)+c
    return sorted((m,c) for m,c in d.items() if c)
def mal(a,b): return norm([((m[0]+n[0],m[1]+n[1],m[2]+n[2]),c*d) for m,c in a for n,d in b])
def vorz(p): return (-1)**sum(1 for i in range(3) for j in range(i) if p[j]>p[i])
cols,U=pickle.load(open(sys.argv[1],'rb')); pos={c:i for i,c in enumerate(cols)}
P=[]
for u in U:
    r=[[] for _ in range(5)]
    for c,p in u: r[pos[c]]=norm([(tuple(k),int(v)) for k,v in p])
    P.append(r)
def minor(R,C):
    s=[]
    for p in itertools.permutations(range(3)):
        s+=[(m,vorz(p)*c) for m,c in mal(mal(P[R[0]][C[p[0]]],P[R[1]][C[p[1]]]),P[R[2]][C[p[2]]])]
    return norm(s)
def summe(terme):
    s=[]
    for R,C,sh,c in terme:
        d=minor(R,C); mn=tuple(min(m[i] for m,_ in d) for i in range(3))
        s+=[((m[0]-mn[0]+sh[0],m[1]-mn[1]+sh[1],m[2]-mn[2]+sh[2]),c*co) for m,co in d]
    return norm(s)
Z=json.load(open(sys.argv[2])); ok=True
a=Z['a']; s=summe(a['terme']); gut=(a['nenner']==27 and s==[(tuple(a['monom']),27)]); ok&=gut   # Ziel 27 fest (Review 20.12.)
print(f"(a) Summe von {len(a['terme'])} Termen = {a['nenner']} * t^{tuple(a['monom'])}: {gut}")
for n,ax in enumerate('xyz'):
    b=Z['b'][ax]; s=norm([(m,c%3) for m,c in summe(b['terme'])]); u=tuple(b['monom'])
    v=list(u); v[n]+=3; soll=norm([(u,2),(tuple(v),1)])   # t^u (t_a^3 - 1) = t^u (t_a - 1)^3 modulo 3
    gut=(s==soll); ok&=gut
    print(f"(b) {ax}: Summe von {len(b['terme'])} Termen = t^{u} * ({ax}-1)^3 modulo 3: {gut}")
print('alle Zertifikate gueltig:',ok)
raise SystemExit(0 if ok else 1)
