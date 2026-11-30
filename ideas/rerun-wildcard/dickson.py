# W1(c): local sign p -> sgn(x -> f(x) on F_p) for permutation families; is it +/- a Dirichlet character?
from sympy import primerange
from math import gcd
def sgn(perm):
    n=len(perm); seen=[0]*n; s=1
    for i in range(n):
        if not seen[i]:
            j=i;L=0
            while not seen[j]: seen[j]=1; j=perm[j]; L+=1
            if L%2==0: s=-s
    return s
def dickson(k,a,p):
    # D_k(x,a) via recurrence D_n = x D_{n-1} - a D_{n-2}, D_0=2, D_1=x ; evaluate at all x
    out=[]
    for x in range(p):
        d0,d1=2%p,x%p
        for _ in range(k-1): d0,d1=d1,(x*d1-a*d0)%p
        out.append(d1 if k>=1 else d0)
    return out
def char_test(f, Ms):
    # f: dict p->+-1. find smallest M where f depends only on p mod M and is (+/-)character on residues
    for M in Ms:
        tab={}
        ok=True
        for p,v in f.items():
            if M%p==0: continue
            r=p%M
            if tab.setdefault(r,v)!=v: ok=False;break
        if not ok: continue
        # check +-character: g(r)=eps*tab[r] multiplicative on residues present
        for eps in (1,-1):
            g={r:eps*v for r,v in tab.items()}
            good=all(g.get((r1*r2)%M, g[r1]*g[r2])==g[r1]*g[r2] for r1 in g for r2 in g)
            if good: return M, ("character" if eps==1 else "MINUS character (mu-type)")
        return M, "periodic, not +-character"
    return None, "not periodic for tested M"
Ms=[4,8,12,16,24,40,48,60,80,120,168,240,336,420,840,1680]
P=[p for p in primerange(5,1500)]
fams={}
for k in (3,7,11):
    fams[f"x^{k}"]={p:sgn([pow(x,k,p) for x in range(p)]) for p in P if gcd(k,p-1)==1}
for k in (5,7,11,13):
    fams[f"Dickson D_{k}(x,1)"]={p:sgn(dickson(k,1,p)) for p in P if gcd(k,p*p-1)==1}
for name,f in fams.items():
    print(f"{name:22s} primes={len(f):4d} ->", char_test(f,Ms))
