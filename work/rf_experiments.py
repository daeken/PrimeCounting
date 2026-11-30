"""
Numerical experiments for the Ramanujan-Fourier / autocorrelation ideas (#2, #12)
for computing omega(N) = number of distinct prime factors.
"""
import numpy as np
from sympy import primerange, factorint, mobius, totient, gcd
from math import log

# ---------- basic arithmetic ----------
def omega(n):
    return len(factorint(n))

def Omega(n):
    return sum(factorint(n).values())

def ramanujan_sum(q, n):
    # c_q(n) = sum_{d | gcd(q,n)} d * mu(q/d)
    g = int(gcd(q, n))
    s = 0
    for d in range(1, g + 1):
        if g % d == 0:
            s += d * mobius(q // d)
    return s

# ---------- sanity: exact identities ----------
print("=== Identity checks ===")
# [d|n] = (1/d) sum_{q|d} c_q(n)
ok = True
for d in range(1, 30):
    for n in range(1, 200):
        divs = [q for q in range(1, d+1) if d % q == 0]
        lhs = 1 if n % d == 0 else 0
        rhs = sum(ramanujan_sum(q, n) for q in divs) / d
        if abs(lhs - rhs) > 1e-9:
            ok = False
print("[d|n] = (1/d) sum_{q|d} c_q(n):", "OK" if ok else "FAIL")

# omega(n) = sum_p (1/p)(1 + c_p(n))  truncated to primes <= P captures only small-prime factors
def omega_rf_truncated(n, P):
    s = 0.0
    for p in primerange(2, P + 1):
        s += (1.0 / p) * (1 + ramanujan_sum(p, n))
    return s

print("\n=== Exact RF structure of omega: a_q = (1/q)*[q prime] ===")
# For p prime: c_p(n) = p-1 if p|n else -1. So (1/p)(1+c_p) = 1 if p|n else 0.
for n in [12, 30, 101, 10403, 2*3*5*7*11*13]:
    # truncate at P = n (captures everything)
    val = omega_rf_truncated(n, n)
    print(f"  n={n:>8}  omega={omega(n)}  RF(P=n)={val:.4f}")

# ---------- Experiment A1: least-squares fit of a_q from data ----------
print("\n=== A1: least-squares a_q fit, omega(N) ~ sum_{q<=Q} a_q c_q(N) ===")
Ns = np.arange(2, 10001)
y = np.array([omega(int(n)) for n in Ns], dtype=float)
for Q in [30, 100]:
    qs = np.arange(1, Q + 1)
    # Build design matrix
    C = np.zeros((len(Ns), Q))
    for j, q in enumerate(qs):
        C[:, j] = [ramanujan_sum(int(q), int(n)) for n in Ns]
    coef, res, rank, sv = np.linalg.lstsq(C, y, rcond=None)
    pred = C @ coef
    rmse = np.sqrt(np.mean((pred - y) ** 2))
    # report a_q on prime vs composite q
    from sympy import isprime
    prime_coef = {int(q): round(coef[i], 4) for i, q in enumerate(qs) if isprime(int(q))}
    comp_mass = sum(abs(coef[i]) for i, q in enumerate(qs) if not isprime(int(q)) and q > 1)
    prime_mass = sum(abs(coef[i]) for i, q in enumerate(qs) if isprime(int(q)))
    print(f"  Q={Q}: RMSE={rmse:.4f}  |a| on primes={prime_mass:.3f}  on composites(>1)={comp_mass:.3f}")
    print(f"    fitted a_p vs 1/p:  " + ", ".join(f"a_{p}={prime_coef[p]:.3f}(1/p={1/p:.3f})" for p in list(prime_coef)[:6]))

# ---------- Experiment A2: the decisive indistinguishability wall ----------
print("\n=== A2: truncation wall - N with all prime factors > Q are indistinguishable ===")
Q = 100
examples = [101, 103, 101*103, 101*103*107, 127*131]
print(f"  For all q <= {Q}, c_q(N) should equal mu(q) when gcd(q,N)=1:")
for N in examples:
    # verify c_q(N) == mu(q) for all q<=Q
    allmatch = all(ramanujan_sum(q, N) == mobius(q) for q in range(1, Q + 1))
    print(f"    N={N:>8}  omega={omega(N)}  c_q(N)==mu(q) for all q<=Q: {allmatch}")
print("  => ANY linear combo sum_{q<=Q} w_q c_q(N) gives identical output for all these N,")
print("     yet omega ranges 1..3. No reweighting with q<=Q can recover omega. [rigorous]")

# ---------- Experiment B1: autocorrelation catalogue (#12) ----------
print("\n=== B1: autocorrelation statistics vs 2^omega and phi(N) ===")
def unit_indicator(N):
    return np.array([1 if gcd(x, N) == 1 else 0 for x in range(N)], dtype=float)

def sqrt1_indicator(N):
    return np.array([1 if (x * x) % N == 1 else 0 for x in range(N)], dtype=float)

def autocorr_lag0(v):
    return float(np.dot(v, v))

print("  N      omega  2^w   phi(N)   |unit:ac0   sqrt1:ac0(=2^w?)  sqrt1 density")
for N in [105, 315, 1001, 2310, 9973, 9797]:  # mix of smooth and semiprime (9797=101*97, 9973 prime)
    u = unit_indicator(N)
    s = sqrt1_indicator(N)
    ac_u = autocorr_lag0(u)       # = phi(N)
    ac_s = autocorr_lag0(s)       # = 2^omega (number of sqrt of 1)
    dens = ac_s / N
    print(f"  {N:>5}  {omega(N):>4}  {2**omega(N):>4}  {int(totient(N)):>6}   {ac_u:>8.0f}   {ac_s:>6.0f}            {dens:.2e}")
print("  unit-indicator lag-0 autocorr = phi(N)  -> computing it = factoring [F]")
print("  sqrt-of-1 lag-0 autocorr = 2^omega but set density 2^w/N -> exp samples [S]")

# cheap small-modulus coset indicators: autocorr depends only on gcd(N, small m) => congruence data [C]
print("\n  Small-modulus coset indicator g_m(x)=[x mod m == 0]: lag-0 autocorr = N/m (if m|N) ")
print("  or floor-based, depends only on N mod m  -> factorization-blind congruence data [C]")
for N in [1001, 2310, 9797]:
    row = []
    for m in [2,3,5,7]:
        cnt = sum(1 for x in range(N) if x % m == 0)
        row.append(f"m={m}:ac0={cnt}")
    print(f"    N={N}: " + "  ".join(row))
print("\nDONE")
