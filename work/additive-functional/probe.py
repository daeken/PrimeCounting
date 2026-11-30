"""
Round-9 constructive probe: additive-in-primes functionals F(N)=sum_{p|N} g(p).
Three diagnostics:
  A. Arithmetic-derivative LEAKAGE: for squarefree semiprime N=pq, N' = p+q,
     so a poly algorithm for N' (weight g(p)=1/p) factors N. General g: when does
     the additive weight leak the primes?
  B. The homomorphism dichotomy, made numeric: the only completely-additive
     function that is a *function of the real value* log N is c*log N (weight log p);
     constant weight g(p)=1 is Omega and is NOT a continuous function of log N.
  C. k-regular / finite-state placement of omega, Omega: k-kernel rank growth.
"""
import sympy, itertools, numpy as np
from sympy import primerange, factorint, primepi, isprime

# ---------- A. arithmetic derivative leakage ----------
def arith_deriv(n):
    # N' = N * sum_{p^a || N} a/p   (Leibniz / completely-additive log-derivative *N)
    f = factorint(n)
    from fractions import Fraction
    s = sum(Fraction(a, p) for p, a in f.items())
    val = Fraction(n) * s
    assert val.denominator == 1
    return int(val)

print("=== A. Arithmetic derivative: N' = p+q for squarefree semiprimes ===")
ps = list(primerange(100, 400))
ok = True
for p, q in itertools.islice(itertools.combinations(ps, 2), 12):
    N = p*q
    d = arith_deriv(N)
    flag = "" if d == p+q else "  <-- MISMATCH"
    if d != p+q: ok=False
    print(f"  N={N}=({p},{q})  N'={d}   p+q={p+q}{flag}")
print(f"  --> N'=p+q holds for all tested squarefree semiprimes: {ok}")
print("      Hence (N, N') -> {p,q} by x^2-(N')x+N=0.  Computing N' <=> FACTOR for semiprimes.\n")

# general g: F_g(N)=sum_{p|N} g(p). For N=pq, F_g = g(p)+g(q).
# Leaks {p,q} iff g is efficiently invertible on the two unknowns given also N=pq.
# g(p)=1/p  -> g(p)+g(q)=(p+q)/pq -> p+q (leak). g(p)=log p -> log N (collapses, NO leak, but =magnitude).
# g(p)=1 (const) -> 2 (= omega, our target; carries NO info beyond the count -> cannot leak, but also unknown how to compute).
print("=== A2. weight -> does F_g(pq) leak the factorization? ===")
for name, g, inv in [
    ("g(p)=1/p      ", lambda p: 1.0/p, "p+q (leak: quadratic)"),
    ("g(p)=p        ", lambda p: float(p), "p+q (leak: quadratic)"),
    ("g(p)=log p    ", lambda p: np.log(p), "log(pq)=log N (NO leak; = magnitude, omega-blind)"),
    ("g(p)=1 (const)", lambda p: 1.0, "2 = omega (NO leak; IS the target, but no computation known)"),
]:
    print(f"  {name}: F_g(pq)=g(p)+g(q)  ->  recovers {inv}")
print()
