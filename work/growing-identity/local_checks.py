"""local_checks.py -- checks of the local structure of growing-shape identities.

Part V  Local-verdict lemma.  For N = p*m and a program built from ring
        operations and powers g^P(N) (P with non-negative integer coefficients)
        in (Z/N)[X]/(X^r - 1), the reduction mod p equals the same program in
        F_p[X]/(X^r - 1) with every g^P(N) replaced by prod_i sigma_{p^i}(g)^(e_i m^i),
        where P(x) = sum_i e_i x^i.  Random programs, random 40-bit pq and pqr.
Part D  Boundary.  The zero tests [X^N = X^j mod (N, X^r - 1)], r prime <= R, give
        N mod r, hence N by CRT once prod r > N.  Also: one zero test in
        (Z/N)[X]/(Phi_r) decides any congruence predicate "N mod r in J".
Part S  Where the fixed-shape construction stops: bit size of the period
        T_l = l^ord_r(l) - 1 that the auxiliary prime s' of Theorem 1 (semiprime-
        identity.md) must be congruent to 1 modulo, for AKS-shape r.
Part R  Rarity of introspection.  In F_p[X]/(X^r - 1), with o = ord(X + 1), the
        number of m in a window of length L with (X+1)^m = X^m + 1 is at most
        r * ceil(L / o)  (Lemma C).  Exact counts against the bound.
Part X  Cross-characteristic primality probe.  Exact local truth tables, for
        m in [2, M], of ~400 local identities in F_p[X]/(X^r - 1) (introspection,
        twisted, Frobenius-twisted, trace, Legendre-of-trace) for several (p, r);
        score = pass rate on prime m minus pass rate on m = q1 q2 (both > 7, m
        coprime to 210 p r (p^d - 1)).  Reports the largest |score| against the null sd.

Run:  python3 local_checks.py [V D S R X]     (default: all, ~4 min; Part D's 1024-bit case
      takes ~2.5 min of that)
"""
import sys
import time
import random
from math import gcd, isqrt, log2, floor, prod

import numpy as np
import flint
import glib as G


# ------------------------------------------------------------------ Part V
def part_v(trials=300):
    print("== Part V: local-verdict lemma (twisted exponent form)")
    rng = random.Random(1)
    bad = 0
    checked = 0
    for t in range(trials):
        k = rng.choice((2, 3))
        ps = [G.random_prime(40 // k, rng) for _ in range(k)]
        if len(set(ps)) < k:
            continue
        N = prod(ps)
        r = rng.choice([5, 7, 11, 13, 17, 19, 23])
        if any(p % r == 0 for p in ps):
            continue
        R = G.Ring(N, r)
        # random program: sum of J terms, each a product of powers g^P(N)
        terms = []
        for _ in range(rng.randrange(1, 4)):
            c = rng.randrange(-3, 4)
            factors = []
            for _ in range(rng.randrange(1, 3)):
                g = [rng.randrange(0, 5) for _ in range(rng.randrange(2, 4))]
                if not any(g[1:]):
                    g[1] = 1
                P = [rng.randrange(0, 3) for _ in range(rng.randrange(1, 4))]  # e_0 + e_1 x + e_2 x^2
                if not any(P):
                    P[0] = 1
                factors.append((g, P))
            terms.append((c, factors))
        # global
        tot = R.elem([0])
        for c, factors in terms:
            w = R.elem([c])
            for g, P in factors:
                e = sum(ei * N ** i for i, ei in enumerate(P))
                w = R.mul(w, R.pow(R.elem(g), e))
            tot = tot + w
        glob = [x % ps[0] for x in R.coeffs(tot)]
        # local at p = ps[0], cofactor m
        p = ps[0]
        m = N // p
        L = G.Ring(p, r)
        loc = L.elem([0])
        for c, factors in terms:
            w = L.elem([c])
            for g, P in factors:
                for i, ei in enumerate(P):
                    if ei:
                        gi = L.sigma(L.elem(g), pow(p, i, r))   # g^(p^i) = sigma_{p^i}(g) in char p
                        w = L.mul(w, L.pow(gi, ei * m ** i))
            loc = loc + w
        locc = L.coeffs(loc)
        checked += 1
        bad += glob != locc
    print(f"   {checked} random programs on random pq / pqr (40-bit): mismatches {bad}")


# ------------------------------------------------------------------ Part D
def part_d():
    print("== Part D: growing shapes read N (boundary lemma)")
    rng = random.Random(2)
    for n in (64, 256, 1024):
        N = rng.getrandbits(n) | (1 << (n - 1)) | 1
        M, res, R = 1, 0, 0
        t = time.time()
        for r in G.SMALL_PRIMES:
            if M > N:
                break
            if N % r == 0:
                continue
            Rg = G.Ring(N, r)
            XN = Rg.pow(Rg.elem([0, 1]), N)
            # X^N is a monomial X^j; the zero test of X^N - X^j certifies N = j mod r
            c = Rg.coeffs(XN)
            j = next(i for i, v in enumerate(c) if v)
            assert (XN - Rg.X_pow(j)).is_zero()
            # CRT
            res = res + M * ((j - res) * pow(M, -1, r) % r)
            M *= r
            R = r
        print(f"   {n:>5}-bit N: zero tests over primes r <= {R} recover N exactly: {res == N}  "
              f"({time.time() - t:.1f} s)")
    # single zero test for a congruence predicate, in (Z/N)[X]/(Phi_r)
    N = G.random_prime(31, rng) * G.random_prime(31, rng)
    r = 13
    J = {1, 4, 9}
    ctx = flint.nmod_poly
    Phi = ctx([1] * r, N)
    Xp = ctx([0, 1], N).pow_mod(N, Phi)
    acc = ctx([1], N)
    for c in sorted(J):
        # S_c = sum_k (X^N * X^-c)^k = r * [N = c mod r]  (a constant)
        y = (Xp * ctx([0] * ((r - c) % r) + [1], N)) % Phi
        S = ctx([0], N)
        yk = ctx([1], N)
        for _ in range(r):
            S = S + yk
            yk = (yk * y) % Phi
        acc = (acc * (S - ctx([r], N))) % Phi     # zero iff some indicator is 1
    print(f"   one zero test in (Z/N)[X]/(Phi_13): 'N mod 13 in {sorted(J)}' -> {acc.is_zero()}, "
          f"truth {N % r in J}")


# ------------------------------------------------------------------ Part S
def part_s():
    print("== Part S: period sizes that the fixed-shape fooling-pair construction needs")
    rng = random.Random(3)
    for bits in (48, 64, 128):
        s = G.random_prime(bits // 2, rng)
        t = G.random_prime(bits // 2, rng)
        N = s * t
        for regime, B in (("mod", floor(log2(N))), ("aks", floor(log2(N) ** 2))):
            r = G.aks_shape(N, B)
            ds, dt = G.ord_mod(s % r, r), G.ord_mod(t % r, r)
            bits_T = ds * log2(s) + dt * log2(t)      # log2 of (s^ds - 1)(t^dt - 1), upper bound for lcm
            print(f"   {bits:>4}-bit N, regime {regime:<3}: r = {r:>6}, ord_r(s) = {ds:>6}, ord_r(t) = {dt:>6}; "
                  f"s' must be 1 mod a number of up to ~{bits_T:,.0f} bits (N has {N.bit_length()})")


# ------------------------------------------------------------------ Part R
def order_in_ring(p, r, a=1):
    """order of X + a in (F_p[X]/(X^r - 1))^x, via the factorisation of X^r - 1 mod p."""
    from sympy import factorint
    f = flint.nmod_poly([p - 1] + [0] * (r - 1) + [1], p)
    _, facs = f.factor()
    o = 1
    for h, e in facs:
        d = h.degree()
        g = flint.nmod_poly([a, 1], p) % h
        if g.is_zero():
            return None
        n = p ** d - 1
        ordv = n
        for q, k in factorint(n).items():
            for _ in range(k):
                if g.pow_mod(ordv // q, h).is_one():
                    ordv //= q
                else:
                    break
        o = G.lcm(o, ordv)
    return o


def part_r():
    print("== Part R: rarity of introspection, count vs bound r * ceil(L / o)")
    cases = [(101, 5), (101, 7), (103, 7), (107, 11), (109, 13), (113, 7), (131, 3)]
    Lmax = 400000
    for p, r in cases:
        d = G.ord_mod(p % r, r)
        o = order_in_ring(p, r)
        Rg = G.Ring(p, r)
        g = Rg.elem([1, 1])
        h = Rg.elem([1])
        hits = []
        rhs = [Rg.X_pow(c) + Rg.elem([1]) for c in range(r)]
        for m in range(1, Lmax + 1):
            h = Rg.mul(h, g)
            if h == rhs[m % r]:
                hits.append(m)
        # worst window of length L = min(o, Lmax)
        L = min(o, Lmax)
        arr = np.array(hits, dtype=np.int64)
        worst = 0
        if len(arr):
            j = np.searchsorted(arr, arr + L, side="left")
            worst = int((j - np.arange(len(arr))).max())
        bound = r * -(-L // o)
        print(f"   p={p:>4} r={r:>3} d=ord_r(p)={d:>2} o=ord(X+1)={o:>16}  introspective m <= {Lmax}: "
              f"{len(hits):>6}; worst window of length {L}: {worst:>5} <= bound {bound}")


# ------------------------------------------------------------------ Part X
def part_x(M=200000):
    print(f"== Part X: cross-characteristic primality probe, local identities, m in [2, {M}]")
    spf = G.spf_sieve(M + 10)
    cases = [(101, 5), (101, 3), (101, 7), (103, 13), (1009, 7), (10007, 5)]
    rng = np.random.default_rng(5)
    for p, r in cases:
        t0 = time.time()
        d = G.ord_mod(p % r, r)
        ms = np.arange(M + 1)
        # labels: prime m, m = q1 q2 with q1, q2 > 7, everything coprime to 210 p r and to
        # the period T = p^d - 1 of the local verdicts (a prime factor of T dividing m is
        # trial division, which the fixed-shape theory already allows: first run of this
        # probe found z = 7.8 at (p, r) = (101, 3) from m = 0 mod 17, 17 | 101^2 - 1)
        Tper = p ** d - 1
        is_p = np.zeros(M + 1, bool)
        is_q = np.zeros(M + 1, bool)
        for m in range(11, M + 1):
            if gcd(m, 210 * p * r * Tper) != 1:
                continue
            f = G.factorize(m, spf)
            Om = sum(f.values())
            if Om == 1:
                is_p[m] = True
            elif Om == 2 and len(f) == 2:
                is_q[m] = True
        nP, nQ = int(is_p.sum()), int(is_q.sum())
        Rg = G.Ring(p, r)
        gens = [[a, 1] for a in range(1, 11)] + [[a, 0, 1] for a in range(1, 6)] + [[a, 1, 1] for a in range(1, 6)]
        units = [k for k in range(1, r) if gcd(k, r) == 1]
        leg = np.array([0] + [1 if pow(x, (p - 1) // 2, p) == 1 else -1 for x in range(1, p)], dtype=np.int8)
        scores = []
        tautologies = 0
        contains_all_primes = 0
        for gco in gens:
            g = Rg.elem(gco)
            # powers g^m for m = 0..M as an (M+1, r) array
            P = np.zeros((M + 1, r), dtype=np.int64)
            h = Rg.elem([1])
            for m in range(M + 1):
                c = Rg.coeffs(h)
                P[m, :len(c)] = c
                h = Rg.mul(h, g)
            sig = np.array([Rg.coeffs(Rg.sigma(g, k)) for k in range(r)], dtype=np.int64)   # g(X^k)
            pinv = pow(p, -1, r) if gcd(p, r) == 1 else 1
            tests = {}
            # introspection and twisted introspection: g^m = sigma_{k m}(g)
            for k in units:
                idx = (k * ms) % r
                tests[f"tw{k}"] = np.all(P == sig[idx], axis=1)
            for lab, k in (("frob+", p % r), ("frob-", pinv)):
                idx = (k * ms) % r
                tests[lab] = np.all(P == sig[idx], axis=1)
            # trace (constant coefficient) and its Legendre symbol
            idx = ms % r
            tests["trace"] = P[:, 0] == sig[idx][:, 0]
            tests["legtr"] = leg[P[:, 0] % p] == leg[sig[idx][:, 0] % p]
            for name, S in tests.items():
                S = S.copy()
                S[:2] = False
                a = S[is_p].mean() if nP else 0
                b = S[is_q].mean() if nQ else 0
                rho = S[is_p | is_q].mean()
                sd = np.sqrt(max(rho * (1 - rho), 1e-12) * (1 / nP + 1 / nQ))
                scores.append((abs(a - b) / sd if sd > 0 else 0.0, a - b, a, b, f"{gco}:{name}"))
                if a == 1.0 and b == 1.0:
                    tautologies += 1
                elif a == 1.0:
                    contains_all_primes += 1
        scores.sort(reverse=True)
        z, diff, a, b, name = scores[0]
        regime = "periodic: p^d <= M" if p ** d <= M else "aperiodic: p^d > M"
        print(f"   p={p:>5} r={r:>2} d={d} ({regime}): {len(scores)} identities, primes={nP}, q1q2={nQ}; "
              f"max |z| = {z:.2f} ({name}: {a:.4f} vs {b:.4f}); "
              f"pass all primes and all q1q2: {tautologies}; all primes but not all q1q2: {contains_all_primes}  "
              f"({time.time() - t0:.0f} s)")
        zs = np.array([s[0] for s in scores])
        print(f"      |z| > 3: {int((zs > 3).sum())} of {len(zs)} (about {0.0027 * len(zs):.1f} expected under the null)")


if __name__ == "__main__":
    args = sys.argv[1:] or ["V", "D", "S", "R", "X"]
    for a in args:
        {"V": part_v, "D": part_d, "S": part_s, "R": part_r, "X": part_x}[a]()
