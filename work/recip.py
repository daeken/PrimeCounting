"""
Reciprocity-style exponential sum hunt for omega(N) / 2^omega(N).
Tests whether any poly(log N)-evaluable exponential sum encodes factor count.

All sums are computed by BRUTE FORCE (O(N)) here -- the question is whether the
VALUE carries omega info, and separately whether the sum admits a poly(log N)
reciprocity evaluation. Factorization (sympy) is used ONLY to label test cases
with the true omega; it is never used inside a candidate statistic.
"""
import cmath, math, numpy as np
from sympy import factorint, jacobi_symbol, isprime, primerange

TWO_PI_I = 2j * math.pi
def e(y):  # e(y) = exp(2 pi i y)
    return cmath.exp(TWO_PI_I * y)

def omega(n):   # distinct prime factors
    return len(factorint(n))
def Omega(n):   # with multiplicity
    return sum(factorint(n).values())

# ---------- quadratic Gauss sum g(a;N) = sum_x e(a x^2 / N) ----------
def gauss_quadratic(a, N):
    return sum(e(a * (x*x % N) / N) for x in range(N))

def gauss_quadratic_closedform(a, N):
    """Reciprocity value for N odd, gcd(a,N)=1: (a|N) * eps_N * sqrt(N)."""
    eps = 1 if (N % 4 == 1) else 1j
    return complex(int(jacobi_symbol(a, N)) * eps * math.sqrt(N))

# ---------- cubic & quartic Gauss sums (no simple closed form) ----------
def gauss_power(a, N, k):
    return sum(e(a * pow(x, k, N) / N) for x in range(N))

# ---------- Salie sum T(a,b;p) = sum_x (x|p) e((a x + b x^{-1})/p), prime p ----------
def salie(a, b, p):
    s = 0
    for x in range(1, p):
        xinv = pow(x, p-2, p)
        s += int(jacobi_symbol(x, p)) * e((a*x + b*xinv) / p)
    return s

# ---------- Kloosterman sum K(a,b;N) = sum_{x in (Z/N)*} e((a x + b x_inv)/N) ----------
def kloosterman(a, b, N):
    s = 0
    for x in range(1, N):
        if math.gcd(x, N) != 1:
            continue
        xinv = pow(x, -1, N)
        s += e((a*x + b*xinv) / N)
    return s

# ---------- idempotent / sqrt-of-1 count via Gauss sums (idea #6 link) ----------
def num_sqrt1(N):
    return sum(1 for x in range(N) if (x*x) % N == 1)

def num_sqrt1_via_gauss(N):
    """#{x: x^2=1} = (1/N) sum_t e(-t/N) * G(t), G(t)=sum_x e(t x^2 / N).
    Return (count, histogram of gcd(t,N)) to expose the divisor structure."""
    from collections import defaultdict
    Gt = [gauss_quadratic(t, N) for t in range(N)]
    total = sum(e(-t/N) * Gt[t] for t in range(N)) / N
    hist = defaultdict(int)
    for t in range(N):
        hist[math.gcd(t, N)] += 1
    return total.real, dict(sorted(hist.items()))

if __name__ == "__main__":
    import sys
    np.set_printoptions(suppress=True)
    print("=== 1. Quadratic Gauss sum: value vs omega (odd N, gcd(a,N)=1) ===")
    print(f"{'N':>6} {'w':>2} {'Om':>2} {'Nmod4':>5}  {'g(1;N)/sqrtN (brute)':>26}  {'closed form':>22}")
    testN = [101, 103, 3*5, 3*7, 5*7, 3*5*7, 11*13, 9*11, 3*5*7*11, 1009, 7*11*13]
    for N in testN:
        if N % 2 == 0: continue
        g = gauss_quadratic(1, N) / math.sqrt(N)
        cf = gauss_quadratic_closedform(1, N) / math.sqrt(N)
        print(f"{N:>6} {omega(N):>2} {Omega(N):>2} {N%4:>5}  {g.real:>11.4f}{g.imag:>+10.4f}i  {cf.real:>9.3f}{cf.imag:>+8.3f}i")

    print("\n=== 2. 2^omega via idempotent/sqrt(1)-count, with gcd(t,N) histogram ===")
    for N in [15, 21, 105, 45, 1155]:
        if N > 200:  # keep brute force cheap
            cnt = num_sqrt1(N)
            print(f"  N={N:<5} #sqrt(1)={cnt:<4} 2^omega={2**omega(N):<4} (match={cnt==2**omega(N)})  [gauss form skipped, N large]")
            continue
        cnt_g, hist = num_sqrt1_via_gauss(N)
        print(f"  N={N:<5} #sqrt(1)(gauss)={cnt_g:>5.1f}  2^omega={2**omega(N):<4} divisors(gcd hist keys)={list(hist.keys())}")

    print("\n=== 3. Salie sum needs sqrt(ab) mod p (structural: evaluation = root extraction) ===")
    for p in [13, 17, 101]:
        a, b = 1, 1
        T = salie(a, b, p)
        # closed form: T(1,1;p) = (1|p) sqrt(p) * sum over y with y^2 = 4ab=4 mod p of e(y/p) ... roots of 4 are +-2
        roots = [y for y in range(p) if (y*y) % p == 4]
        pred = complex(int(jacobi_symbol(1, p)) * math.sqrt(p) * sum(e(y/p) for y in roots))
        print(f"  p={p:<4} T(1,1;p)={T.real:>8.3f}{T.imag:>+8.3f}i   via roots of 4 mod p {roots}: {pred.real:>8.3f}{pred.imag:>+8.3f}i")

    print("\n=== 4. Scalar-vs-omega regression harness (report S(N)-loglogN vs omega-loglogN) ===")
    print("    testing |cubic|, |quartic|, |Kloosterman K(1,1;N)| / N^(1/2)")
    rows = []
    cand = list(range(101, 400, 2))  # odd N, moderate
    for N in cand:
        w = omega(N)
        lln = math.log(math.log(N)) if N > math.e else 0.0
        kc = abs(kloosterman(1,1,N)) / math.sqrt(N)
        c3 = abs(gauss_power(1,N,3)) / math.sqrt(N)
        c4 = abs(gauss_power(1,N,4)) / math.sqrt(N)
        rows.append((N, w, Omega(N), kc, c3, c4, w-lln))
    arr = np.array([(r[1], r[3], r[4], r[5]) for r in rows], dtype=float)
    w_col = arr[:,0]
    for name, j in [("|Kloost|/sqrtN", 1), ("|cubic|/sqrtN", 2), ("|quartic|/sqrtN", 3)]:
        x = arr[:,j]
        # correlation of statistic with omega
        corr = np.corrcoef(w_col, x)[0,1]
        print(f"    corr(omega, {name:>16}) = {corr:+.3f}   mean={x.mean():.3f} std={x.std():.3f}")
    # show a few sample rows
    print("    sample rows (N, omega, Omega, |Kloost|/sqrtN, |cubic|/sqrtN, |quartic|/sqrtN):")
    for r in rows[:6] + rows[-4:]:
        print(f"      {r[0]:>4} w={r[1]} Om={r[2]}  {r[3]:>7.3f} {r[4]:>7.3f} {r[5]:>7.3f}")
