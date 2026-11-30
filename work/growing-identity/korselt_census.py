"""korselt_census.py -- coverage of Korselt-type ("subgroup fullness") certificates.

A fullness test asks whether x^E = 1 for EVERY x in a group G(Z/N); by Lagrange,
random sampling decides it with one-sided error.  For squarefree N it holds iff
exp G(F_p) | E for every p | N.  Families counted here (chi = (d/.), N odd,
gcd(N, d) = 1):

  K1      G = G_m,                E = N - 1:      p - 1 | N - 1           (Carmichael)
  K2      pure "p+1" predicate,   E = N + 1:      p + 1 | N + 1           (Lucas-Carmichael)
  T(d)    norm-one torus of (Z/N)[sqrt d], E = N + 1:  p - chi(p) | N + 1
  L(d)    same torus, Lucas exponent E = N - chi(N):   p - chi(p) | N - chi(N)
  D3      Fermat pass-rate >= 1/3 (not nec. full):  prod_p gcd(N-1,p-1)/(p-1) >= 1/3

Part C  census of odd squarefree Omega = 3 integers N = pqr <= X passing each family,
        against the exact number of odd squarefree Omega = 3 integers <= X (Lucy
        prime counting).  Also the Omega = 2 side (pq <= X; K1 and K2 never fire,
        T(d) fires on "twin-type" pairs).  Enumeration: for each p < q the condition
        at r reads (r - c) | (pq*c - s) for c = chi(r) and a known sign s, so r - c
        runs over divisors of a number below X^(2/3); r <= pq + 2.
Part B  brute-force cross-check of the enumeration for all odd N <= 10^6, and of the
        claims "K1, K2 never accept squarefree pq; no family accepts p^2 q".
Part F  Theorem B demos: every certificate found is turned into a factorisation
        (Miller's method in G_m, or its torus analogue), plus Chernick numbers
        (6k+1)(12k+1)(18k+1) of 128-1024 bits and the pass-rate (epsilon) version.

Run:  python3 korselt_census.py C [X]     (default X = 10^11, ~1 min; X = 10^12: ~4.5 min, 1.3 GB)
      python3 korselt_census.py B          (~7 s)
      python3 korselt_census.py F          (~5 min; the 1024-bit Chernick search dominates)
Dependencies: numpy, python-flint, sympy.
"""
import sys
import time
import random
from math import gcd, isqrt, prod

import numpy as np
from sympy import isprime
import glib as G

D_LIST = [-1, 5, -3]


# ------------------------------------------------------------------ prime counting
def lucy(X):
    """pi(v) for all v = floor(X/k).  Returns (small, large, r): pi(v) = small[v] for
    v <= r, and pi(X//k) = large[k] for k <= r."""
    r = isqrt(X)
    small = np.arange(-1, r, dtype=np.int64)          # small[v] = v - 1
    small[0] = 0
    large = np.zeros(r + 1, dtype=np.int64)
    ks = np.arange(1, r + 1, dtype=np.int64)
    large[1:] = X // ks - 1
    for p in range(2, r + 1):
        if small[p] == small[p - 1]:
            continue
        sp = small[p - 1]
        p2 = p * p
        # large part: k with X//k >= p2, i.e. k <= X // p2
        kmax = min(r, X // p2)
        if kmax >= 1:
            k = np.arange(1, kmax + 1, dtype=np.int64)
            kp = k * p
            inner = np.where(kp <= r, large[np.minimum(kp, r)], small[np.minimum(X // np.maximum(kp, 1), r)])
            large[1:kmax + 1] -= inner - sp
        # small part: v in [p2, r]
        if p2 <= r:
            v = np.arange(r, p2 - 1, -1, dtype=np.int64)
            small[v] -= small[v // p] - sp
    return small, large, r


def make_pi(X):
    small, large, r = lucy(X)

    def pi_div(k):  # pi(X // k)
        v = X // k
        return int(small[v]) if v <= r else int(large[k])

    def pi_small(v):
        return int(small[v])

    return pi_div, pi_small, r


# ------------------------------------------------------------------ divisors
def divisors_from_spf(n, spf):
    divs = [1]
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        divs = [d * p ** i for d in divs for i in range(e + 1)]
    return divs


def chi(d, p):
    return G.jacobi(d, p)


# ------------------------------------------------------------------ family predicates on factor lists
def k1(N, ps):
    return all((N - 1) % (p - 1) == 0 for p in ps)


def k2(N, ps):
    return all((N + 1) % (p + 1) == 0 for p in ps)


def td(N, ps, d):
    if any(d % p == 0 for p in ps):
        return False
    return all((N + 1) % (p - chi(d, p)) == 0 for p in ps)


def ld(N, ps, d):
    if any(d % p == 0 for p in ps):
        return False
    s = prod(chi(d, p) for p in ps)
    return all((N - s) % (p - chi(d, p)) == 0 for p in ps)


def dens_fermat(N, ps):
    num = prod(gcd(N - 1, p - 1) for p in ps)
    den = prod(p - 1 for p in ps)
    return num / den


FAMS = ["K1", "K2"] + [f"T({d})" for d in D_LIST] + [f"L({d})" for d in D_LIST] + ["D3"]


def all_preds(N, ps):
    out = {"K1": k1(N, ps), "K2": k2(N, ps)}
    for d in D_LIST:
        out[f"T({d})"] = td(N, ps, d)
        out[f"L({d})"] = ld(N, ps, d)
    out["D3"] = dens_fermat(N, ps) >= 1 / 3
    return out


# ------------------------------------------------------------------ enumeration of triples
def enumerate_triples(X, spf):
    """all odd squarefree N = p q r <= X (p<q<r) passing at least one family."""
    found = {}
    primes = [p for p in G.SMALL_PRIMES if p >= 3]
    qmax_all = isqrt(X // 3) + 1
    if qmax_all > G.SMALL_PRIMES[-1]:
        primes = [int(x) for x in np.nonzero(spf[:qmax_all + 1] == np.arange(qmax_all + 1))[0] if x >= 3]
    for i, p in enumerate(primes):
        if p * p * p > X:
            break
        for q in primes[i + 1:]:
            if p * q * q > X:
                break
            pq = p * q
            rmax = X // pq
            cands = set()
            # K1 / D3 / T(d) c=+1 / L(d) c=+1 use r - 1 | (pq*1 - s); K2 / c=-1 use r + 1 | ...
            for c in (1, -1):
                for s in (1, -1):
                    T = abs(pq * c - s)
                    if T == 0:
                        continue
                    for e in divisors_from_spf(T, spf):
                        r = e + c
                        if r > q and r <= rmax and spf[r] == r:
                            cands.add(r)
            # D3 needs r - 1 | j (pq - 1) for j <= 3
            for j in (2, 3):
                for e in divisors_from_spf(j * (pq - 1), spf):
                    r = e + 1
                    if r > q and r <= rmax and spf[r] == r:
                        cands.add(r)
            for r in cands:
                N = pq * r
                ps = (p, q, r)
                pr = all_preds(N, ps)
                if any(pr.values()):
                    found[N] = (ps, pr)
    return found


def enumerate_pairs(X, spf):
    """odd squarefree pq <= X passing a family.  At q: (q - c) | (p*c - s)."""
    found = {}
    pmax = isqrt(X) + 1                      # p < q and pq <= X, so p <= sqrt(X)
    primes = [int(x) for x in np.nonzero(spf[:pmax + 1] == np.arange(pmax + 1))[0] if x >= 3]
    for p in primes:
        if p * p > X:
            break
        cands = set()
        for c in (1, -1):
            for s in (1, -1):
                T = abs(p * c - s)
                for j in (1, 2, 3):
                    if T == 0 or j * T >= len(spf):
                        continue
                    for e in divisors_from_spf(j * T, spf):
                        q = e + c
                        if q > p and p * q <= X and q < len(spf) and spf[q] == q:
                            cands.add(q)
        for q in cands:
            N = p * q
            pr = all_preds(N, (p, q))
            if any(pr.values()):
                found[N] = ((p, q), pr)
    return found


def part_c(X):
    print(f"== Part C: Korselt-type census, odd squarefree N <= {X:.3g}")
    t0 = time.time()
    lim = 3 * int(X ** (2 / 3)) + 10       # j * (pq - 1) with j <= 3 and pq < X^(2/3)
    lim = max(lim, isqrt(X // 3) + 10)
    spf = G.spf_sieve(lim)
    print(f"   spf sieve to {lim} ({time.time() - t0:.0f} s)")
    trip = enumerate_triples(X, spf)
    pairs = enumerate_pairs(X, spf)
    print(f"   enumeration done ({time.time() - t0:.0f} s)")
    pi_div, pi_small, rr = make_pi(X)
    print(f"   Lucy prime counting done ({time.time() - t0:.0f} s)")
    odd_primes = [int(x) for x in np.nonzero(spf[:rr + 1] == np.arange(rr + 1))[0] if x >= 3]
    # exact totals, by decade
    decades = [10 ** k for k in range(4, 40) if 10 ** k <= X]
    if X not in decades:
        decades.append(X)
    print("\n   decade X'   #odd sqfree pq   #odd sqfree pqr  " + "".join(f"{f:>8}" for f in FAMS) + "   union  union/pqr")
    for Xd in decades:
        pi_div_d, pi_small_d, rd = make_pi(Xd) if Xd != X else (pi_div, pi_small, rr)
        t2 = 0
        for p in odd_primes:
            if p * p > Xd:
                break
            t2 += pi_div_d(p) - pi_small_d(p)
        t3 = 0
        for i, p in enumerate(odd_primes):
            if p ** 3 > Xd:
                break
            for q in odd_primes[i + 1:]:
                if p * q * q > Xd:
                    break
                t3 += pi_div_d(p * q) - pi_small_d(q)
        cnt = {f: 0 for f in FAMS}
        uni = 0
        for N, (ps, pr) in trip.items():
            if N <= Xd:
                for f in FAMS:
                    cnt[f] += pr[f]
                uni += 1
        print(f"   {Xd:>9.0e} {t2:>16} {t3:>17}  " + "".join(f"{cnt[f]:>8}" for f in FAMS)
              + f"  {uni:>6}  {uni / t3:.2e}")
    # Omega = 2 side
    cnt2 = {f: 0 for f in FAMS}
    ex2 = {f: [] for f in FAMS}
    for N, (ps, pr) in sorted(pairs.items()):
        for f in FAMS:
            if pr[f]:
                cnt2[f] += 1
                if len(ex2[f]) < 4:
                    ex2[f].append(f"{ps[0]}*{ps[1]}")
    print(f"\n   Omega = 2 (odd squarefree pq <= {X:.0e}) accepted per family:")
    for f in FAMS:
        print(f"     {f:<7} {cnt2[f]:>7}   e.g. {', '.join(ex2[f])}")
    twin = sum(1 for N, (ps, pr) in pairs.items() if any(pr[f] for f in FAMS if f.startswith('T')) and ps[1] - ps[0] == 2)
    tor = sum(1 for N, (ps, pr) in pairs.items() if any(pr[f] for f in FAMS if f.startswith('T')))
    print(f"     torus families T(d): {tor} accepted pq, of which q = p + 2: {twin}")
    # smallest examples per family
    print("\n   smallest Omega = 3 examples per family:")
    for f in FAMS:
        ex = [f"{N}={ps[0]}*{ps[1]}*{ps[2]}" for N, (ps, pr) in sorted(trip.items()) if pr[f]][:4]
        print(f"     {f:<7} {', '.join(ex)}")
    print(f"   total time {time.time() - t0:.0f} s")
    return trip, pairs


# ------------------------------------------------------------------ Part B: brute force
def part_b(L=10 ** 6):
    print(f"== Part B: brute-force cross-check, odd N <= {L}")
    spf = G.spf_sieve(3 * L + 10)
    bf3, bf2, bad_sq = {}, {}, 0
    for N in range(9, L + 1, 2):
        f = G.factorize(N, spf)
        ps = tuple(sorted(f))
        if sum(f.values()) == 3 and len(f) == 3:
            pr = all_preds(N, ps)
            if any(pr.values()):
                bf3[N] = pr
        elif sum(f.values()) == 2 and len(f) == 2:
            pr = all_preds(N, ps)
            if any(pr.values()):
                bf2[N] = pr
        elif len(f) < sum(f.values()) and sum(f.values()) == 3:
            # p^2 q: fullness needs exp G(Z/N) | E.  exp of (Z/N)^x is lambda(N); the
            # norm-one torus of (Z/p^e)[sqrt d] has exponent p^(e-1) (p - chi(p)).
            lam = 1
            for p, e in f.items():
                lam = G.lcm(lam, p ** (e - 1) * (p - 1))
            hit = (N - 1) % lam == 0
            for d in D_LIST:
                if any(d % p == 0 for p in f):
                    continue
                ex = 1
                for p, e in f.items():
                    ex = G.lcm(ex, p ** (e - 1) * (p - chi(d, p)))
                s = G.jacobi(d, N)
                hit = hit or (N + 1) % ex == 0 or (N - s) % ex == 0
            ex2 = 1
            for p, e in f.items():
                ex2 = G.lcm(ex2, p ** (e - 1) * (p + 1))
            hit = hit or (N + 1) % ex2 == 0
            bad_sq += hit
    trip = enumerate_triples(L, spf)
    pairs = enumerate_pairs(L, spf)
    ok3 = set(bf3) == set(trip) and all(bf3[N] == trip[N][1] for N in bf3)
    ok2 = set(bf2) == set(pairs) and all(bf2[N] == pairs[N][1] for N in bf2)
    print(f"   Omega=3 sqfree: brute force {len(bf3)} hits, enumeration {len(trip)}, identical: {ok3}")
    print(f"   Omega=2 sqfree: brute force {len(bf2)} hits, enumeration {len(pairs)}, identical: {ok2}")
    k12 = sum(1 for N in bf2 if bf2[N]['K1'] or bf2[N]['K2'])
    print(f"   squarefree pq accepted by K1 or K2: {k12} (claim: 0)")
    print(f"   non-squarefree Omega=3 N passing a fullness family (exponent test): {bad_sq} (claim: 0)")
    carm = sorted(N for N in bf3 if bf3[N]['K1'])[:12]
    lc = sorted(N for N in bf3 if bf3[N]['K2'])[:8]
    print(f"   first 3-factor Carmichael numbers: {carm}")
    print(f"   first 3-factor Lucas-Carmichael numbers: {lc}")


# ------------------------------------------------------------------ Part F: factoring from certificates
def miller_factor(N, M, rng, tries=40):
    """Miller: M a nonzero multiple of lambda(N), N odd, not a prime power."""
    s, u = 0, M
    while u % 2 == 0:
        u //= 2
        s += 1
    for _ in range(tries):
        a = rng.randrange(2, N - 1)
        g = gcd(a, N)
        if g > 1:
            return g
        z = pow(a, M, N)
        if z != 1:                              # M kills (Z/p)^* for some p | N only
            g = gcd(z - 1, N)
            if 1 < g < N:
                return g
            continue
        x = pow(a, u, N)
        if x in (1, N - 1):
            continue
        for _ in range(s):
            y = x * x % N
            if y == 1:
                g = gcd(x - 1, N)
                if 1 < g < N:
                    return g
                break
            if y == N - 1:
                break
            x = y
    return None


def full_factor(N, M, rng, splitter=None):
    """complete factorisation of N from a multiple M of lambda(N) (recursive Miller)."""
    splitter = splitter or (lambda n: miller_factor(n, M, rng))
    if N == 1:
        return []
    if isprime(N):          # sympy (BPSW); python-flint 0.9.0 fmpz.is_prime() can hang on
        return [N]          # Carmichael numbers that are strong pseudoprimes to base 2
    g = splitter(N)
    if not g or not (1 < g < N):
        return None
    a, b = full_factor(g, M, rng, splitter), full_factor(N // g, M, rng, splitter)
    if a is None or b is None:
        return None
    return sorted(a + b)


def torus_factor(N, d, M, rng, tries=40):
    """Miller's method in the norm-one torus of (Z/N)[sqrt d]; M a multiple of its exponent."""
    def qmul(a, b):
        return ((a[0] * b[0] + d * a[1] * b[1]) % N, (a[0] * b[1] + a[1] * b[0]) % N)

    def qpow(a, e):
        res = (1, 0)
        while e:
            if e & 1:
                res = qmul(res, a)
            e >>= 1
            if e:
                a = qmul(a, a)
        return res

    s, u = 0, M
    while u % 2 == 0:
        u //= 2
        s += 1
    for _ in range(tries):
        y = (rng.randrange(N), rng.randrange(1, N))
        nrm = (y[0] * y[0] - d * y[1] * y[1]) % N
        g = gcd(nrm, N)
        if 1 < g < N:
            return g
        if g == N:
            continue
        inv = pow(nrm, -1, N)
        x = qmul(qmul(y, y), (inv, 0))          # y / conj(y) = y^2 / norm(y)
        z = qpow(x, M)
        if z != (1, 0):                         # M kills the torus at some primes of N only
            g = gcd(gcd(z[0] - 1, z[1]), N)
            if 1 < g < N:
                return g
            continue
        x = qpow(x, u)
        if x in ((1, 0), (N - 1, 0)):
            continue
        for _ in range(s):
            z = qmul(x, x)
            if z == (1, 0):
                for t in (x[0] - 1, x[1]):
                    g = gcd(t, N)
                    if 1 < g < N:
                        return g
                break
            if z == (N - 1, 0):
                break
            x = z
    return None


def part_f(trip=None):
    print("== Part F: certificates are factorisations (Theorem B demos)")
    rng = random.Random(7)
    if trip is None:
        spf = G.spf_sieve(3 * 10 ** 6 + 10)
        trip = enumerate_triples(10 ** 9, spf)
    stats = {f: [0, 0, 0] for f in FAMS}
    for N, (ps, pr) in trip.items():
        for f, v in pr.items():
            if not v:
                continue
            stats[f][0] += 1
            if f == "K1":
                g = miller_factor(N, N - 1, rng)
            elif f == "K2":
                # pure p+1 predicate: N + 1 kills the torus of any d that is inert at every
                # p | N.  Blind search: try small non-square d in turn (about 1 in 8 works).
                g = None
                for dd in (2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23, 26, 29, 30, 31, 33):
                    if gcd(dd, N) > 1:
                        continue
                    g = torus_factor(N, dd, N + 1, rng, tries=6)
                    if g:
                        break
            elif f.startswith("T("):
                d = int(f[2:-1])
                g = torus_factor(N, d, N + 1, rng)
            elif f.startswith("L("):
                d = int(f[2:-1])
                s = G.jacobi(d, N)                     # computable without the factors
                g = torus_factor(N, d, N - s, rng)
            else:  # D3: Fermat pass-rate >= 1/3: lambda | 6 (N - 1)
                g = miller_factor(N, 6 * (N - 1), rng)
            if g and 1 < g < N and N % g == 0:
                stats[f][1] += 1
                if f == "K1":
                    stats[f][2] += full_factor(N, N - 1, rng) == sorted(ps)
    for f in FAMS:
        extra = f"  (complete factorisation: {stats[f][2]})" if f == "K1" else ""
        print(f"   {f:<7} certificates {stats[f][0]:>6}, factored from the certificate alone: {stats[f][1]:>6}{extra}")
    # Chernick numbers
    print("   Chernick (6k+1)(12k+1)(18k+1), three primes, Carmichael; factor from N - 1 only:")
    for bits in (128, 256, 512, 1024):
        kb = (bits - 11) // 3
        while True:
            k = rng.getrandbits(kb) | (1 << (kb - 1))
            ps = (6 * k + 1, 12 * k + 1, 18 * k + 1)
            if all(isprime(p) for p in ps):      # BPSW; flint's is_prime proves primality (slow here)
                break
        N = prod(ps)
        t = time.time()
        fs = full_factor(N, N - 1, rng)
        print(f"     {N.bit_length():>5}-bit N: complete factorisation recovered from N - 1 alone: "
              f"{fs == sorted(ps)}  ({1000 * (time.time() - t):.1f} ms)")
    # epsilon version on semiprimes q = 2p - 1 (Fermat pass rate (p-1)(2p-2)... = 1/2)
    print("   pass-rate version: semiprimes N = p(2p-1) have Fermat pass rate 1/2; lambda | 2(N-1):")
    ok = 0
    for _ in range(20):
        while True:
            p = G.random_prime(256, rng)
            if isprime(2 * p - 1):
                break
        N = p * (2 * p - 1)
        lam_ok = (2 * (N - 1)) % ((p - 1) * (2 * p - 2) // gcd(p - 1, 2 * p - 2)) == 0
        g = miller_factor(N, 2 * (N - 1), rng)
        ok += bool(lam_ok and g in (p, 2 * p - 1))
    print(f"     factored {ok}/20 (512-bit N)")


if __name__ == "__main__":
    args = sys.argv[1:] or ["B", "C", "F"]
    if args[0] == "C":
        X = int(float(args[1])) if len(args) > 1 else 10 ** 11
        trip, pairs = part_c(X)
    elif args[0] == "B":
        part_b()
    elif args[0] == "F":
        part_f()
    else:
        part_b()
        trip, pairs = part_c(10 ** 11)
        part_f(trip)
