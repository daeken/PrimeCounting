from sympy import isprime, factorint
from fractions import Fraction
from math import isqrt

def saw(x):
    f = x % 1
    return Fraction(0) if f==0 else f - Fraction(1,2)

def dedekind(h,k):   # s(h,k): loops k times -> keep k (the modulus) SMALL
    k=int(k); h=int(h)%k
    return sum((saw(Fraction(i,k))*saw(Fraction(h*i,k)) for i in range(1,k)), Fraction(0))

print("=== C3: Dedekind reciprocity  s(a,N) = [-1/4 + (a/N+N/a+1/aN)/12] - s(N,a) ===")
print("  (verified on small N where s(a,N) is directly computable; the point is s(a,N) itself is expensive")
print("   because its modulus is the large N, and reciprocity trades it for s(N,a) = fn(N mod a) + magnitude)")
a=7
for N in [101*103, 211*223, 3*5*7*11]:
    lhs = dedekind(a,N)+dedekind(N,a)
    rhs = Fraction(-1,4)+Fraction(1,12)*(Fraction(a,N)+Fraction(N,a)+Fraction(1,a*N))
    print(f"   N={N:>6} (N mod a={N%a}): reciprocity exact: {lhs==rhs}")
a=12; base=1000003*1000033   # large N, but modulus a=12 is small -> cheap
vals=[dedekind(N,a) for N in (base, base+a, base+2*a)]
print(f"  s(N,a) with a={a} for N, N+a, N+2a (same N mod a={base%a}): all equal = {len(set(vals))==1}")
print("  VERDICT C3: s(a,N) = explicit magnitude(a,N) + s(N,a)=fn(N mod a). Hatch 2 + slice(v). DEAD.")

print()
print("=== C2: CF period of sqrt(N) (full period, small N) ===")
def cf_period(N, cap=300000):
    a0=isqrt(N)
    if a0*a0==N: return a0,0
    m,d,a=0,1,a0; n=0
    while a!=2*a0:
        m=d*a-m; d=(N-m*m)//d; a=(a0+m)//d; n+=1
        if n>cap: return a0,-1
    return a0,n
for N in [101*103, 9973*9941, 2*3*5*7*11*13, 99991*99989]:
    if isprime(N): continue
    a0,L=cf_period(N)
    print(f"   N={N:>12} bits={N.bit_length():>2} omega={len(factorint(N))} floor(sqrtN)={a0} period={L if L>=0 else '>cap'}")
print("  VERDICT C2: period ~ O(sqrt(N)) = exponential in log N; first poly(logN) partial quotients = fn(real sqrt N)=magnitude;")
print("  regulator R only subexp/GRH; negative-Pell/genus solvability = classgroup 2-rank (closed). No poly non-mag/non-cong piece.")
