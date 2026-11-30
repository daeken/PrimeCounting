# Check: for odd squarefree N and k with gcd(k, lambda(N)) = 1,
# sign of x -> x^k mod N on Z/N  ==  (-1)^{#p|N: p=1 mod 4} if k=3 mod 4, else +1
# hence for k=3 mod 4: sign * (-1/N) == mu(N).
from sympy import factorint, jacobi_symbol, isprime, nextprime
from math import gcd
def perm_sign(perm):
    n=len(perm); seen=[False]*n; s=1
    for i in range(n):
        if not seen[i]:
            j=i; L=0
            while not seen[j]:
                seen[j]=True; j=perm[j]; L+=1
            if L%2==0: s=-s
    return s
bad=0; tested=0
for N in range(3,3000,2):
    f=factorint(N)
    if any(e>1 for e in f.values()): continue
    lam=1
    for p in f: lam=lam*(p-1)//gcd(lam,p-1)
    for k in (3,5,7,11,13,nextprime(N)):
        if gcd(k,lam)!=1: continue
        perm=[pow(x,k,N) for x in range(N)]
        if len(set(perm))!=N: bad+=1; continue
        s=perm_sign(perm)
        w1=sum(1 for p in f if p%4==1)
        pred = (-1)**w1 if k%4==3 else 1
        mu=(-1)**len(f)
        tested+=1
        if s!=pred: bad+=1; print("MISMATCH",N,k,s,pred)
        if k%4==3 and s*jacobi_symbol(-1,N)!=mu: bad+=1; print("MU MISMATCH",N,k)
print("tested",tested,"bad",bad)
