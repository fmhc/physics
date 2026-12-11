# Explizite Elemente delta_a fuer jedes L (auch 3 teilt L nicht): Summe ueber i von (t_i - t_i'),
# t_i = {p_i, p_i+2e_b, q_i}, t_i' = {p_i, p_i+2e_b, q_i+2e_a}, p_i = 2i e_a, q_i = p_i - e_a + e_b + e_c, b = a+1, c = a+2 (zyklisch).
# Geprueft: M delta = 0, Summe der Koeffizienten 0, w_a(delta_b) = 2 delta_ab mod 3.   Aufruf: windung_delta.py 4,5,7
import sys, numpy as np, windungen_lib as W
for L in [int(a) for a in sys.argv[1].split(',')]:
    N,F,sites,tris,M,w=W.aufbau_klein(L); m=2*L
    sid={s:n for n,s in enumerate(sites)}; tid={t:n for n,t in enumerate(tris)}
    P=np.zeros((3,3),dtype=np.int64); ok=True
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3; d=np.zeros(F,dtype=np.int64)
        for i in range(L):
            p=[0,0,0]; p[a]=2*i; p2=list(p); p2[b]=2
            q=list(p); q[a]-=1; q[b]+=1; q[c]+=1; q2=list(q); q2[a]+=2
            f=lambda v:sid[tuple(x%m for x in v)]
            d[tid[frozenset((f(p),f(p2),f(q)))]]+=1; d[tid[frozenset((f(p),f(p2),f(q2)))]]-=1
        ok&=(not (M@d).any()) and d.sum()==0
        P[:,a]=(w@d)%3
    print(f"L={L}: M*delta=0 und Summe 0: {ok}; Matrix w_a(delta_b) mod 3 = {P.tolist()}",flush=True)
