#!/usr/bin/env python3
"""Lattice experiments for N = p^r q (Boneh-Durfee-Howgrave-Graham 1999), needs fpylll.

    python3 work/cubefree/bdh_lattice.py           # full run (a few minutes)
    python3 work/cubefree/bdh_lattice.py --quick

Experiment 1 (where BDH breaks for fixed r).  p, q are b-bit primes and N = p^r q.  We are given
P = p - x0 with 0 <= x0 < 2^u (the top b - u bits of p) and recover x0 from the lattice spanned by
    g_s(x) = N^max(0, m - floor(s/r)) * (P + x)^s,   s = 0 .. n-1,
which is the BDH lattice (it equals their basis N^(m-k) x^i f(x)^k, f = (P + x)^r, up to a unimodular
change of basis).  Every g_s vanishes at x0 modulo p^(rm).  After LLL the first vector is a polynomial
h with h(x0) = 0 over Z whenever ||h(xX)|| < p^(rm)/sqrt(n); its integer roots are found modulo a
prime Q > 2X (no knowledge of x0 is used).  For each r we report the largest u that is recovered in
every trial, the finite-(m, n) prediction (Howgrave-Graham bound, LLL factor ignored) and the
asymptotic prediction u/b -> r/(r+1).  The hint (b - u bits) is what the exponential search must
guess: 2^(b-u) candidates, i.e. N^(1/(r+1)^2) asymptotically for balanced p, q.

Experiment 2 (is there a decision signal without the hint?).  With P = 0 the basis is diagonal,
N^a_s X^s, for every N of a given size: the lattice carries no information about p.  With a hint,
we compare the log-norm of the first LLL vector when the hint is correct and when it is wrong
(same N, P random of the same size) and on N = random b(r+1)-bit odd numbers.
"""
import math, random, sys, time
from fpylll import IntegerMatrix, LLL

sys.path.insert(0, __import__('os').path.dirname(__file__))
from ntlib import random_prime, is_probable_prime

QUICK = '--quick' in sys.argv

# ---------------------------------------------------------------- polynomials over Z and Z/Q
def poly_mul(a, b, mod=None):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b):
            out[i + j] += x * y
    if mod is not None:
        out = [c % mod for c in out]
    return out

def binom_row(P, s):
    """Coefficients of (P + x)^s, lowest degree first."""
    return [math.comb(s, i) * P ** (s - i) for i in range(s + 1)]

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a

def poly_mod(a, m, Q):
    """a mod m over Z/Q (m with invertible leading coefficient)."""
    a = [c % Q for c in a]
    m = trim([c % Q for c in m])
    inv = pow(m[-1], -1, Q)
    dm = len(m) - 1
    while len(a) - 1 >= dm and any(a):
        a = trim(a)
        if len(a) - 1 < dm:
            break
        c = a[-1] * inv % Q
        shift = len(a) - 1 - dm
        for i in range(dm + 1):
            a[shift + i] = (a[shift + i] - c * m[i]) % Q
        a = trim(a)
    return trim(a) if a else [0]

def poly_gcd(a, b, Q):
    a = trim([c % Q for c in a]); b = trim([c % Q for c in b])
    while any(b):
        a, b = b, poly_mod(a, b, Q)
    inv = pow(a[-1], -1, Q)
    return [c * inv % Q for c in a]

def poly_powmod(base, e, m, Q):
    result = [1]
    base = poly_mod(base, m, Q)
    while e:
        if e & 1:
            result = poly_mod(poly_mul(result, base, Q), m, Q)
        base = poly_mod(poly_mul(base, base, Q), m, Q)
        e >>= 1
    return result

def roots_mod_Q(h, Q, rng):
    """All roots of h in Z/Q (Q prime), via gcd(h, x^Q - x) and random splitting."""
    h = trim([c % Q for c in h])
    if len(h) <= 1:
        return []
    xq = poly_powmod([0, 1], Q, h, Q)
    xq = xq + [0] * (2 - len(xq)) if len(xq) < 2 else xq
    xq[1] = (xq[1] - 1) % Q
    g = poly_gcd(h, xq, Q)
    out = []
    stack = [g]
    while stack:
        f = stack.pop()
        d = len(f) - 1
        if d == 0:
            continue
        if d == 1:
            out.append((-f[0]) * pow(f[1], -1, Q) % Q)
            continue
        while True:
            a = rng.randrange(Q)
            t = poly_powmod([a, 1], (Q - 1) // 2, f, Q)
            t = t + [0] * (1 - len(t)) if not t else t
            t[0] = (t[0] - 1) % Q
            s = poly_gcd(f, t, Q)
            if 0 < len(s) - 1 < d:
                break
        q, _ = poly_divmod(f, s, Q)
        stack += [s, q]
    return out

def poly_divmod(a, b, Q):
    a = [c % Q for c in a]; b = trim([c % Q for c in b])
    inv = pow(b[-1], -1, Q)
    db = len(b) - 1
    q = [0] * max(1, len(a) - db)
    a = trim(a)
    while len(a) - 1 >= db and any(a):
        c = a[-1] * inv % Q
        shift = len(a) - 1 - db
        q[shift] = c
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - c * b[i]) % Q
        a = trim(a)
        if len(a) - 1 < db:
            break
    return trim(q), a

def eval_poly(h, x):
    v = 0
    for c in reversed(h):
        v = v * x + c
    return v

# ---------------------------------------------------------------- the BDH lattice
def bdh_basis(N, P, r, m, n, X):
    rows = []
    for s in range(n):
        a = max(0, m - s // r)
        coeffs = binom_row(P, s)
        Na = N ** a
        rows.append([Na * coeffs[i] * X ** i if i <= s else 0 for i in range(n)])
    return rows

def reduce_first(N, P, r, m, n, X, k=1):
    B = IntegerMatrix.from_matrix(bdh_basis(N, P, r, m, n, X))
    LLL.reduction(B)
    out = []
    for t in range(k):
        v = [B[t, i] for i in range(n)]
        out.append(v)
    return out

def vec_to_poly(v, X):
    h = []
    for i, c in enumerate(v):
        assert c % (X ** i) == 0
        h.append(c // X ** i)
    return h

def recover(N, P, r, m, n, u, rng):
    """Try to find p from N, the hint P and the bound X = 2^u.  Returns p or None."""
    X = 1 << u
    v = reduce_first(N, P, r, m, n, X, 1)[0]
    h = vec_to_poly(v, X)
    Q = random_prime(u + 8, rng)
    for rho in roots_mod_Q(h, Q, rng):
        for cand in (rho, rho - Q):
            if abs(cand) < X and eval_poly(h, cand) == 0:
                g = math.gcd(P + cand, N)
                if 1 < g < N and N % (g ** r) == 0 and is_probable_prime(g):
                    return g
    return None

def predicted_u(r, m, n, b):
    """Largest u with det^(1/n) <= p^(rm)/sqrt(n), N = p^(r+1) (balanced), LLL factor ignored."""
    logN = (r + 1) * b
    sa = sum(max(0, m - s // r) for s in range(n))
    # (sa*logN + u*n(n-1)/2)/n <= r*m*b - log2(sqrt n)
    rhs = n * (r * m * b - 0.5 * math.log2(n)) - sa * logN
    return math.floor(rhs / (n * (n - 1) / 2))

def best_n(r, m, b):
    cands = range(r * m, (r + 1) * m + 2 * m + 1)
    return max(cands, key=lambda n: (predicted_u(r, m, n, b), -n))

# ---------------------------------------------------------------- experiment 1
def experiment1(b, settings, trials, rng):
    print(f"Experiment 1: N = p^r q with b = {b}-bit p, q.  u = unknown low bits of p.")
    print(f"{'r':>2} {'m':>2} {'n':>3} | {'u found':>7} {'u pred(m,n)':>11} {'u asympt':>8} | "
          f"{'hint bits':>9} {'hint/b':>6} {'1/(r+1)':>7} | {'search 2^hint as N^e':>20} {'1/(r+1)^2':>9} | sec")
    rows = []
    for r, m in settings:
        n = best_n(r, m, b)
        up = predicted_u(r, m, n, b)
        ua = b * r / (r + 1)
        t0 = time.time()
        primes = [(random_prime(b, rng), random_prime(b, rng)) for _ in range(trials)]
        primes = [(p, q) for p, q in primes if p != q]
        def ok(u):
            for p, q in primes:
                N = p ** r * q
                x0 = rng.randrange(1 << u)
                if recover(N, p - x0, r, m, n, u, rng) != p:
                    return False
            return True
        # scan downward from a little above the prediction
        u = up + 3
        while u > 0 and not ok(u):
            u -= 1
        hint = b - u
        e = hint / ((r + 1) * b)
        rows.append((r, m, n, u, up, ua, hint))
        print(f"{r:>2} {m:>2} {n:>3} | {u:>7} {up:>11} {ua:>8.1f} | {hint:>9} {hint / b:>6.3f} {1 / (r + 1):>7.3f} | "
              f"{e:>20.4f} {1 / (r + 1) ** 2:>9.4f} | {time.time() - t0:.0f}", flush=True)
    return rows

# ---------------------------------------------------------------- experiment 2
def experiment2(b, r, m, rng, trials):
    n = best_n(r, m, b)
    up = predicted_u(r, m, n, b)
    u = max(1, up - 2)
    X = 1 << u
    print(f"\nExperiment 2: r = {r}, b = {b}, m = {m}, n = {n}, u = {u} (in range).  "
          f"log2 ||first LLL vector|| - log2 det^(1/n):")
    def gap(N, P):
        v = reduce_first(N, P, r, m, n, X, 1)[0]
        nv = 0.5 * math.log2(sum(c * c for c in v))
        sa = sum(max(0, m - s // r) for s in range(n))
        logdet = sa * math.log2(N) + u * n * (n - 1) / 2
        return nv - logdet / n
    good, wrong, rand = [], [], []
    for _ in range(trials):
        p, q = random_prime(b, rng), random_prime(b, rng)
        N = p ** r * q
        x0 = rng.randrange(X)
        good.append(gap(N, p - x0))
        wrong.append(gap(N, random_prime(b, rng)))
        M = rng.randrange(1 << ((r + 1) * b - 1), 1 << ((r + 1) * b)) | 1
        rand.append(gap(M, random_prime(b, rng)))
    f = lambda xs: f"mean {sum(xs) / len(xs):+.2f}, range [{min(xs):+.2f}, {max(xs):+.2f}]"
    print(f"  correct hint on p^r q : {f(good)}")
    print(f"  wrong hint on p^r q   : {f(wrong)}")
    print(f"  random hint, random N : {f(rand)}")
    # no hint: P = 0 gives a diagonal basis
    p, q = random_prime(b, rng), random_prime(b, rng)
    B = bdh_basis(p ** r * q, 0, r, m, n, X)
    diag = all(B[i][j] == 0 for i in range(n) for j in range(n) if i != j)
    print(f"  no hint (P = 0): basis diagonal = {diag}; entries N^max(0, m - floor(s/r)) X^s depend on N only "
          f"through its size, so the lattice (and anything LLL returns) is the same for p^r q and any other N")
    return good, wrong, rand, diag

def main():
    rng = random.Random(2026)
    b = 48 if QUICK else 64
    trials = 2 if QUICK else 3
    settings = [(1, 6), (2, 5), (3, 4), (4, 4), (5, 3), (6, 3)] if QUICK else \
               [(1, 10), (2, 8), (3, 7), (4, 6), (5, 6), (6, 5)]
    t0 = time.time()
    rows = experiment1(b, settings, trials, rng)
    good, wrong, rand, diag = experiment2(b, 3, 4 if QUICK else 5, rng, 4 if QUICK else 8)
    ok1 = all(abs(u - up) <= 3 for (_, _, _, u, up, _, _) in rows)
    sep = min(wrong + rand) - max(good)
    print(f"\nSummary: measured u within 3 bits of the (m, n) prediction for {sum(abs(u - up) <= 3 for (_, _, _, u, up, _, _) in rows)}/{len(rows)} r; "
          f"correct-hint gap below every wrong/random gap by {sep:.2f} bits; no-hint basis diagonal: {diag}.  "
          f"Total {time.time() - t0:.0f} s")

if __name__ == '__main__':
    main()
