"""What the hidden integer gives (work/dickson-signs.md, section 4).

M1  The group order |T_a(Z/N)| (T_a: x^2 + a y^2 = 1) factors N completely in expected polynomial time:
    Miller's argument run in the torus T_a(Z/N), whose local groups T_a(Z/p^e) are cyclic of even order.
M2  For balanced semiprimes N = pq (p < q < 2p), the squarefree kernel Psi_0 of Psi = |T_a(Z/N)| (all the
    large-k oracle can see) gives the factors deterministically: Psi = Psi_0 t^2 lies in a window of width
    O(sqrt N), so at most a couple of t are possible, and each candidate is tested with a quadratic.
The order / kernel is computed from the known factors (the oracle's side); the algorithms see only N, a and it.
Usage: python3 from_order.py
"""
import random, time
from math import isqrt
from dsign import *

rng = random.Random(1130)

def rand_prime(bits):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(p):
            return p

def is_square(n):
    return n >= 0 and isqrt(n) ** 2 == n

def perfect_power_root(n):
    """(r, e) with n = r^e and e maximal, by integer roots."""
    best = (n, 1)
    for e in range(2, n.bit_length() + 1):
        r = round(n ** (1.0 / e))
        for c in (r - 1, r, r + 1):
            if c > 1 and c ** e == n:
                best = (c, e)
    return best

# ---- M1: complete factorization from M = |T_a(Z/N)| ----
def t_mul(P, Q, a, N):
    return ((P[0] * Q[0] - a * P[1] * Q[1]) % N, (P[0] * Q[1] + P[1] * Q[0]) % N)

def t_pow(P, e, a, N):
    R = (1, 0)
    while e:
        if e & 1:
            R = t_mul(R, P, a, N)
        P = t_mul(P, P, a, N)
        e >>= 1
    return R

def split_once(N, a, M, tries=40):
    """Return a proper factor of N (N odd, not a prime power) or None."""
    v, m = 0, M
    while m % 2 == 0:
        m //= 2; v += 1
    for _ in range(tries):
        s, t = rng.randrange(N), rng.randrange(N)
        nz = (s * s + a * t * t) % N
        g = gcd(nz, N)
        if 1 < g < N:
            return g
        if g == N:
            continue
        inv = pow(nz, -1, N)
        u = ((s * s - a * t * t) * inv % N, 2 * s * t * inv % N)   # z / conj(z): uniform in T_a(Z/N)
        h = t_pow(u, m, a, N)
        if h == (1, 0):
            continue
        for _ in range(v + 1):
            h2 = t_mul(h, h, a, N)
            if h2 == (1, 0):
                break
            h = h2
        else:
            return None   # M was not a multiple of the exponent
        g = gcd(h[0] - 1, N)
        if 1 < g < N:
            return g
    return None

def factor_completely(N, a, M):
    out = {}
    stack = [N]
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        r, e = perfect_power_root(n)
        if is_prime(r):
            out[r] = out.get(r, 0) + e
            continue
        if e > 1:
            stack += [r] * e
            continue
        g = split_once(n, a, M)
        if g is None:
            return None
        stack += [g, n // g]
    return out

t0 = time.time()
print("M1: complete factorization from the torus order |T_a(Z/N)| (a in {1, -1, random})")
shapes = {"pq": (2, (1, 1)), "pqr": (3, (1, 1, 1)), "pqrs": (4, (1, 1, 1, 1)), "p^2 q": (2, (2, 1)), "p^3 q^2 r": (3, (3, 2, 1))}
for name, (w, es) in shapes.items():
    ok = tot = 0
    for _ in range(40):
        ps = []
        while len(ps) < w:
            p = rand_prime(20)
            if p not in ps:
                ps.append(p)
        fac = dict(zip(ps, es))
        N = 1
        for p, e in fac.items():
            N *= p ** e
        for a in (1, -1, rng.randrange(2, 10 ** 6)):
            if gcd(a, N) != 1:
                continue
            M = psi_star_f(fac, a)
            got = factor_completely(N, a, M)
            tot += 1
            ok += got == fac
    print(f"  {name:10s} ({w} primes of 20 bits): complete factorization {ok}/{tot}", flush=True)

# ---- M2: balanced semiprimes, kernel -> factors ----
def recover_from_kernel(N, psi0, ratio):
    """All factor pairs consistent with Psi = psi0 * t^2, Psi in the window of each hypothesis.
    Hypotheses: phi = N + 1 - s, sigma = N + 1 + s, mixed = N - 1 +- (q - p); s = p + q in [2 sqrt N, smax]."""
    r = isqrt(N)
    smin = 2 * r
    smax = int((1 + ratio) * (N / ratio) ** 0.5) + 2
    dmax = smax  # |q - p| <= s
    windows = [("phi", N + 1 - smax, N + 1 - smin), ("sigma", N + 1 + smin, N + 1 + smax),
               ("mixed", N - 1 - dmax, N - 1 + dmax)]
    cands, found = 0, set()
    for hyp, lo, hi in windows:
        tlo = isqrt(max(lo, 0) // psi0)
        thi = isqrt(hi // psi0) + 1
        for t in range(max(tlo, 1), thi + 1):
            Psi = psi0 * t * t
            if not lo <= Psi <= hi:
                continue
            cands += 1
            if hyp == "phi":
                s = N + 1 - Psi; disc = s * s - 4 * N
            elif hyp == "sigma":
                s = Psi - N - 1; disc = s * s - 4 * N
            else:
                d = abs(Psi - (N - 1)); disc = d * d + 4 * N; s = None
            if is_square(disc):
                if s is None:
                    p = (isqrt(disc) - d) // 2
                else:
                    p = (s - isqrt(disc)) // 2
                if 1 < p < N and N % p == 0:
                    found.add(min(p, N // p))
    return cands, found

print("M2: balanced semiprimes, 64-bit N, p < q < 2p: factors from N and sqf(Psi) alone")
for a, label in ((-1, "a = -1, Psi = phi(N)"), (1, "a = 1,  Psi = |C(Z/N)|")):
    ok = tot = maxc = 0
    for _ in range(200):
        while True:
            p = rand_prime(32); q = rand_prime(32)
            if p > q:
                p, q = q, p
            if p < q < 2 * p:
                break
        fac = {p: 1, q: 1}
        N = p * q
        # kernel of Psi = (p - (-a/p)) (q - (-a/q)), from the factorizations of the two factors
        f = {}
        for m in (p - jacobi(-a, p), q - jacobi(-a, q)):
            for r_, e in factorize(m).items():
                f[r_] = f.get(r_, 0) + e
        psi0 = 1
        for r_, e in f.items():
            if e % 2:
                psi0 *= r_
        cands, found = recover_from_kernel(N, psi0, 2.0)
        tot += 1; ok += found == {p}; maxc = max(maxc, cands)
    print(f"  {label}: factored {ok}/{tot}; largest number of candidates tested for one N: {maxc}", flush=True)
print(f"done in {time.time() - t0:.0f}s")
