#!/usr/bin/env python3
"""Quick checks for ideas/rerun-complexity.md (standard library only, about 20 s).

Labels follow the subsections of the note (K1a-K1f, K2, K3).

K1a  QR density among Jacobi(+1) units is 2^(1-omega)
K1b  small primes <= 2 ln^2 N give codim(QR kernel) = omega; incremental QR-oracle algorithm, query count
K1c  (Jacobi, QR) has the same law on pq and p^2 q (QR is blind to multiplicity)
K1d  "every small prime is an N-th power residue mod N"  <=>  gcd(N, phi(N)) = 1
K1e  d(N^k), k = 0..K, interpolates prod(1 + e_i k): degree = omega, linear coefficient = Omega
K1f  SEMIPRIME from lambda(N) plus prime factors <= N^(1/4), exhaustive below LIM
K2   torus liars: |{a in T(Z/N) : a^(N - (D/N)) = 1}| = h^2, h = gcd(p - e_p, q - e_q)  (brute force),
     and the semiprimes passing the torus Korselt test are exactly twin-type pairs; p^2 q never passes
K3   |ker x -> x^N| on (Z/N)^* is (N/rad N) G and on (Z/N^2)^* is N G (brute force)

These check algebra and reductions at small sizes. They are not evidence about the complexity of omega.
"""
import math
import random
import sys
import time

LIM = 10**6


def sieve_spf(n):
    spf = list(range(n + 1))
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


SPF = sieve_spf(LIM)


def factor(n):
    f = {}
    while n > 1:
        p = SPF[n]
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


def is_prime(n):
    return n > 1 and SPF[n] == n


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def primes_upto(b):
    return [x for x in range(2, b + 1) if is_prime(x)]


def ok(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    return cond


# ---------------------------------------------------------------- K1a
def k1a():
    bad = 0
    tested = 0
    for N in range(15, 3000, 2):
        f = factor(N)
        if len(f) < 2 or all(e % 2 == 0 for e in f.values()):
            continue  # skip prime powers and perfect squares
        squares = {x * x % N for x in range(N) if math.gcd(x, N) == 1}
        j1 = qr = 0
        for a in range(1, N):
            if math.gcd(a, N) != 1:
                continue
            if jacobi(a, N) == 1:
                j1 += 1
                qr += a in squares
        tested += 1
        if qr * 2 ** (len(f) - 1) != j1:
            bad += 1
    ok("K1a  P(QR | Jacobi=+1) = 2^(1-omega), odd non-square N < 3000", bad == 0, f"{tested} N, {bad} mismatches")

    # joint law of (Jacobi, QR) on pq versus p^2 q, exact counts
    same = 0
    pairs = 0
    for p in [3, 5, 7, 11, 13]:
        for q in [5, 7, 11, 13, 17, 19, 23]:
            if p == q:
                continue
            laws = []
            for N in (p * q, p * p * q):
                squares = {x * x % N for x in range(N) if math.gcd(x, N) == 1}
                cnt = {}
                tot = 0
                for a in range(1, N):
                    if math.gcd(a, N) == 1:
                        key = (jacobi(a, N), a in squares)
                        cnt[key] = cnt.get(key, 0) + 1
                        tot += 1
                laws.append({k: v / tot for k, v in cnt.items()})
            pairs += 1
            same += all(abs(laws[0].get(k, 0) - laws[1].get(k, 0)) < 1e-12 for k in set(laws[0]) | set(laws[1]))
    ok("K1c  (Jacobi, QR) law identical on pq and p^2 q", same == pairs, f"{same}/{pairs} pairs")


# ---------------------------------------------------------------- K1b
def k1b(nmax=200000):
    tested = mism = maxq = 0
    totq = 0
    for N in range(101, nmax, 2):
        B = int(2 * math.log(N) ** 2)
        f = factor(N)
        if min(f) <= B or math.isqrt(N) ** 2 == N:
            continue  # trial division up to B already decides these
        ps = list(f)
        gens = primes_upto(B)
        # Legendre vector of each generator, as an omega-bit mask (bit i set <=> (l/p_i) = -1)
        vec = []
        for l in gens:
            m = 0
            for i, p in enumerate(ps):
                if legendre(l, p) == -1:
                    m |= 1 << i
            vec.append(m)
        # rank over F_2 of the masks = codim of the QR kernel
        basis = []
        for v in vec:
            for b in basis:
                v = min(v, v ^ b)
            if v:
                basis.append(v)
        rank = len(basis)
        # incremental QR-oracle algorithm, stops at rank 3 (enough for SEMIPRIME's omega test)
        S = []  # masks of chosen representatives
        q = 0
        for v in vec:
            if len(S) == 3:
                break
            span = [0]
            for s in S:
                span += [x ^ s for x in span]
            inside = False
            for s in span:
                q += 1  # one QR query on the product (generator * subset product)
                if v ^ s == 0:  # QR oracle: product is a square mod N iff all Legendre symbols are +1
                    inside = True
                    break
            if not inside:
                S.append(v)
        tested += 1
        totq += q
        maxq = max(maxq, q)
        if rank != len(f) or len(S) != min(len(f), 3):
            mism += 1
    ok("K1b  primes <= 2 ln^2 N give codim = omega; incremental QR algorithm finds min(omega,3)",
       mism == 0, f"{tested} odd non-square N < {nmax} with no factor <= 2ln^2 N; max {maxq} QR queries, mean {totq / tested:.1f}")


# ---------------------------------------------------------------- K1d
def nth_power_residue(a, N, f):
    for p, e in f.items():
        M = p ** (e - 1) * (p - 1)
        if pow(a, M // math.gcd(N, M), p ** e) != 1:
            return False
    return True


def k1d():
    # generators: primes l <= 2 ln^2 N with l coprime to N (Bach's bound is about units)
    def run(rng, rough):
        tested = mism = 0
        sqf_bad = sqf_total = nonsqf = nonsqf_caught = 0
        for N in rng:
            B = int(2 * math.log(N) ** 2)
            f = factor(N)
            if rough and min(f) <= B:
                continue
            phi = 1
            for p, e in f.items():
                phi *= p ** (e - 1) * (p - 1)
            gens = [l for l in primes_upto(B) if N % l]
            all_nth = all(nth_power_residue(l, N, f) for l in gens)
            coprime = math.gcd(N, phi) == 1
            tested += 1
            mism += all_nth != coprime
            if len(f) >= 2 and all(e == 1 for e in f.values()):
                sqf_total += 1
                sqf_bad += not coprime
            if any(e > 1 for e in f.values()):
                nonsqf += 1
                nonsqf_caught += not all_nth
        return tested, mism, sqf_bad, sqf_total, nonsqf, nonsqf_caught

    t, m, sb, st, ns, nc = run(range(101, 100000, 2), rough=False)
    ok("K1d  all small units are N-th power residues  <=>  gcd(N, phi(N)) = 1  (all odd N)", m == 0,
       f"{t} odd N in [101, 10^5); non-squarefree flagged {nc}/{ns}; squarefree composites outside the slice {sb}/{st}")
    t, m, sb, st, ns, nc = run(range(150001, LIM, 2), rough=True)
    ok("K1d  same, rough N (no prime factor <= 2 ln^2 N)", m == 0,
       f"{t} N in (1.5e5, 1e6); squarefree composites outside the slice {sb}/{st}")


# ---------------------------------------------------------------- K1e
def k1e(nmax=20000):
    from fractions import Fraction
    bad = 0
    for N in range(2, nmax):
        es = list(factor(N).values())
        K = len(es) + 2
        vals = []
        for k in range(K + 1):
            d = 1
            for e in es:
                d *= k * e + 1
            vals.append(d)
        # Newton interpolation on k = 0..K, then expand to monomial coefficients
        diffs = [Fraction(v) for v in vals]
        coef_newton = []
        for i in range(K + 1):
            coef_newton.append(diffs[0])
            diffs = [(diffs[j + 1] - diffs[j]) for j in range(len(diffs) - 1)]
        poly = [Fraction(0)] * (K + 2)
        basis = [Fraction(1)]  # prod_{j<i} (k - j)
        for i, c in enumerate(coef_newton):
            for t, b in enumerate(basis):
                poly[t] += c * b / math.factorial(i)
            nb = [Fraction(0)] * (len(basis) + 1)
            for t, b in enumerate(basis):
                nb[t + 1] += b
                nb[t] -= i * b
            basis = nb
        deg = max(t for t, c in enumerate(poly) if c != 0)
        if deg != len(es) or poly[1] != sum(es):
            bad += 1
    ok("K1e  d(N^k), k <= omega+2, interpolates to degree omega with linear coefficient Omega", bad == 0,
       f"N < {nmax}, {bad} mismatches")


# ---------------------------------------------------------------- K1f
def k1f(nmax=LIM):
    bad = 0
    for N in range(2, nmax):
        f = factor(N)
        Om = sum(f.values())
        lam = -1 if Om % 2 else 1
        r = round(N ** 0.25)
        while r ** 4 > N:
            r -= 1
        while (r + 1) ** 4 <= N:
            r += 1
        small = sum(e for p, e in f.items() if p <= r)  # what Pollard-Strassen up to N^(1/4) would strip
        M = N
        for p, e in f.items():
            if p <= r:
                M //= p ** e
        if small >= 3:
            dec = False
        elif small == 2:
            dec = M == 1
        elif small == 1:
            dec = is_prime(M)
        else:  # every prime factor exceeds N^(1/4), so Omega <= 3
            dec = (not is_prime(N)) and lam == 1 and N > 1
        bad += dec != (Om == 2)
    ok("K1f  SEMIPRIME = lambda(N) + prime factors <= N^(1/4) + primality", bad == 0, f"all 2 <= N < {nmax}")


# ---------------------------------------------------------------- K2
def torus_mul(a, b, D, N):
    return ((a[0] * b[0] + D * a[1] * b[1]) % N, (a[0] * b[1] + a[1] * b[0]) % N)


def torus_pow(a, e, D, N):
    r = (1, 0)
    while e:
        if e & 1:
            r = torus_mul(r, a, D, N)
        a = torus_mul(a, a, D, N)
        e >>= 1
    return r


def k2():
    # (a) brute force on small pq
    bad = cases = 0
    small = [3, 5, 7, 11, 13, 17, 19]
    for i, p in enumerate(small):
        for q in small[i + 1:]:
            N = p * q
            for D in (2, 3, 5, 6, 7, 10, -1, -3):
                if math.gcd(abs(D), N) != 1 or D % N == 0:
                    continue
                ep, eq = legendre(D, p), legendre(D, q)
                E = N - ep * eq
                T = [(x, y) for x in range(N) for y in range(N) if (x * x - D * y * y - 1) % N == 0]
                liars = sum(torus_pow(a, E, D, N) == (1, 0) for a in T)
                h = math.gcd(p - ep, q - eq)
                cases += 1
                bad += (len(T) != (p - ep) * (q - eq)) or (liars != h * h)
    ok("K2a  torus T(Z/pq) has (p-e_p)(q-e_q) points and h^2 liars, h = gcd(p-e_p, q-e_q)", bad == 0,
       f"{cases} (N, D) cases, brute force")

    # (b) which semiprimes pass the torus Korselt test (exponent N - (D/N)), via the cyclic-group count
    nmax = 200000
    viol = passes = twin_pred = 0
    p2q_pass = 0
    for D in (-1, 2, 3, 5, -3, 7, -7, 11):
        for N in range(15, nmax, 2):
            f = factor(N)
            if sum(f.values()) != 2 and not (sum(f.values()) == 3 and len(f) == 2):
                continue
            if any(abs(D) % p == 0 for p in f):
                continue
            if len(f) == 2 and all(e == 1 for e in f.values()):
                p, q = sorted(f)
                ep, eq = legendre(D, p), legendre(D, q)
                E = N - ep * eq
                full = E % (p - ep) == 0 and E % (q - eq) == 0
                pred = (p - ep) == (q - eq)
                passes += full
                twin_pred += pred
                viol += full != pred
            elif len(f) == 2:  # p^2 q
                (p, e1), (q, e2) = sorted(f.items(), key=lambda t: -t[1])
                ep, eq = legendre(D, p), legendre(D, q)
                E = N - eq  # (D/N) = (D/p)^2 (D/q)
                full = E % (p * (p - ep)) == 0 and E % (q - eq) == 0
                p2q_pass += full
    ok("K2b  torus Korselt passes pq  <=>  p - e_p = q - e_q (twin-type); never passes p^2 q",
       viol == 0 and p2q_pass == 0, f"N < {nmax}, 8 values of D: {passes} passing pq, all twin-type; p^2 q passes: {p2q_pass}")

    # (c) census below 10^6: torus Korselt with the patch "N + 1 is not a perfect square"
    report = []
    clean = True
    for D in (-1, 2, 3, 5):
        by_omega = {}
        for N in range(15, LIM, 2):
            f = factor(N)
            if len(f) < 2 or any(abs(D) % p == 0 for p in f):
                continue
            if any(e > 1 for e in f.values()):
                continue  # the p-part of T(Z/p^e) is never killed (p does not divide N - (D/N))
            eps = {p: legendre(D, p) for p in f}
            sgn = 1
            for p in f:
                sgn *= eps[p]
            E = N - sgn
            if all(E % (p - eps[p]) == 0 for p in f):
                s = math.isqrt(N + 1)
                patched = s * s != N + 1
                k = sum(f.values())
                by_omega.setdefault(k, [0, 0])
                by_omega[k][0] += 1
                by_omega[k][1] += patched
                if k == 2 and patched:
                    clean = False
        report.append(f"D={D}: " + ", ".join(f"Omega={k}: {v[0]} pass ({v[1]} after patch)" for k, v in sorted(by_omega.items())))
    ok("K2c  torus Korselt + 'N+1 not a square' never accepts Omega = 2 (N < 10^6)", clean, "; ".join(report))


# ---------------------------------------------------------------- K3
def image_size(N, mod):
    units = [x for x in range(mod) if math.gcd(x, N) == 1]
    return len(units), len({pow(x, N, mod) for x in units})


def k3(nmax=180):
    bad = 0
    tested = 0
    for N in range(3, nmax, 2):
        f = factor(N)
        rad = math.prod(f)
        G = math.prod(math.gcd(N, p - 1) for p in f)
        u1, i1 = image_size(N, N)
        u2, i2 = image_size(N, N * N)
        k1, k2_ = u1 // i1, u2 // i2
        tested += 1
        bad += (k1 != (N // rad) * G) or (k2_ != N * G) or (k2_ // k1 != rad)
    ok("K3   |ker x^N| = (N/rad N) G on (Z/N)^*, N G on (Z/N^2)^*; ratio rad(N)", bad == 0,
       f"odd N < {nmax}, brute force")


if __name__ == "__main__":
    t0 = time.time()
    random.seed(1)
    for fn in (k1a, k1b, k1d, k1e, k1f, k2, k3):
        t = time.time()
        fn()
        print(f"      ({time.time() - t:.1f} s)")
    print(f"total {time.time() - t0:.1f} s")
