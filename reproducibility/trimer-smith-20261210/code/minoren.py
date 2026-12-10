import pickle, sys, itertools
from sympy import symbols, Poly, ZZ, factor_list, Matrix
x,y,z=symbols('x y z')
cols,U=pickle.load(open(sys.argv[1],'rb'))
ci={c:i for i,c in enumerate(cols)}
rows=[]
for u in U:
    r=[Poly(0,x,y,z,domain=ZZ)]*5
    for c,p in u: r[ci[c]]=Poly({k:v for k,v in p},x,y,z,domain=ZZ)
    rows.append(r)
deg=[max(e.total_degree() for e in r) for r in rows]
nt=[sum(len(e.terms()) for e in r) for r in rows]
order=sorted(range(len(rows)),key=lambda i:(deg[i],nt[i]))
print('Grade',sorted(deg)); print('niedrigste',order[:10],[deg[i] for i in order[:10]],[nt[i] for i in order[:10]])
def det3(R,C):
    a=[[rows[i][j] for j in C] for i in R]
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
sel=order[:6]; seen={}
for R in itertools.combinations(sel,3):
    for C in itertools.combinations(range(5),3):
        d=det3(R,C)
        if d.is_zero: continue
        c,fs=factor_list(d.as_expr())
        key=tuple(sorted((str(f),e) for f,e in fs if f not in (x,y,z)))
        seen.setdefault(key,[]).append((R,C,c))
print('verschiedene Minoren (bis auf Monom/Konstante):',len(seen))
for k,v in sorted(seen.items(),key=lambda kv:sum(len(s) for s,_ in kv[0]))[:25]:
    print(len(v),'x  konst',sorted({abs(t[2]) for t in v}),' Faktoren:',[(s if len(s)<90 else s[:90]+'...',e) for s,e in k])
pickle.dump(rows,open(sys.argv[2],'wb'))
