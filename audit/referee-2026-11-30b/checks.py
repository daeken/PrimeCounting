#!/usr/bin/env python3
"""Independent referee checks for audit/referee-2026-11-30b.md (PRs #48-#54).

Standard library only. Every check here was written from the statements in the notes, not from
the notes' own scripts, and brute-forces the object wherever that is feasible (permutation signs by
cycle counting, conic point counts by enumeration, group exponents by exhausting the group).

Run from the repository root or from this directory:

    python3 audit/referee-2026-11-30b/checks.py          # about one minute

Lines tagged CHECK confirm a claim. Lines tagged COUNTEREXAMPLE exhibit an input on which a claim,
as worded somewhere in the repository, fails; the report says which wording and how to fix it.
"""
import itertools
import math
import random
import sys
import time

RNG = random.Random(20261130)
RESULTS = []
T0 = time.time()


def report(tag, ok, msg, kind="CHECK"):
    RESULTS.append((kind, ok))
    status = "PASS" if ok else "FAIL"
    print(f"[{kind} {status}] {tag}: {msg}", flush=True)


# ------------------------------------------------------------------ helpers
def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return [i for i, f in enumerate(flags) if f]


PRIMES = sieve(2_100_000)
PRIME_SET = set(PRIMES[:20000])


def factor(n):
    out = {}
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def is_prime(n):
    if n < 2:
        return False
    for p in PRIMES[:30]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in PRIMES[:16]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rand_prime(lo, hi, cond=lambda k: True):
    while True:
        k = RNG.randrange(lo, hi)
        if is_prime(k) and cond(k):
            return k


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    res = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def perm_sign(perm):
    n = len(perm)
    seen = bytearray(n)
    cycles = 0
    for i in range(n):
        if not seen[i]:
            cycles += 1
            j = i
            while not seen[j]:
                seen[j] = 1
                j = perm[j]
    return -1 if (n - cycles) % 2 else 1


def is_perm(perm):
    return len(set(perm)) == len(perm)


def mu(n):
    f = factor(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def liouville(n):
    return (-1) ** sum(factor(n).values())


def carmichael(n):
    lam = 1
    for p, e in factor(n).items():
        if p == 2:
            t = 1 if e == 1 else 2 if e == 2 else 2 ** (e - 2)
        else:
            t = p ** (e - 1) * (p - 1)
        lam = lam * t // math.gcd(lam, t)
    return lam


def ndiv(n):
    return math.prod(e + 1 for e in factor(n).values())


def chi4(n):
    return 1 if n % 4 == 1 else -1


def squarefree(n):
    return all(e == 1 for e in factor(n).values())


# ================================================================== permutation-sign.md (PR #49)
def check_permutation_sign():
    print("\n== permutation-sign.md ==")
    # Lemma 1.2 (Lerch): sign of t -> kt on Z/m
    bad = 0
    cnt = 0
    for m in range(2, 201):
        for k in range(1, 2 * m + 2, 2):
            if math.gcd(k, m) != 1:
                continue
            s = perm_sign([(k * t) % m for t in range(m)])
            if m % 2:
                want = jacobi(k, m)
            elif m % 4 == 2:
                want = 1
            else:
                want = chi4(k)
            cnt += 1
            bad += s != want
    report("Lemma 1.2 (Lerch)", bad == 0, f"{cnt} pairs (m <= 200), {bad} failures")

    # Thm 2.1 / Cor 2.2: power map on odd squarefree N
    bad = cnt = 0
    for N in range(3, 1200, 2):
        if not squarefree(N):
            continue
        lam = carmichael(N)
        f = factor(N)
        w1 = sum(1 for p in f if p % 4 == 1)
        ks = [k for k in range(3, 42, 2) if math.gcd(k, lam) == 1][:6]
        ks.append(rand_prime(N + 1, 4 * N + 20))
        for k in ks:
            perm = [pow(x, k, N) for x in range(N)]
            s = perm_sign(perm)
            cnt += 1
            if s != (-1) ** (w1 * ((k - 1) // 2)):
                bad += 1
            if k % 4 == 3:
                s2 = perm_sign([(-y) % N for y in perm])
                bad += s2 != mu(N)
    report("Thm 2.1 / Cor 2.2 (x^k, -x^k on odd squarefree N)", bad == 0,
           f"{cnt} (N, k) pairs, N < 1200; sign = (-1)^(w1(k-1)/2) and -x^k gives mu(N); {bad} failures")

    # Thm 3.1 / Cor 3.2: layered map and involution on all odd N
    bad = cnt = 0
    for N in range(3, 1200, 2):
        lam = carmichael(N)
        ks = [k for k in (3, 5, 7, 11, 13, 19, 23) if math.gcd(k, lam) == 1][:3]
        ks.append(rand_prime(N + 1, 4 * N + 20, lambda k: k % 4 == 3))
        iota = [0] * N
        for x in range(1, N):
            g = math.gcd(x, N)
            m = N // g
            iota[x] = g * (pow(x // g, -1, m) if m > 1 else 0)
        fix = sum(1 for x in range(N) if iota[x] == x)
        target = liouville(N) * chi4(N)
        if fix != ndiv(N * N) or perm_sign(iota) != target:
            bad += 1
        for k in ks:
            sig = [0] * N
            for x in range(1, N):
                g = math.gcd(x, N)
                m = N // g
                sig[x] = g * (pow(x // g, k, m) if m > 1 else 0)
            if not is_perm(sig):
                bad += 1
                continue
            s = perm_sign(sig)
            cnt += 1
            want = target if k % 4 == 3 else 1
            bad += s != want
            if k % 4 == 3:
                bad += perm_sign([(-y) % N for y in sig]) != liouville(N)
    report("Thm 3.1 / Cor 3.2 (layered sigma_k, involution, every odd N)", bad == 0,
           f"{cnt} (N, k) pairs, all odd N < 1200: Fix = d(N^2), sign = lambda(N)(-1/N), -sigma_k gives lambda(N); {bad} failures")

    # Thm 4.1: Redei functions
    def qpow(x, k, a, N):  # (x + t)^k in (Z/N)[t]/(t^2 - a) -> (A, B)
        rA, rB = 1, 0
        bA, bB = x % N, 1
        while k:
            if k & 1:
                rA, rB = (rA * bA + a * rB * bB) % N, (rA * bB + rB * bA) % N
            bA, bB = (bA * bA + a * bB * bB) % N, (2 * bA * bB) % N
            k >>= 1
        return rA, rB
    bad = cnt = 0
    for N in range(3, 400, 2):
        if not squarefree(N):
            continue
        for a in (-1, 2, 3, 5, -3, 6):
            if math.gcd(N, a) != 1:
                continue
            k = rand_prime(N + 2, 4 * N + 20, lambda k: k % 4 == 3)
            perm = []
            ok = True
            for x in range(N):
                A, B = qpow(x, k, a, N)
                if math.gcd(B, N) != 1:
                    ok = False
                    break
                perm.append(A * pow(B, -1, N) % N)
            if not ok or not is_perm(perm):
                bad += 1
                continue
            cnt += 1
            bad += perm_sign(perm) != mu(N) * jacobi(-a, N)
    report("Thm 4.1 (Redei R_k(x, a))", bad == 0, f"{cnt} (N, a, k) cases: sign = mu(N)(-a/N); {bad} failures")

    # Thm 4.2: power map on etale algebras (Z/N)[x]/(f)
    def polymulmod(u, v, f, N):
        n = len(f) - 1  # f monic, coefficient list low->high, length n+1
        prod = [0] * (2 * n - 1)
        for i, ui in enumerate(u):
            if ui:
                for j, vj in enumerate(v):
                    prod[i + j] += ui * vj
        for d in range(2 * n - 2, n - 1, -1):
            c = prod[d] % N
            if c:
                for i in range(n):
                    prod[d - n + i] -= c * f[i]
        return [c % N for c in prod[:n]]

    def polypow(u, k, f, N):
        n = len(f) - 1
        r = [1] + [0] * (n - 1)
        b = list(u)
        while k:
            if k & 1:
                r = polymulmod(r, b, f, N)
            b = polymulmod(b, b, f, N)
            k >>= 1
        return r
    fams = [([1, 0, 1], -4), ([-1, -1, 1], 5), ([1, 1, 1], -3), ([-1, -1, 0, 1], -23), ([-2, 0, 0, 1], -108)]
    bad = cnt = 0
    for f, D in fams:
        n = len(f) - 1
        Ns = [N for N in range(3, 60 if n == 2 else 22, 2) if squarefree(N) and math.gcd(N, D) == 1]
        for N in Ns:
            k = rand_prime(N ** n + 1, 4 * N ** n + 50, lambda k: k % 4 == 3)
            elems = list(itertools.product(range(N), repeat=n))
            index = {e: i for i, e in enumerate(elems)}
            perm = [index[tuple(polypow(list(e), k, f, N))] for e in elems]
            if not is_perm(perm):
                bad += 1
                continue
            cnt += 1
            want = jacobi(D, N) * (mu(N) * chi4(N)) ** n
            bad += perm_sign(perm) != want
    report("Thm 4.2 (power maps on (Z/N)[x]/(f))", bad == 0,
           f"{cnt} (f, N) cases, rings up to {21**3} elements: sign = (D/N)(mu(N)(-1/N))^n; {bad} failures")

    # Prop 4.4: power map on (Z/N - 0)/+-1
    bad = cnt = 0
    for N in range(5, 600, 2):
        if not squarefree(N):
            continue
        lam = carmichael(N)
        f = factor(N)
        w1 = sum(1 for p in f if p % 4 == 1)
        w3 = sum(1 for p in f if p % 4 == 3)
        w18 = sum(1 for p in f if p % 8 == 1)
        h = (N - 1) // 2
        ks = [k for k in range(3, 30, 2) if math.gcd(k, lam) == 1][:3] + [rand_prime(N + 1, 4 * N + 20)]
        for k in ks:
            perm = []
            for x in range(1, h + 1):
                y = pow(x, k, N)
                y = min(y, N - y)
                perm.append(y - 1)
            if not is_perm(perm):
                bad += 1
                continue
            want = 1
            for p in f:
                if p % 4 == 3:
                    want *= jacobi(k, (p - 1) // 2)
            want *= chi4(k) ** (w18 + w1 * w3)
            cnt += 1
            bad += perm_sign(perm) != want
    report("Prop 4.4 (power map modulo +-1)", bad == 0, f"{cnt} (N, k) cases, N < 600; {bad} failures")

    # Thm 5.1 witnesses and Prop 6.3
    def dickson_perm(N, k, a):
        return [lucas_V(x, a, k, N) for x in range(N)]
    s1 = perm_sign([pow(x, 7, 983) for x in range(983)])
    s2 = perm_sign([pow(x, 7, 143) for x in range(143)])
    d1 = perm_sign(dickson_perm(13, 5, 1))
    d2 = perm_sign(dickson_perm(273, 5, 1))
    ok = (983 - 143) % 840 == 0 and s1 == -s2 and (273 - 13) % 20 == 0 and d1 == -d2
    report("Thm 5.1 witnesses", ok,
           f"x^7: sign(983) = {s1}, sign(11*13) = {s2}, 983 = 143 mod 840; D_5(x,1): sign(13) = {d1}, sign(3*7*13) = {d2}, 273 = 13 mod 20")
    bad = cnt = 0
    for N in range(3, 300, 2):
        if not squarefree(N):
            continue
        k = rand_prime(N + 1, 6 * N + 50, lambda k: k % 4 == 3 and math.gcd(N, k - 1) == 1)
        cnt += 1
        bad += perm_sign([pow(x, N, k) for x in range(k)]) != 1
    report("Prop 6.3 (swapped sign of x^N on Z/k is +1)", bad == 0, f"{cnt} cases; {bad} failures")


# ================================================================== Dickson signs (PR #54)
def lucas_V(P, Q, k, N):
    """D_k(P, Q) = V_k(P, Q) mod N, the Dickson polynomial of the second kind parameterization."""
    V0, V1, Qn = 2 % N, P % N, 1
    for bit in bin(k)[2:]:
        if bit == "1":
            V0, V1 = (V0 * V1 - P * Qn) % N, (V1 * V1 - 2 * Qn * Q) % N
            Qn = Qn * Qn % N * Q % N
        else:
            V0, V1 = (V0 * V0 - 2 * Qn) % N, (V0 * V1 - P * Qn) % N
            Qn = Qn * Qn % N
    return V0


def conic_count(N, a):
    """|{(x, y) in (Z/N)^2 : x^2 + a y^2 = 1}| by enumeration (histogram of a*y^2)."""
    hist = {}
    for y in range(N):
        v = a * y * y % N
        hist[v] = hist.get(v, 0) + 1
    return sum(hist.get((1 - x * x) % N, 0) for x in range(N))


def dickson_sign(N, a, k):
    return perm_sign([lucas_V(x, a, k, N) for x in range(N)])


def closed_form(N, a, k):
    f = factor(N)
    T = 1
    for p, e in f.items():
        T *= p ** (e - 1) * (p - jacobi(-a, p))
    return jacobi(jacobi(a, N) * T, k)


def sqf_vec(m):
    return frozenset(q for q, e in factor(m).items() if e % 2)


def check_dickson():
    print("\n== dickson-signs.md ==")
    # Thm 1.3 against brute force (signs by cycle counting, |T_a| by enumeration)
    bad = cnt = nsf = pin = 0
    for N in range(3, 260, 2):
        f = factor(N)
        for a in (1, -1, 2, -2, 3, 5, -3, 7):
            if math.gcd(a, N) != 1:
                continue
            T = conic_count(N, a)
            Tf = math.prod(p ** (e - 1) * (p - jacobi(-a, p)) for p, e in f.items())
            if T != Tf:
                bad += 1
            def valid(k):
                return k % 2 == 1 and all(math.gcd(k, p * p - 1) == 1 for p in f) and \
                    all(k % p for p, e in f.items() if e > 1)
            ks = [k for k in range(3, 62, 2) if valid(k)][:2] + [rand_prime(N + 2, 4 * N + 20)]
            for k in ks:
                perm = [lucas_V(x, a, k, N) for x in range(N)]
                if not is_perm(perm):
                    bad += 1
                    continue
                want = jacobi(jacobi(a, N) * T, k)
                cnt += 1
                nsf += not squarefree(N)
                arad = jacobi(a, math.prod(f))
                pin += arad != jacobi(a, N) and jacobi(arad * T, k) != want
                bad += perm_sign(perm) != want
    report("Thm 1.3 (sign of D_k(., a) = ((a/N)|T_a(Z/N)| / k), |T_a| by enumeration)", bad == 0,
           f"{cnt} (N, a, k) cases, odd N < 260 ({nsf} non-squarefree, {pin} that separate (a/N) from (a/rad N)); {bad} failures")

    # Lemma 3.2 (Pell gap) on all pairs below 3000, exact integers
    ps = [p for p in PRIMES if 2 < p < 3000]
    V = {p: sqf_vec(p * p - 1) for p in ps}
    pairs = [(p, q) for p, q in itertools.combinations(ps, 2) if V[p] == V[q]]
    ok = all(q * q > (2 * p) ** 2 + 3 * (p * p - 1) + 4 * p * math.isqrt(3 * (p * p - 1)) and q > 3.6 * p for p, q in pairs)
    report("Lemma 3.2 (Pell gap)", ok, f"{len(pairs)} exceptional pairs of primes < 3000, all with q > 3.6p (smallest ratio {min(q/p for p,q in pairs):.2f})")

    # COUNTEREXAMPLE 1: balanced inputs with omega >= 4 need not be Pell-free.
    N = 13 * 17 * 19 * 29
    primes_N = [13, 17, 19, 29]
    prod = math.prod(p * p - 1 for p in primes_N)
    # x with (x/p) = -1 for every p | N, by CRT on least non-residues
    x = 0
    for p in primes_N:
        nr = next(c for c in range(2, p) if jacobi(c, p) == -1)
        M = N // p
        x = (x + nr * M * pow(M, -1, p)) % N
    assert all(jacobi(x, p) == -1 for p in primes_N)
    ks_direct = [rand_prime(N + 2, 2 * N) for _ in range(2)]
    t = time.time()
    direct = [dickson_sign(N, -x % N, k) * dickson_sign(N, -1 % N, k) for k in ks_direct]
    t_direct = time.time() - t
    ks_closed = [rand_prime(N + 2, 1 << 40) for _ in range(300)]
    closed = [closed_form(N, -x % N, k) * closed_form(N, -1 % N, k) for k in ks_closed]
    # a control non-square x' with S(x') = {13, 17} (not exceptional)
    xc = 0
    for p in primes_N:
        want = -1 if p in (13, 17) else 1
        c = next(c for c in range(2, p) if jacobi(c, p) == want)
        M = N // p
        xc = (xc + c * M * pow(M, -1, p)) % N
    ctrl = [closed_form(N, -xc % N, k) * closed_form(N, -1 % N, k) for k in ks_closed]
    ok = math.isqrt(prod) ** 2 == prod and all(r == 1 for r in direct) and all(r == 1 for r in closed)
    report("Dickson QR test on a balanced omega = 4 modulus", ok,
           f"N = 13*17*19*29 = {N} (primes within a factor 2.23), x = {x} is a non-residue mod every p, "
           f"prod(p^2-1) = {math.isqrt(prod)}^2; O(-x,k)O(-1,k) = +1 at 2 primes k by direct cycle counting "
           f"({t_direct:.0f} s) and at 300/300 random primes by the closed form, so the test calls x a square. "
           f"Control x' with S = {{13,17}}: r = -1 at {sum(r == -1 for r in ctrl)}/300", kind="COUNTEREXAMPLE")

    # census of balanced 4-subsets that are exceptional
    def census(lo):
        ps = [p for p in PRIMES if lo <= p <= 3.6 * lo]
        vec = {p: sqf_vec(p * p - 1) for p in ps}
        tot = ex = 0
        for c in itertools.combinations(ps, 4):
            tot += 1
            s = set()
            for p in c:
                s ^= vec[p]
            ex += not s
        return len(ps), tot, ex
    c10 = census(10)
    c100 = census(100)
    report("census of exceptional balanced 4-sets", True,
           f"primes in [10, 36]: {c10[2]} of {c10[1]} 4-sets; primes in [100, 360]: {c100[2]} of {c100[1]} 4-sets "
           f"(rare, but not absent)", kind="CHECK")

    # Repair: the [omega <= 2] decision survives on every balanced squarefree input.
    def kernel_dim(ps_N, exps):
        """dim of {S : prod_{p in S}(p^2-1) square and sum_{p in S} e_p even} over F_2."""
        primes_in = sorted(set().union(*[sqf_vec(p * p - 1) for p in ps_N]))
        cols = []
        for p, e in zip(ps_N, exps):
            v = sqf_vec(p * p - 1)
            cols.append([1 if q in v else 0 for q in primes_in] + [e % 2])
        # rank of the matrix whose columns are cols
        rows = [list(r) for r in zip(*cols)] if cols else []
        rank = 0
        m = len(cols)
        rows = [r[:] for r in rows]
        for c in range(m):
            piv = next((i for i in range(rank, len(rows)) if rows[i][c]), None)
            if piv is None:
                continue
            rows[rank], rows[piv] = rows[piv], rows[rank]
            for i in range(len(rows)):
                if i != rank and rows[i][c]:
                    rows[i] = [u ^ v for u, v in zip(rows[i], rows[rank])]
            rank += 1
        return m - rank
    worst = 0
    tested = 0
    nonfree = 0
    pool = [p for p in PRIMES if 11 <= p <= 39]
    for w in (3, 4, 5, 6):
        for c in itertools.combinations(pool, w):
            if c[-1] > 3.6 * c[0]:
                continue
            kd = kernel_dim(list(c), [1] * w)
            tested += 1
            nonfree += kd > 0
            worst = max(worst, kd - (w - 3))
    report("[omega <= 2] decision on balanced squarefree N (coding bound)", worst <= 0,
           f"{tested} squarefree N with 3 <= omega <= 6 and primes in [11, 39] within a factor 3.6: "
           f"{nonfree} are not Pell-free, yet dim K <= omega - 3 in every case, so the square rate is <= 1/8 < 1/4")
    # COUNTEREXAMPLE 2: Cor 3.3(c) without the exceptional caveat
    N2 = 3 * 7 * 19 * 31
    ks = [rand_prime(N2 + 2, 2 * N2) for _ in range(2)]
    direct = [dickson_sign(N2, 1, k) * dickson_sign(N2, N2 - 1, k) for k in ks]
    closed = [closed_form(N2, 1, k) * closed_form(N2, -1, k) for k in ks_closed]
    ok = all(p % 4 == 3 for p in (3, 7, 19, 31)) and all(r == 1 for r in direct + closed)
    # smallest N that is a product of four primes = 3 mod 4 within a factor 3.6 with prod(p^2 - 1) a square;
    # any such N below 67*71*199*239 has smallest prime <= N^(1/4) < 123, so primes up to 3.6*123 suffice
    pool3 = [p for p in PRIMES if p % 4 == 3 and p <= 443]
    best = None
    for c in itertools.combinations(pool3, 4):
        if c[-1] > 3.6 * c[0]:
            continue
        v = 1
        for p in c:
            v *= p * p - 1
        if math.isqrt(v) ** 2 == v and (best is None or math.prod(c) < math.prod(best)):
            best = c
    ok = ok and best == (67, 71, 199, 239)
    # non-squarefree: three primes = 3 mod 4 suffice when the exponent sum is even, e.g. 7^2*11*19
    N4 = 7 * 7 * 11 * 19
    k4 = [rand_prime(N4 + 2, 2 * N4) for _ in range(2)]
    ok = ok and all(dickson_sign(N4, 1, k) * dickson_sign(N4, N4 - 1, k) == 1 for k in k4) \
        and 48 * 120 * 360 == 1440 ** 2
    report("Dickson test 'every p | N is 1 mod 4' (Cor 3.3(c))", ok,
           f"N = 3*7*19*31 = {N2}: every prime is 3 mod 4, yet O(1,k)O(-1,k) = +1 at 2 primes by cycle counting and "
           f"300/300 by the closed form; (9-1)(49-1)(361-1)(961-1) = {math.isqrt(8*48*360*960)}^2. "
           f"Smallest example with four primes = 3 mod 4 within a factor 3.6: {'*'.join(map(str, best))}. "
           f"Non-squarefree, three primes: N = 7^2*11*19 = {N4}, +1 at 2 primes by cycle counting, 48*120*360 = 1440^2",
           kind="COUNTEREXAMPLE")
    # non-squarefree 3-set: 7^2*11*19 has square rate 1/4, the omega = 2 rate
    N3 = 7 * 7 * 11 * 19
    units = [u for u in range(1, N3) if math.gcd(u, N3) == 1]
    sample = RNG.sample(units, 400)
    kk = [rand_prime(N3 + 2, 1 << 40) for _ in range(24)]
    judged = sum(all(closed_form(N3, -u % N3, k) * closed_form(N3, -1, k) == 1 for k in kk) for u in sample)
    report("non-squarefree exceptional 3-set", abs(judged / 400 - 0.25) < 0.06,
           f"N = 7^2*11*19 (omega = 3): fraction of units judged square = {judged/400:.3f}, the rate of omega = 2 "
           f"(true rate 1/8); outside the squarefree promise, as the note says", kind="CHECK")

    # Thm 4.1 (order -> factorization) quick demo with a = -1 (phi) and a = 1
    def torus_factor(N, a, M):
        while True:
            z0, z1 = RNG.randrange(N), RNG.randrange(N)
            nrm = (z0 * z0 + a * z1 * z1) % N
            g = math.gcd(nrm, N)
            if 1 < g < N:
                return g
            if g == N:
                continue
            inv = pow(nrm, -1, N)
            # u = z / zbar = z^2 / norm, in (Z/N)[t]/(t^2 + a)
            u0 = (z0 * z0 - a * z1 * z1) * inv % N
            u1 = (2 * z0 * z1) * inv % N
            v = 0
            m = M
            while m % 2 == 0:
                m //= 2
                v += 1
            def mul(x, y):
                return ((x[0] * y[0] - a * x[1] * y[1]) % N, (x[0] * y[1] + x[1] * y[0]) % N)
            def pw(x, e):
                r = (1, 0)
                while e:
                    if e & 1:
                        r = mul(r, x)
                    x = mul(x, x)
                    e >>= 1
                return r
            h = pw((u0, u1), m)
            for _ in range(v + 1):
                if h == (1, 0):
                    break
                h2 = mul(h, h)
                if h2 == (1, 0):
                    g = math.gcd(h[0] - 1, N)
                    if 1 < g < N:
                        return g
                    break
                h = h2
    ok = 0
    trials = 0
    for _ in range(40):
        p = rand_prime(1 << 19, 1 << 20)
        q = rand_prime(1 << 19, 1 << 20)
        if p == q:
            continue
        for a in (-1, 1):
            T = (p - jacobi(-a, p)) * (q - jacobi(-a, q))
            g = torus_factor(p * q, a, T)
            trials += 1
            ok += g in (p, q)
    report("Thm 4.1 (torus order factors N)", ok == trials, f"{ok}/{trials} 40-bit semiprimes split from |T_a| (a = +-1)")


# ================================================================== rerun-complexity.md (PR #53)
def check_complexity():
    print("\n== rerun-complexity.md ==")
    # K1a
    bad = cnt = 0
    for N in range(3, 1500, 2):
        if math.isqrt(N) ** 2 == N:
            continue
        f = factor(N)
        w = len(f)
        units = [a for a in range(1, N) if math.gcd(a, N) == 1]
        sq = set(a * a % N for a in units)
        J = [a for a in units if jacobi(a, N) == 1]
        rate = sum(1 for a in J if a in sq) / len(J)
        cnt += 1
        bad += abs(rate - 2.0 ** (1 - w)) > 1e-12
    report("K1a (P(QR | Jacobi = +1) = 2^(1-omega))", bad == 0, f"{cnt} odd non-square N < 1500; {bad} failures")
    # K1d: [every prime l <= 2 ln^2 N, l coprime to N, is an N-th power residue] <=> gcd(N, phi(N)) = 1
    def nth_power_residue(l, N, f):
        for p, e in f.items():
            q = p ** e
            order = p ** (e - 1) * (p - 1)
            g = math.gcd(N, order)
            if pow(l, order // g, q) != 1:
                return False
        return True
    bad = cnt = 0
    for N in range(101, 40000, 2):
        f = factor(N)
        if min(f) < 50:   # rough N, as in the note
            continue
        phi = math.prod(p ** (e - 1) * (p - 1) for p, e in f.items())
        bound = 2 * math.log(N) ** 2
        allres = all(nth_power_residue(l, N, f) for l in PRIMES if l <= bound and N % l)
        cnt += 1
        bad += allres != (math.gcd(N, phi) == 1)
    report("K1d (small primes are N-th powers <=> gcd(N, phi(N)) = 1)", bad == 0, f"{cnt} rough odd N < 40000; {bad} failures")
    # K2 torus liar groups, brute force
    bad = cnt = 0
    small = [p for p in PRIMES if 2 < p < 40]
    for p, q in itertools.combinations(small, 2):
        N = p * q
        if N > 700:
            continue
        for D in (-1, 2, 3, 5, -3, 6):
            if math.gcd(D, N) != 1 or jacobi(D % N, N) == 0:
                continue
            E = N - jacobi(D, N)
            pts = [(x, y) for x in range(N) for y in range(N) if (x * x - D * y * y) % N == 1]
            def mul(u, v):
                return ((u[0] * v[0] + D * u[1] * v[1]) % N, (u[0] * v[1] + u[1] * v[0]) % N)
            def pw(u, e):
                r = (1, 0)
                while e:
                    if e & 1:
                        r = mul(r, u)
                    u = mul(u, u)
                    e >>= 1
                return r
            liars = sum(1 for u in pts if pw(u, E) == (1, 0))
            ep, eq = jacobi(D, p), jacobi(D, q)
            h = math.gcd(p - ep, q - eq)
            cnt += 1
            bad += len(pts) != (p - ep) * (q - eq) or liars != h * h
    report("K2 (torus liars = C_h x C_h)", bad == 0, f"{cnt} (pq, D) cases, pq <= 700, brute force; {bad} failures")
    # K3 kernel sizes
    bad = cnt = 0
    for N in range(3, 130, 2):
        f = factor(N)
        G = math.prod(math.gcd(N, p - 1) for p in f)
        rad = math.prod(f)
        k1 = sum(1 for x in range(1, N) if math.gcd(x, N) == 1 and pow(x, N, N) == 1)
        N2 = N * N
        k2 = sum(1 for x in range(1, N2) if math.gcd(x, N) == 1 and pow(x, N, N2) == 1)
        cnt += 1
        bad += k1 != (N // rad) * G or k2 != N * G
    report("K3 (kernel of x -> x^N on (Z/N)^x and (Z/N^2)^x)", bad == 0, f"{cnt} odd N < 130; {bad} failures")
    # What K1a/K1b actually give: sampling cost grows like 2^omega
    report("K1a/K1b scope", True,
           "the algorithms return min(omega, c) with 2^O(c) poly(n) queries; to read omega itself the rate 2^(1-omega) "
           "must be resolved, which takes about 2^omega samples (superpolynomial when omega >> log n). "
           "No polynomial-time reduction of the function omega to QR is given", kind="SCOPE")


# ================================================================== growing-identity.md (PR #52)
def check_growing():
    print("\n== growing-identity.md ==")
    # Prop K by brute force on the groups for small pq, by exponents beyond
    def torus_points(N, d):
        return [(x, y) for x in range(N) for y in range(N) if (x * x - d * y * y) % N == 1]
    def torus_full(N, d, E):
        def mul(u, v):
            return ((u[0] * v[0] + d * u[1] * v[1]) % N, (u[0] * v[1] + u[1] * v[0]) % N)
        def pw(u, e):
            r = (1, 0)
            while e:
                if e & 1:
                    r = mul(r, u)
                u = mul(u, u)
                e >>= 1
            return r
        return all(pw(u, E) == (1, 0) for u in torus_points(N, d))
    bad = cnt = 0
    small = [p for p in PRIMES if 2 < p < 60]
    for p, q in itertools.combinations(small, 2):
        N = p * q
        if N > 1200:
            continue
        for d in (-1, 5, -3):
            if N % abs(d) == 0:
                continue
            ep, eq = jacobi(d, p), jacobi(d, q)
            T = torus_full(N, d, N + 1)
            L = torus_full(N, d, N - jacobi(d, N))
            Tw = q == p + 2 and eq == 1 and (ep == -1 or p in (3, 5))
            Lw = q == p + 2 and ep == -1 and eq == 1
            cnt += 1
            bad += (T != Tw) + (L != Lw)
    report("Prop K item 2 (tori), brute-force groups", bad == 0, f"{cnt} (pq, d) cases, pq <= 1200; {bad} failures")
    bad = cnt = 0
    for i, p in enumerate(PRIMES[1:]):
        if p * p > 2_000_000:
            break
        for q in PRIMES[i + 2:]:
            N = p * q
            if N > 2_000_000:
                break
            cnt += 1
            K1 = (N - 1) % (p - 1) == 0 and (N - 1) % (q - 1) == 0
            K2 = (N + 1) % (p + 1) == 0 and (N + 1) % (q + 1) == 0
            g = math.gcd(p - 1, q - 1)
            D3 = 3 * g * g >= (p - 1) * (q - 1)
            bad += K1 or K2 or (D3 != (q == 2 * p - 1 or q == 3 * p - 2))
            for d in (-1, 5, -3):
                if N % abs(d) == 0:
                    continue
                ep, eq = jacobi(d, p), jacobi(d, q)
                lp, lq = p - ep, q - eq
                T = (N + 1) % lp == 0 and (N + 1) % lq == 0
                E = N - ep * eq
                L = E % lp == 0 and E % lq == 0
                Tw = q == p + 2 and eq == 1 and (ep == -1 or p in (3, 5))
                Lw = q == p + 2 and ep == -1 and eq == 1
                bad += (T != Tw) + (L != Lw)
    report("Prop K items 1-3 by exponents", bad == 0, f"{cnt} odd pq < 2e6; {bad} failures")

    # Lemma L: g^N mod p = sigma_p(g)^m in F_p[X]/(X^r - 1)
    def pmul(u, v, r, p):
        out = [0] * r
        for i, a in enumerate(u):
            if a:
                for j, b in enumerate(v):
                    if b:
                        out[(i + j) % r] = (out[(i + j) % r] + a * b) % p
        return out
    def ppow(u, e, r, p):
        res = [1] + [0] * (r - 1)
        while e:
            if e & 1:
                res = pmul(res, u, r, p)
            u = pmul(u, u, r, p)
            e >>= 1
        return res
    bad = 0
    for _ in range(60):
        r = RNG.choice([5, 7, 11, 13])
        p = RNG.choice([x for x in PRIMES[3:60] if x != r])
        m = RNG.randrange(2, 10 ** 6)
        g = [RNG.randrange(p) for _ in range(r)]
        lhs = ppow(g, p * m, r, p)
        sg = [0] * r
        for i, c in enumerate(g):
            sg[(i * p) % r] = (sg[(i * p) % r] + c) % p
        bad += lhs != ppow(sg, m, r, p)
    report("Lemma L (g^(pm) = sigma_p(g)^m mod p)", bad == 0, f"60 random (p, r, m, g); {bad} failures")

    # Prop 0(b): S_{r,c} = r [N = c mod r] in (Z/N)[X]/(Phi_r)
    bad = 0
    for _ in range(40):
        r = RNG.choice([5, 7, 11, 13, 17])
        N = RNG.randrange(10 ** 8, 10 ** 9) | 1
        c = RNG.randrange(r) if RNG.random() < 0.5 else N % r
        # work in Z/N[X]/(X^r - 1), then reduce mod Phi_r
        e = (N + r - c) % r
        S = [0] * r
        for i in range(r):
            S[(i * e) % r] = (S[(i * e) % r] + 1) % N
        # reduce mod Phi_r = 1 + X + ... + X^(r-1): subtract S[r-1] * Phi_r
        top = S[r - 1]
        S = [(s - top) % N for s in S]
        want = [r * (N % r == c) % N] + [0] * (r - 1)
        bad += S != want
    report("Prop 0(b) (one Phi_r zero test reads [N = c mod r])", bad == 0, f"40 random (N, r, c); {bad} failures")

    # Lemma C: introspective m in F_p[X]/(X^r - 1) against r * ceil(L / C(d + l, l + 1))
    def intro_set(p, r, A, M):
        cur = {a: [1] + [0] * (r - 1) for a in A}
        out = []
        for m in range(1, M + 1):
            ok = True
            for a in A:
                u = cur[a]
                # multiply by (X + a)
                v = [(a * u[i] + u[i - 1]) % p for i in range(r)]
                cur[a] = v
                want = [0] * r
                want[m % r] = 1
                want[0] = (want[0] + a) % p
                if v != want:
                    ok = False
            if ok:
                out.append(m)
        return out
    bad = 0
    lines = []
    for p, r, A in [(101, 7, (1,)), (103, 7, (1,)), (109, 13, (1,)), (131, 3, (1,)), (113, 7, (1,)),
                    (101, 7, (1, 2)), (131, 3, (1, 2)), (109, 13, (1, 2, 3))]:
        d = 1
        while pow(p, d, r) != 1:
            d += 1
        if d < 2:
            continue
        M = 60000
        I = intro_set(p, r, A, M)
        l = len(A)
        Cb = math.comb(d + l, l + 1)
        for L in (100, 1000, 10000, M):
            worst = 0
            j = 0
            for i in range(len(I)):
                while I[i] - I[j] >= L:
                    j += 1
                worst = max(worst, i - j + 1)
            bound = r * -(-L // Cb)
            bad += worst > bound
        lines.append(f"({p},{r},|A|={l}): {len(I)} in [1,{M}]")
    report("Lemma C (window bound)", bad == 0, "; ".join(lines) + f"; {bad} window violations")

    # Theorem B / B1: Carmichael numbers split from N - 1; twin products from the torus with M = N + 1
    carm = [N for N in range(3, 200000, 2) if not is_prime(N) and squarefree(N) and len(factor(N)) >= 2
            and all((N - 1) % (p - 1) == 0 for p in factor(N))]
    def miller_split(N, M):
        v, m = 0, M
        while m % 2 == 0:
            m //= 2
            v += 1
        for _ in range(60):
            a = RNG.randrange(2, N - 1)
            g = math.gcd(a, N)
            if g > 1:
                return g
            x = pow(a, m, N)
            for _ in range(v):
                y = x * x % N
                if y == 1 and x not in (1, N - 1):
                    return math.gcd(x - 1, N)
                x = y
        return None
    split = sum(1 for N in carm if (lambda g: g is not None and 1 < g < N)(miller_split(N, N - 1)))
    report("Thm B (Carmichael certificates split N)", split == len(carm), f"{split}/{len(carm)} Carmichael numbers < 2e5 split from N - 1")

    # Census (section 7.1): recount the K1 column (three-prime Carmichael numbers, which the note
    # compares with Pinch "from memory") and the Omega = 2 counts of T(-3) and D3, by a method
    # independent of korselt_census.py. For N = pqr Carmichael, r - 1 | pq - 1, and pq < 1e6 when
    # pqr <= 1e9 with p < q < r.
    LIM = 10 ** 9
    spf = list(range(10 ** 6 + 1))
    for i in range(2, 1001):
        if spf[i] == i:
            for j in range(i * i, 10 ** 6 + 1, i):
                if spf[j] == j:
                    spf[j] = i
    def divisors(m):
        ds = [1]
        while m > 1:
            pr, e = spf[m], 0
            while m % pr == 0:
                m //= pr
                e += 1
            ds = [d * pr ** k for d in ds for k in range(e + 1)]
        return ds
    found = []
    for i, p in enumerate(PRIMES[1:], start=1):
        if p ** 3 > LIM:
            break
        for q in PRIMES[i + 1:]:
            if p * q * q > LIM:
                break
            for d in divisors(p * q - 1):
                r = d + 1
                if r > q and p * q * r <= LIM and is_prime(r):
                    N = p * q * r
                    if (N - 1) % (p - 1) == 0 and (N - 1) % (q - 1) == 0:
                        found.append(N)
    counts = [sum(1 for N in found if N <= 10 ** e) for e in range(4, 10)]
    claimed = [7, 12, 23, 47, 84, 172]
    report("Sec 7.1 census, K1 column recounted", counts == claimed,
           f"three-prime Carmichael numbers <= 10^4..10^9: {counts} (note: {claimed})")
    pset = set(PRIMES)
    twins = sum(1 for p in PRIMES if p >= 5 and p * (p + 2) <= 10 ** 12 and p + 2 in pset)
    odd = PRIMES[1:]  # the census counts odd N only (p = 2 would add N = 6 = 2*3)
    d3 = sum(1 for p in odd if p * (2 * p - 1) <= 10 ** 12 and (2 * p - 1) in pset) + \
         sum(1 for p in odd if p * (3 * p - 2) <= 10 ** 12 and (3 * p - 2) in pset)
    report("Sec 7.1 census, Omega = 2 columns recounted", twins == 8168 and d3 == 15153,
           f"twin products p(p+2), p >= 5, <= 10^12: {twins} (note: 8,168 for T(-3)); "
           f"odd p(2p-1) and p(3p-2) <= 10^12: {d3} (note: 15,153 for D3)")


# ================================================================== multiplication-representations.md (PR #51)
def euclid_steps(n, a):
    s = 0
    while a:
        n, a = a, n % a
        s += 1
    return s


def check_multiplication():
    print("\n== multiplication-representations.md ==")
    # E4 identity (exact)
    bad = 0
    for n in range(2, 400):
        lhs = sum(euclid_steps(n, a) for a in range(1, n))
        rhs = 0
        for d in range(1, n):
            if n % d == 0:
                m = n // d
                rhs += sum(euclid_steps(m, u) for u in range(1, m) if math.gcd(u, m) == 1)
        bad += lhs != rhs
    report("E4 identity (all-a mean = units means of n/d)", bad == 0, f"n < 400; {bad} failures")
    # unit mean has no divisor term: compare 3q, 5q with primes of the same size
    A = 12 * math.log(2) / math.pi ** 2
    def unit_mean(n):
        tot = cnt = 0
        for a in range(1, n):
            if math.gcd(a, n) == 1:
                tot += euclid_steps(n, a)
                cnt += 1
        return tot / cnt
    def all_mean(n):
        return sum(euclid_steps(n, a) for a in range(1, n)) / (n - 1)
    primes_ref = [rand_prime(60000, 70000) for _ in range(4)]
    C = sum(unit_mean(p) - A * math.log(p) for p in primes_ref) / len(primes_ref)
    rows = []
    worst = 0
    for mult in (3, 5, 7):
        q = rand_prime(60000 // mult * 3, 70000 // mult * 3)
        n = mult * q
        s_unit = unit_mean(n) - A * math.log(n) - C
        s_all = all_mean(n) - A * math.log(n) - C
        pred = -A * (math.log(mult) / mult + math.log(q) / q)
        worst = max(worst, abs(s_unit))
        rows.append(f"n={mult}q: unit {s_unit:+.4f}, all-a {s_all:+.4f} (divisor term {pred:+.4f})")
    report("E4 (no divisor term in the unit mean)", worst < 0.01, "; ".join(rows))
    # Lens spaces: for Blum N the homotopy question is the Jacobi symbol; for N with all p = 1 mod 4 it is QR
    bad = 0
    for N in (21, 77, 133, 209, 437):
        units = [u for u in range(1, N) if math.gcd(u, N) == 1]
        sq = set(u * u % N for u in units)
        pm = sq | set((-s) % N for s in sq)
        bad += any((u in pm) != (jacobi(u, N) == 1) for u in units)
    blum_ok = bad == 0
    bad2 = 0
    for N in (65, 85, 221, 377):
        units = [u for u in range(1, N) if math.gcd(u, N) == 1]
        sq = set(u * u % N for u in units)
        pm = sq | set((-s) % N for s in sq)
        bad2 += pm != sq
    report("M17 (lens-space homotopy vs QR)", blum_ok and bad2 == 0,
           "for Blum N = pq (p = q = 3 mod 4) the class of +-squares is exactly the Jacobi-(+1) class, so homotopy "
           "equivalence of L(N, q), L(N, q') is decided by (qq'/N) in polynomial time; it is QR only when -1 is a square mod N",
           kind="COUNTEREXAMPLE")
    # T2 (N-unit lemma)
    def coprime_base(xs):
        base = [x for x in xs if x > 1]
        changed = True
        while changed:
            changed = False
            for i in range(len(base)):
                for j in range(i + 1, len(base)):
                    g = math.gcd(base[i], base[j])
                    if g > 1:
                        a, b = base[i] // g, base[j] // g
                        base = [x for k, x in enumerate(base) if k not in (i, j)] + [x for x in (a, b, g) if x > 1]
                        changed = True
                        break
                if changed:
                    break
        return sorted(set(base))
    bad = 0
    for _ in range(300):
        ps = RNG.sample(PRIMES[1:40], RNG.randrange(1, 4))
        N = math.prod(p ** RNG.randrange(1, 4) for p in ps)
        m = math.prod(p ** RNG.randrange(0, 4) for p in ps)
        if m == 1:
            continue
        B = coprime_base([m, N])
        dep = any(m ** j == N ** i for i in range(1, 8) for j in range(1, 8))
        if (len(B) == 1) != dep:
            bad += 1
        if len(B) >= 2 and not all(1 < math.gcd(b, N) < N for b in B):
            bad += 1
    report("T2 (N-unit lemma)", bad == 0, f"300 random N-units; {bad} failures")


# ================================================================== elliptic sign (rerun-geometry D.1, dickson Remark 3.5)
def ec_points(A, B, p):
    pts = [None]
    sq = {}
    for y in range(p):
        sq.setdefault(y * y % p, []).append(y)
    for x in range(p):
        for y in sq.get((x * x * x + A * x + B) % p, []):
            pts.append((x, y))
    return pts


def ec_add(P, Q, A, p):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = (3 * P[0] * P[0] + A) * pow(2 * P[1], -1, p) % p
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (lam * lam - P[0] - Q[0]) % p
    return (x, (lam * (P[0] - x) - P[1]) % p)


def ec_mul(m, P, A, p):
    R = None
    while m:
        if m & 1:
            R = ec_add(R, P, A, p)
        P = ec_add(P, P, A, p)
        m >>= 1
    return R


def ec_sign(A, B, p, m):
    pts = ec_points(A, B, p)
    idx = {P: i for i, P in enumerate(pts)}
    return perm_sign([idx[ec_mul(m, P, A, p)] for P in pts]), len(pts)


def check_elliptic():
    print("\n== elliptic sign (rerun-geometry D.1) and its twist (dickson-signs Remark 3.5) ==")
    bad = cnt = 0
    for p in [x for x in PRIMES if 5 <= x < 90]:
        for A in range(0, 4):
            for B in range(1, 4):
                if (4 * A ** 3 + 27 * B * B) % p == 0:
                    continue
                n = len(ec_points(A, B, p))
                if n % 2 == 0:
                    continue
                for m in (2, 3, 5, 7, 11):
                    if math.gcd(m, n) != 1:
                        continue
                    s, _ = ec_sign(A, B, p, m)
                    cnt += 1
                    bad += s != jacobi(m, n)
    report("D.1 local sign (m / #E(F_p)) for odd #E", bad == 0, f"{cnt} (p, E, m) cases; {bad} failures")
    # Remark 3.5: for N = pq with odd #E(F_p), #E(F_q), compare E and its twist by t at primes m
    bad = cnt = sq_ok = 0
    exc = 0
    pairs = [(p, q) for p, q in itertools.combinations([x for x in PRIMES if 11 <= x < 60], 2)]
    RNG.shuffle(pairs)
    for p, q in pairs[:25]:
        N = p * q
        for (A, B) in [(1, 1), (2, 3), (1, 3), (3, 1), (2, 1)]:
            if (4 * A ** 3 + 27 * B * B) % p == 0 or (4 * A ** 3 + 27 * B * B) % q == 0:
                continue
            np_, nq = len(ec_points(A, B, p)), len(ec_points(A, B, q))
            if np_ % 2 == 0 or nq % 2 == 0:
                continue
            for t in RNG.sample(range(2, N), 6):
                if math.gcd(t, N) != 1:
                    continue
                At, Bt = A * t * t % N, B * t ** 3 % N
                ms = [x for x in PRIMES if x > 2 * N][:40]
                ratio = []
                for m in ms:
                    s1 = ec_sign(A % p, B % p, p, m)[0] * ec_sign(A % q, B % q, q, m)[0]
                    s2 = ec_sign(At % p, Bt % p, p, m)[0] * ec_sign(At % q, Bt % q, q, m)[0]
                    ratio.append(s1 * s2)
                is_sq = jacobi(t, p) == 1 and jacobi(t, q) == 1
                cnt += 1
                if is_sq:
                    sq_ok += all(r == 1 for r in ratio)
                    bad += not all(r == 1 for r in ratio)
                else:
                    S = [r for r in (p, q) if jacobi(t, r) == -1]
                    D = 1
                    for r in S:
                        Ar, Br = A % r, B % r
                        Atr, Btr = At % r, Bt % r
                        D *= len(ec_points(Ar, Br, r)) * len(ec_points(Atr, Btr, r))
                    if math.isqrt(D) ** 2 == D:
                        exc += 1
                        continue
                    bad += all(r == 1 for r in ratio)
            break
    report("Remark 3.5 twist test (numerical)", bad == 0,
           f"{cnt} (N, E, t) cases on 25 small pq: square t gave identical sign streams in {sq_ok} cases; every "
           f"non-square t with non-square D changed the stream ({exc} exceptional D skipped); {bad} failures. "
           f"Still a sketch: an algorithm cannot check that every #E(F_p) is odd")


def main():
    check_permutation_sign()
    check_dickson()
    check_complexity()
    check_growing()
    check_multiplication()
    check_elliptic()
    n_check = sum(1 for k, ok in RESULTS if k == "CHECK")
    n_check_ok = sum(1 for k, ok in RESULTS if k == "CHECK" and ok)
    n_ce = sum(1 for k, ok in RESULTS if k == "COUNTEREXAMPLE" and ok)
    print(f"\n{n_check_ok}/{n_check} checks passed; {n_ce} counterexamples confirmed; "
          f"{time.time() - T0:.0f} s")
    return 0 if all(ok for _, ok in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
