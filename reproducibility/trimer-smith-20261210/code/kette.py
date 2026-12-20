# Durchgehende Probe vom Symbol S bis zu den Eingaben (S1), (S3), (S4) von prop:smithall, mit eigener Arithmetik.
# Aufruf: kette.py S.json elim.json zertifikat.json
#   S.json: Symbol (90 Zeilen, je Liste von [Klasse, j, Dreieckstyp, [ux,uy,uz], Vorzeichen]);
#   elim.json: von elim.py (3. Argument) geschrieben; benutzt werden NUR die 19 Pivotentscheidungen [Zeile von S, Spalte]
#              und, zum Vergleich, die dort abgelegte Matrix P;  zertifikat.json: von zertifikat.py.
# Polynome: sortierte Listen von (Exponententripel, Koeffizient). Keine Bibliothek ausser json/itertools.
import json, sys, itertools
def norm(t):
    d={}
    for m,c in t: d[m]=d.get(m,0)+c
    return sorted((m,c) for m,c in d.items() if c)
def mal(a,b): return norm([((m[0]+n[0],m[1]+n[1],m[2]+n[2]),c*d) for m,c in a for n,d in b])
def plus(a,b,s=1): return norm(a+[(m,s*c) for m,c in b])
ok=True
def fordere(b,text='ungueltige Eingabe'):
    if not b: raise SystemExit('ABBRUCH: '+text)   # statt assert, wirkt auch unter python -O
def melde(text,gut):
    global ok; ok&=bool(gut); print(('  ok   ' if gut else '  FEHLER ')+text,flush=True)
# --- 1. Symbol lesen
D=json.load(open(sys.argv[1])); E=json.load(open(sys.argv[2])); Z=json.load(open(sys.argv[3]))
S=[]
for zeile in D:
    r={}
    for kl,j,typ,u,sg in zeile:
        fordere(type(typ) is int and 0<=typ<24 and type(sg) is int and sg in (1,-1) and len(u)==3 and all(type(x) is int for x in u),'Symbolzeile')
        r[typ]=plus(r.get(typ,[]),[(tuple(u),sg)])
    S.append({c:p for c,p in r.items() if p})
melde(f'Symbol: {len(S)} Zeilen, 24 Spalten',len(S)==90)
# --- 2. Pivots nachspielen: r' = r - r_c * u^{-1} * (Pivotzeile), u = +-t^m Einheit
lebend={i:dict(r) for i,r in enumerate(S)}; spalten=set(range(24)); einheiten=True
for zi,c in E['pivots']:
    fordere(type(zi) is int and type(c) is int and zi in lebend and c in spalten,'Pivot')
    pz=lebend.pop(zi); u=pz.get(c,[])
    if not (len(u)==1 and abs(u[0][1])==1): einheiten=False; break
    (m,e),=u; uinv=[((-m[0],-m[1],-m[2]),e)]
    for i in list(lebend):
        r=lebend[i]
        if c in r:
            f=mal(r.pop(c),uinv)
            for c2,p2 in pz.items():
                if c2==c: continue
                q=plus(r.get(c2,[]),mal(f,p2),-1)
                if q: r[c2]=q
                else: r.pop(c2,None)
        if not r: del lebend[i]
    spalten.discard(c)
melde(f'{len(E["pivots"])} Pivots, jeder eine Einheit +-t^m in der aktuellen Matrix',einheiten and len(E['pivots'])==19)
rest=sorted(spalten); melde(f'Restspalten {rest}',rest==[6,8,13,16,23])
def normzeile(r):
    ks=[m for p in r.values() for m,_ in p]; mn=tuple(min(k[i] for k in ks) for i in range(3))
    q=tuple(sorted((c,tuple(((m[0]-mn[0],m[1]-mn[1],m[2]-mn[2]),v) for m,v in p)) for c,p in r.items()))
    neg=tuple((c,tuple((m,-v) for m,v in p)) for c,p in q)
    return min(q,neg)
U=sorted({normzeile(r) for r in lebend.values()})
Pdatei=sorted(tuple(sorted((c,tuple((tuple(k),v) for k,v in sorted((tuple(k),v) for k,v in p))) for c,p in u)) for u in E['P'])
melde(f'Restmatrix P: {len(U)} verschiedene Zeilen x {len(rest)} Spalten; stimmt Zeile fuer Zeile mit der Matrix aus elim.py ueberein',len(U)==43 and U==Pdatei and E['spalten']==rest)
pos={c:i for i,c in enumerate(rest)}
P=[]
for u in U:
    r=[[] for _ in rest]
    for c,p in u: r[pos[c]]=list(p)
    P.append(r)
# --- 3. (S1): P Q = 0
X,Y,Zv=(1,0,0),(0,1,0),(0,0,1); o=(0,0,0)
Q=[[norm(a),norm(b)] for a,b in [ [[(o,1),(X,1)], [(X,-1)]],
    [[(o,1),(X,1)], [(Zv,1),(o,-1),(X,-1)]],
    [[((1,1,1),1)], [((0,1,1),1),((0,1,2),1),((1,1,1),-1)]],
    [[(X,1),((1,0,1),1)], [((0,1,1),1),(X,-1),((1,0,1),-1)]],
    [[((1,1,1),1)], [((0,1,1),1)]] ]]
# --- 3a. Geometrie (ergaenzt nach Review-Runde 2): Dreieckstypen und Platzsymbole aus der Gitterdefinition, S*Phi = 0, Q = Platzsymbole
#     Plaetze: ganzzahlige Tripel gleicher Paritaet (A gerade, B ungerade). Dreieck: Achsenkante p, p+2e_a und ein gemeinsamer naechster Nachbar.
#     Typen: Dreiecke, deren lexikographisch kleinste Ecke (0,0,0) oder (1,1,1) ist, lexikographisch sortiert (Nummerierung der Symboldatei).
NNb=list(itertools.product((1,-1),repeat=3)); ver=lambda p,d:(p[0]+d[0],p[1]+d[1],p[2]+d[2])
dreiecke=set()
for p0 in itertools.product(range(-4,6),repeat=3):
    if len({c%2 for c in p0})!=1: continue
    for ax in range(3):
        e=[0,0,0]; e[ax]=2; p2=ver(p0,e)
        for q in {ver(p0,d) for d in NNb}&{ver(p2,d) for d in NNb}: dreiecke.add(tuple(sorted((p0,p2,q))))
typen=sorted(d for d in dreiecke if d[0] in ((0,0,0),(1,1,1)))
zelle=lambda s:tuple((v-(s[0]%2))//2 for v in s)            # Platz -> Zellverschiebung (Exponent)
mA=[norm([(zelle(s),1) for s in d if s[0]%2==0]) for d in typen]; mB=[norm([(zelle(s),1) for s in d if s[0]%2==1]) for d in typen]
melde(f'Geometrie: {len(typen)} Dreieckstypen, jeder mit drei Plaetzen',len(typen)==24 and all(len(mA[i])+len(mB[i])==3 for i in range(len(typen))))
sphi=all(not norm([tm for c,pp in r.items() for tm in mal(pp,m[c])]) for r in S for m in (mA,mB))
melde('Geometrie: S*Phi = 0 (jede der 90 Symbolzeilen hat Platzinhalt null auf A und auf B)',sphi)
geoQ=all(Q[i][0]==mA[c] and Q[i][1]==plus(mal([((0,1,1),1)],mB[c]),mA[c],-1) for i,c in enumerate(rest))
melde('(S1) Q ist das Platzsymbol der fuenf Resttypen: q1 = m_A, q2 = yz*m_B - m_A',geoQ)
pq=all(not norm([t for j in range(5) for t in mal(r[j],Q[j][s])]) for r in P for s in range(2))
melde('(S1) P*Q = 0 fuer alle 43 Zeilen und beide Spalten von Q',pq)
# --- 4. (S3): Eintraege in m, Rang des Bildes in m R^5 / m^2 R^5 ueber F_3
def koord(f):
    w=sum(c for _,c in f)
    if w%3: return None
    return [(w//3)%3]+[sum(c*m[a] for m,c in f)%3 for a in range(3)]
A=[]; inm=True
for r in P:
    v=[]
    for f in r:
        k=koord(f)
        if k is None: inm=False; k=[0,0,0,0]
        v+=k
    A.append(v)
def rang3(A):
    A=[list(r) for r in A]; rg=0
    for c in range(len(A[0])):
        z=next((i for i in range(rg,len(A)) if A[i][c]%3),None)
        if z is None: continue
        A[rg],A[z]=A[z],A[rg]; inv=A[rg][c]%3   # 1 oder 2, jeweils selbstinvers
        A[rg]=[(x*inv)%3 for x in A[rg]]
        for i in range(len(A)):
            if i!=rg and A[i][c]%3: f=A[i][c]; A[i]=[(x-f*y)%3 for x,y in zip(A[i],A[rg])]
        rg+=1
    return rg
melde('(S3) alle Eintraege von P liegen in m = (3, x-1, y-1, z-1)',inm)
rg=rang3(A); melde(f'(S3) Rang des Bildes in m R^5/m^2 R^5 (43 x 20 ueber F_3) = {rg}',rg==6)
# --- 5. (S4): Zertifikate ausmultiplizieren
def vorz(p): return (-1)**sum(1 for i in range(3) for j in range(i) if p[j]>p[i])
def minor(R,C):
    s=[]
    for p in itertools.permutations(range(3)):
        s+=[(m,vorz(p)*c) for m,c in mal(mal(P[R[0]][C[p[0]]],P[R[1]][C[p[1]]]),P[R[2]][C[p[2]]])]
    return norm(s)
def summe(terme):
    s=[]
    for R,C,sh,c in terme:
        fordere(len(R)==len(C)==len(sh)==3 and all(type(x) is int for x in R+C+sh+[c]) and len(set(R))==3 and len(set(C))==3 and all(0<=x<len(P) for x in R) and all(0<=x<5 for x in C),'Zertifikatsterm')
        d=minor(R,C)
        if not d: continue
        mn=tuple(min(m[i] for m,_ in d) for i in range(3))
        s+=[((m[0]-mn[0]+sh[0],m[1]-mn[1]+sh[1],m[2]-mn[2]+sh[2]),c*co) for m,co in d]
    return norm(s)
ganz=lambda v:type(v) is int
a=Z['a']; u=tuple(a['monom']); fordere(ganz(a['nenner']) and len(u)==3 and all(map(ganz,u)),'Zertifikat a')
melde(f"(S4a) Summe von {len(a['terme'])} ganzzahligen Vielfachen von 3x3-Minoren = 27 * t^{u}",a['nenner']==27 and summe(a['terme'])==[(u,27)])
for n,ax in enumerate('xyz'):
    b=Z['b'][ax]; u=tuple(b['monom']); fordere(len(u)==3 and all(map(ganz,u)),'Zertifikat b'); v=list(u); v[n]+=3
    s=norm([(m,c%3) for m,c in summe(b['terme'])])
    melde(f"(S4b) {ax}: Summe von {len(b['terme'])} Termen = t^{u} * ({ax}^3 - 1) = t^{u} * ({ax}-1)^3 modulo 3",s==norm([(u,2),(tuple(v),1)]))
# --- 6. Hinweis aus dem Review (agy, 20.12.2026): die Zertifikate benutzen nur wenige Zeilen von P; haben diese schon Rang 6?
rg6=None
benutzt=sorted({r for R,_,_,_ in a['terme'] for r in R}|{r for ax in 'xyz' for R,_,_,_ in Z['b'][ax]['terme'] for r in R})
rg6=rang3([A[i] for i in benutzt]) if benutzt else 0
print(f'  info von den Zertifikaten benutzte Zeilen von P: {benutzt}; Rang ihres Bildes in m R^5/m^2 R^5: {rg6}',flush=True)
print('Kette Geometrie -> S*Phi = 0 -> P -> (S1) mit Platzsymbolen, (S3), (S4) vollstaendig gueltig:',ok)
raise SystemExit(0 if ok else 1)
