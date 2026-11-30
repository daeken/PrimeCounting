#!/usr/bin/env python3
"""Numerical checks for work/cubefree.md (standard library only).

    python3 work/cubefree/checks.py          # all checks
    python3 work/cubefree/checks.py --quick  # smaller ranges
    python3 work/cubefree/checks.py S4 C2    # selected checks

Sections: R (reductions between k-free problems), S (the cubic residue symbol and
what it carries), C (the cubic certificate in the generic group model), O (Omega <= 3
relative to QR), P (permutation signs see exponents only mod 2).
"""
import math, random, sys, time, itertools
from collections import Counter
sys.path.insert(0, __import__('os').path.dirname(__file__))
from eis import (mul, conj, norm, mod_e, powmod_e, cubic_symbol, cubic_symbol_fact,
                 symbol_prime, cube_roots_of_unity_mod)
from ntlib import (factorize, is_probable_prime, random_prime, iroot, rad, core_m,
                   free_part, kfree, Omega, omega)

QUICK = '--quick' in sys.argv
RESULTS = []

def report(name, ok, msg):
    RESULTS.append((name, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {msg}", flush=True)

def scaled(fac, j):
    return {p: e * j for p, e in fac.items()}

# ------------------------------------------------------------------ R: reductions
def R1():
    """SQF(N) <=> k-free(N^(k-1)) for k = 2..6."""
    X = 5000 if QUICK else 30000
    bad = 0; tot = 0
    for N in range(2, X):
        fac = factorize(N)
        for k in range(2, 7):
            tot += 1
            if kfree(fac, 2) != kfree(scaled(fac, k - 1), k):
                bad += 1
    report("R1 SQF(N) = k-free(N^(k-1))", bad == 0, f"{tot} (N,k) pairs, N < {X}, k = 2..6, {bad} failures")

def R2():
    """Powering reductions between k-free problems.  For every N:
    k-free(N) <=> l-free(N^j)  iff  floor((l-1)/j) = k-1, i.e. j(k-1) < l <= jk
    (exponent e of N becomes je; je <= l-1 iff e <= floor((l-1)/j)).
    Checked both ways: the predicted (k, l, j) triples agree on every N in range, and every
    other triple fails on some N in range (exponents up to 11 occur below 2^12)."""
    X = 4100 if QUICK else 20000
    facs = {N: factorize(N) for N in range(2, X)}
    pos = neg = bad = 0
    for k in range(2, 7):
        for l in range(2, 13):
            for j in range(1, 7):
                pred = j * (k - 1) < l <= j * k
                if j * k > 11 and pred:          # needs an exponent > 11 to be tested fully
                    continue
                agree = all(kfree(fac, k) == kfree(scaled(fac, j), l) for fac in facs.values())
                if pred: pos += 1
                else: neg += 1
                bad += agree != pred
    # the reachable sets: Free_k <= Free_l by powering iff ceil(l/k) <= floor((l-1)/(k-1))
    reach = {k: [l for l in range(k, 3 * k * k) if -(-l // k) <= (l - 1) // (k - 1)] for k in (3, 4)}
    gaps = {k: [l for l in range(k, (k - 1) ** 2 + 2) if l not in reach[k]] for k in (3, 4)}
    report("R2 powering reductions k-free -> l-free", bad == 0,
           f"{pos} predicted (k,l,j) triples hold and {neg} others fail on N < {X}, {bad} exceptions; "
           f"CUBEFREE reaches every l except {gaps[3]}; 4-free reaches every l except {gaps[4]}; "
           f"SQF reaches every l >= 2")

def R3():
    """Exact_k(N^k) <=> N not squarefull (some exponent equal to 1)."""
    X = 5000 if QUICK else 30000
    bad = 0
    for N in range(2, X):
        fac = factorize(N)
        notfull = any(e == 1 for e in fac.values())
        for k in range(2, 6):
            if any(e * k == k for e in fac.values()) != notfull:
                bad += 1
    report("R3 Exact_k(N^k) = not squarefull", bad == 0, f"N < {X}, k = 2..5, {bad} failures")

def R4():
    """CUBEFREE <=> F_3(N) = N <=> N | c_3(N)^2 <=> N c_2(N) = c_3(N)^2; delta(v) >= 2 for v >= 3."""
    X = 5000 if QUICK else 60000
    bad = 0; ncf = 0
    for N in range(2, X):
        fac = factorize(N)
        cf = kfree(fac, 3); ncf += cf
        c2, c3 = core_m(fac, 2), core_m(fac, 3)
        tests = [free_part(fac, 3) == N, (c3 * c3) % N == 0, N * c2 == c3 * c3]
        if any(t != cf for t in tests):
            bad += 1
    deltas = {v: v + (v % 2) - 2 * (v % 3 != 0) for v in range(1, 40)}
    dok = all(d == 0 for v, d in deltas.items() if v <= 2) and all(d >= 2 for v, d in deltas.items() if v >= 3)
    report("R4 cubefree criteria", bad == 0 and dok,
           f"N < {X} ({ncf} cubefree), {bad} failures; per-prime discrepancy delta(v) = v + [v odd] - 2[3 does not divide v]: "
           f"0 for v <= 2, min over 3 <= v < 40 = {min(d for v, d in deltas.items() if v >= 3)}")

def R5():
    """k-free(N) <=> N | c_m(N)^(k-1) for every m >= k."""
    X = 3000 if QUICK else 20000
    bad = 0; tot = 0
    for N in range(2, X):
        fac = factorize(N)
        for k in range(2, 6):
            for m in range(k, k + 4):
                tot += 1
                if kfree(fac, k) != (pow(core_m(fac, m), k - 1) % N == 0):
                    bad += 1
    report("R5 k-free = N | c_m^(k-1), m >= k", bad == 0, f"{tot} cases, {bad} failures")

def core_oracle_exponents(N, core):
    """Given an oracle for c_2 (the odd-exponent radical, 'core'), recover a coprime base of N
    with exponents: N = c0 * c1^2 * c2^4 * ...  (binary digits of the exponents)."""
    layers = []
    M = N
    while M > 1:
        c = core(M)
        layers.append(c)
        s2 = M // c
        s = math.isqrt(s2)
        assert s * s == s2
        M = s
    # coprime base refinement of the layers (each layer squarefree)
    base = []
    for c in layers:
        new = []
        for b in base:
            g = math.gcd(b, c)
            if g > 1:
                if b // g > 1: new.append(b // g)
                new.append(g)
                c //= g
            else:
                new.append(b)
        if c > 1: new.append(c)
        base = new
    # refine again until pairwise coprime
    changed = True
    while changed:
        changed = False
        for i, j in itertools.combinations(range(len(base)), 2):
            g = math.gcd(base[i], base[j])
            if g > 1:
                a, b = base[i] // g, base[j] // g
                base = [x for t, x in enumerate(base) if t not in (i, j)] + [y for y in (a, b, g) if y > 1]
                changed = True
                break
    exps = {}
    for b in base:
        v = sum(1 << i for i, c in enumerate(layers) if c % b == 0)
        exps[b] = v
    return exps

def coprime_base(parts):
    """Refine a list of integers > 1 into a pairwise coprime base (naive factor refinement)."""
    base = [b for b in parts if b > 1]
    changed = True
    while changed:
        changed = False
        for i, j in itertools.combinations(range(len(base)), 2):
            g = math.gcd(base[i], base[j])
            if g > 1:
                a, b = base[i] // g, base[j] // g
                base = [x for t, x in enumerate(base) if t not in (i, j)] + [y for y in (a, b, g) if y > 1]
                changed = True
                break
    return sorted(set(base))

def c3_oracle_exponents(N, c3):
    """Given an oracle for c_3 (product of p with 3 not dividing v_p), recover the exponents in base 3:
    c_3(M * c_3(M)) is the product of the p with v_p = 1 (mod 3); the rest of c_3(M) has v_p = 2 (mod 3);
    dividing those out leaves a perfect cube, and we recurse on its cube root."""
    levels = []
    M = N
    while M > 1:
        c = c3(M)
        a1 = c3(M * c)
        a2 = c // a1
        levels.append((a1, a2))
        M //= a1 * a2 * a2
        r = iroot(M, 3)
        assert r ** 3 == M
        M = r
    base = coprime_base([x for a1, a2 in levels for x in (a1, a2)])
    return {b: sum(3 ** i * (1 if a1 % b == 0 else 2 if a2 % b == 0 else 0) for i, (a1, a2) in enumerate(levels))
            for b in base}

def R6():
    """CUBEFREE (indeed every k-free test) reduces to the search problem 'compute core(N)', and so
    does it to 'compute c_3(N)': each oracle gives the whole exponent pattern."""
    X = 3000 if QUICK else 20000
    bad = 0
    for N in range(2, X):
        fac = factorize(N)
        exps = core_oracle_exponents(N, lambda M: core_m(factorize(M), 2))
        # each base element b carries a single exponent; check against the true exponents
        for b, v in exps.items():
            if any(fac[p] != v for p in factorize(b)):
                bad += 1; break
        else:
            if (max(exps.values()) <= 2) != kfree(fac, 3):
                bad += 1
    bad3 = 0
    for N in range(2, X):
        fac = factorize(N)
        exps = c3_oracle_exponents(N, lambda M: core_m(factorize(M), 3))
        if any(fac[p] != v for b, v in exps.items() for p in factorize(b)) or \
           sorted(p for b in exps for p in factorize(b)) != sorted(fac):
            bad3 += 1
    report("R6 core oracle and c_3 oracle each give the exponent pattern", bad == 0 and bad3 == 0,
           f"N < {X}: core recursion {bad} failures, c_3 recursion {bad3} failures")

# ------------------------------------------------------------------ S: cubic symbol
def S1():
    """Reciprocity algorithm (no factoring) agrees with the factorization reference, incl. ~60-bit N."""
    rng = random.Random(2)
    bad = 0; tot = 0
    for N in range(2, 1500 if QUICK else 6000):
        if N % 3 == 0: continue
        fac = factorize(N)
        for _ in range(3):
            al = (rng.randrange(-4 * N, 4 * N), rng.randrange(-4 * N, 4 * N))
            tot += 1
            bad += cubic_symbol(al, (N, 0)) != cubic_symbol_fact(al, fac)
    big = 0
    for _ in range(40 if QUICK else 200):
        shape = rng.choice([(1, 1), (3, 1), (2, 1), (1, 1, 1), (4, 1), (3, 3)])
        primes = [random_prime(rng.choice([8, 12, 16]), rng, lambda p: p % 3) for _ in shape]
        if len(set(primes)) < len(primes): continue
        fac = dict(zip(primes, shape)); N = 1
        for p, e in fac.items(): N *= p ** e
        al = (rng.randrange(N), rng.randrange(N))
        big += 1
        bad += cubic_symbol(al, (N, 0)) != cubic_symbol_fact(al, fac)
    report("S1 cubic symbol by reciprocity", bad == 0, f"{tot} small cases and {big} cases with N up to ~100 bits, {bad} mismatches")

def unit_mod(x, N):
    return math.gcd(norm(x) % N if norm(x) % N else N, N) == 1 if norm(x) % N else False

def S2():
    """Conductor of alpha -> (alpha/N)_3 on (Z[w]/N)^* is c_3(N) (rational divisors), and J is
    non-trivial at each p | c_3(N)."""
    X = 70 if QUICK else 160
    bad = 0; tested = 0
    for N in range(2, X):
        if N % 3 == 0: continue
        fac = factorize(N)
        divisors = sorted({d for d in range(1, N + 1) if N % d == 0})
        units = [(a, b) for a in range(N) for b in range(N) if math.gcd(norm((a, b)), N) == 1]
        J = {u: cubic_symbol(u, (N, 0)) for u in units}
        def trivial_mod(M):
            return all(J[u] == 0 for u in units if (u[0] - 1) % M == 0 and u[1] % M == 0)
        periods = [M for M in divisors if trivial_mod(M)]
        cond = min(periods)
        tested += 1
        if cond != core_m(fac, 3):
            bad += 1
    report("S2 conductor of the cubic symbol = c_3(N)", bad == 0, f"all {tested} N < {X} with 3 not dividing N, {bad} failures")

def S3():
    """Blind pairs: QR/Jacobi agree on pq and p^3 q (PR #56); the cubic symbol separates them,
    and agrees on pq and p^4 q."""
    rng = random.Random(3)
    pairs = [(p, q) for p in (5, 7, 11, 13, 17) for q in (19, 23, 29, 31) ]
    sep3 = 0; agree4 = 0; jac_agree = 0
    for p, q in pairs:
        A, B, C = p * q, p ** 3 * q, p ** 4 * q
        L = B * C
        # Jacobi agreement for pq vs p^3 q on integers
        ja = all(jacobi(a, A) == jacobi(a, B) for a in range(1, 600))
        jac_agree += ja
        diff3 = diff4 = 0
        for _ in range(400):
            al = (rng.randrange(L), rng.randrange(L))
            sA, sB, sC = cubic_symbol(al, (A, 0)), cubic_symbol(al, (B, 0)), cubic_symbol(al, (C, 0))
            diff3 += sA != sB
            diff4 += sA != sC
        sep3 += diff3 > 0
        agree4 += diff4 == 0
    n = len(pairs)
    report("S3 cubic symbol sees v_p mod 3", sep3 == n and agree4 == n and jac_agree == n,
           f"{n} prime pairs: Jacobi(pq) = Jacobi(p^3 q) on [1,600) in {jac_agree}/{n}; "
           f"cubic symbol separates pq from p^3 q in {sep3}/{n}; equal on pq and p^4 q in {agree4}/{n}")

def jacobi(a, n):
    a %= n; result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: result = -result
        a %= n
    return result if n == 1 else 0

def S4():
    """Kummer link: for primes l = 1 mod 3 not dividing 3N, N is a cube mod l iff (pi/N)_3 = 1
    for a primary pi of norm l (cubic reciprocity), i.e. the free symbol reads the splitting of l
    in Q(cuberoot N)."""
    rng = random.Random(4)
    bad = 0; tot = 0
    ells = [l for l in range(7, 3000) if l % 3 == 1 and is_probable_prime(l)]
    def primary_of_norm(l):
        for b in range(-l - (-l % 3), l + 1, 3):     # b = 0 mod 3 (primary: a = 2, b = 0 mod 3)
            for a in range(-l, l + 1):
                if a % 3 == 2 and a * a - a * b + b * b == l:
                    return (a, b)
    pis = {l: primary_of_norm(l) for l in ells[:120]}
    for _ in range(300 if QUICK else 1500):
        N = rng.randrange(2, 10 ** 6)
        if N % 3 == 0: continue
        l = rng.choice(list(pis))
        if N % l == 0: continue
        cube = pow(N, (l - 1) // 3, l) == 1
        s = cubic_symbol(pis[l], (N, 0))
        tot += 1
        bad += cube != (s == 0)
    report("S4 free cubic symbol = Artin symbol of Q(cuberoot N)", bad == 0, f"{tot} (N, l) pairs, {bad} failures")

# ------------------------------------------------------------------ C: cubic certificate
def level3(p):
    """3-adic level of the primes above p in Z[w]: v_3(N(P) - 1)."""
    n = p - 1 if p % 3 == 1 else p * p - 1
    v = 0
    while n % 3 == 0:
        n //= 3; v += 1
    return v

def certificate_from_factors(fac, j=2):
    """A3 and B3 at K = 3^j: A = J trivial on {x : x^(3^(m*)...)}; here the K = 9 version:
    A3 = every prime with level 1 has 3 | v_p; B3 = every prime has level >= 2.
    General j: fires iff height(J) >= m*, i.e. min level over 3-coprime exponents > min level."""
    lev = {p: min(j, level3(p)) for p in fac}
    mstar = min(lev.values())
    coprime = [lev[p] for p, e in fac.items() if e % 3]
    h = (min(coprime) - 1) if coprime else None     # None: J trivial (N a cube)
    return h is not None and h >= mstar

def C1():
    X = 5000 if QUICK else 60000
    fires = Counter(); bad = 0; p3q_bad = 0; p3q_tot = 0
    for N in range(2, X):
        if N % 3 == 0: continue
        fac = factorize(N)
        if len(fac) < 2: continue
        if all(e % 3 == 0 for e in fac.values()): continue
        f = certificate_from_factors(fac, 2)
        cf = kfree(fac, 3)
        if f and cf: bad += 1
        if f and not any(e % 3 == 0 for e in fac.values()): bad += 1
        fires[(cf, f)] += 1
        if sorted(fac.values()) == [1, 3]:
            p = [q for q, e in fac.items() if e == 3][0]; q = [r for r, e in fac.items() if e == 1][0]
            pred = (p % 9 not in (1, 8)) and (q % 9 in (1, 8))
            p3q_tot += 1; p3q_bad += pred != f
    report("C1 cubic certificate (from factors)", bad == 0 and p3q_bad == 0,
           f"N < {X}, 3 not dividing N, omega >= 2: fires on 0 of {fires[(True, False)] + fires[(True, True)]} cubefree "
           f"(bad = {bad}) and on {fires[(False, True)]} of {fires[(False, True)] + fires[(False, False)]} non-cubefree; "
           f"p^3 q rule (p not +-1, q = +-1 mod 9) matches {p3q_tot - p3q_bad}/{p3q_tot}")

def res_oracle(alpha, fac, k):
    """Is alpha a k-th power in (Z[w]/N)^*?  (gcd(k, N) = 1; Hensel: decided mod each prime ideal)."""
    a, b = alpha
    for p in fac:
        if p % 3 == 2:
            q = p * p - 1
            g = math.gcd(k, q)
            if powmod_e(alpha, q // g, p) != (1, 0):
                return False
        else:
            r = cube_roots_of_unity_mod(p)
            g = math.gcd(k, p - 1)
            for wimg in (r, r * r % p):
                x = (a + b * wimg) % p
                if pow(x, (p - 1) // g, p) != 1:
                    return False
    return True

def C2():
    """Real-model run: A3 by sampling h with h^3 in G^9 (RES_9 oracle played from the factors),
    J by the reciprocity algorithm, B3 = [w in G^3]. Compare with the level rule."""
    rng = random.Random(5)
    X = 400 if QUICK else 1500
    t = 15
    agree = 0; tot = 0; false_fire = 0; nfire = 0
    for N in range(2, X):
        if N % 3 == 0: continue
        fac = factorize(N)
        if len(fac) < 2 or all(e % 3 == 0 for e in fac.values()): continue
        # sample t elements of H3 = {h : h^3 in G^9}
        A = True; got = 0; tries = 0
        while got < t and tries < 4000:
            tries += 1
            h = (rng.randrange(N), rng.randrange(N))
            if math.gcd(norm(h), N) != 1: continue
            h3 = powmod_e(h, 3, N)
            if not res_oracle(h3, fac, 9): continue
            got += 1
            if cubic_symbol(h, (N, 0)) != 0:
                A = False; break
        B = res_oracle((0, 1), fac, 3)
        fire = A and not B
        pred = certificate_from_factors(fac, 2)
        tot += 1; agree += fire == pred; nfire += pred
        if fire and kfree(fac, 3): false_fire += 1
    # larger inputs: 20-bit primes, oracles played from the factors
    def sampled_fire(N, fac):
        got = tries = 0
        while got < t and tries < 20000:
            tries += 1
            h = (rng.randrange(N), rng.randrange(N))
            if math.gcd(norm(h), N) != 1: continue
            if not res_oracle(powmod_e(h, 3, N), fac, 9): continue
            got += 1
            if cubic_symbol(h, (N, 0)) != 0:
                return False
        return not res_oracle((0, 1), fac, 3)
    M = 60 if QUICK else 300
    big = Counter(); big_agree = 0
    for shape in ((1, 1), (2, 1), (3, 1)):
        for _ in range(M):
            p = random_prime(20, rng, lambda x: x % 3 != 0)
            q = random_prime(20, rng, lambda x: x % 3 != 0 and x != p)
            fac = {p: shape[0], q: shape[1]}
            N = p ** shape[0] * q ** shape[1]
            f = sampled_fire(N, fac)
            big[shape] += f
            big_agree += f == certificate_from_factors(fac, 2)
    ok_big = big[(1, 1)] == 0 and big[(2, 1)] == 0 and big_agree == 3 * M
    exp3 = 2 / 9 * M; sd3 = math.sqrt(M * 2 / 9 * 7 / 9)
    report("C2 cubic certificate with sampled oracles", agree == tot and false_fire == 0 and ok_big and abs(big[(3, 1)] - exp3) < 4 * sd3,
           f"{tot} N < {X}: sampled verdict = level rule in {agree}/{tot} ({nfire} predicted fires); "
           f"false fires on cubefree N: {false_fire}. 20-bit primes, {M} each: "
           f"fires on {big[(1, 1)]} pq, {big[(2, 1)]} p^2 q, {big[(3, 1)]} p^3 q (expected {exp3:.0f} +- {sd3:.0f}); "
           f"sampled = level rule on {big_agree}/{3 * M}")

def C3():
    """Brute-force check of the height formula (Cor. 4.2) at K = 9 for small N:
    largest i <= 2 with J trivial on {x : x^(3^i) in G^9} = min over 3-coprime-exponent primes of
    min(2, level) - 1 (and 2 when N is a cube)."""
    X = 45 if QUICK else 90
    bad = 0; tested = 0
    for N in range(2, X):
        if N % 3 == 0: continue
        fac = factorize(N)
        units = [(a, b) for a in range(N) for b in range(N) if math.gcd(norm((a, b)), N) == 1]
        G9 = {powmod_e(u, 9, N) for u in units}
        J = {u: cubic_symbol(u, (N, 0)) for u in units}
        hb = 0
        for i in (1, 2):
            if all(J[u] == 0 for u in units if powmod_e(u, 3 ** i, N) in G9):
                hb = i
            else:
                break
        if all(J[u] == 0 for u in units):
            hb = 2
        coprime = [min(2, level3(p)) for p, e in fac.items() if e % 3]
        hf = (min(coprime) - 1) if coprime else 2
        tested += 1; bad += hb != hf
    report("C3 height formula by brute force", bad == 0, f"all {tested} N < {X} with 3 not dividing N, {bad} failures")

def ell_level(p, ell):
    f = 1
    while pow(p, f, ell) != 1:
        f += 1
    n = pow(p, f) - 1
    v = 0
    while n % ell == 0:
        n //= ell; v += 1
    return v

def C4():
    """Densities on random p^ell q: level(p) = 1 < level(q) -> (ell-1)/ell^2; level(p) < level(q) -> 1/(ell+1)."""
    rng = random.Random(6)
    T = 4000 if QUICK else 20000
    out = []; ok = True
    for ell in (2, 3, 5):
        first = full = 0
        for _ in range(T):
            p = random_prime(28, rng, lambda x: x % ell)
            q = random_prime(28, rng, lambda x: x % ell)
            lp, lq = ell_level(p, ell), ell_level(q, ell)
            first += lp == 1 and lq >= 2
            full += lp < lq
        e1, e2 = (ell - 1) / ell ** 2, 1 / (ell + 1)
        f1, f2 = first / T, full / T
        se1, se2 = math.sqrt(e1 * (1 - e1) / T), math.sqrt(e2 * (1 - e2) / T)
        ok &= abs(f1 - e1) < 4 * se1 and abs(f2 - e2) < 4 * se2
        out.append(f"ell={ell}: {f1:.4f} (exp {e1:.4f}), {f2:.4f} (exp {e2:.4f})")
    report("C4 certificate densities", ok, f"{T} random 28-bit pairs each; " + "; ".join(out))

def C5():
    """Composite exponents: on p^k q, one prime-order certificate per prime l | k fires iff
    level_l(p) < level_l(q); the levels are asymptotically independent across l, so the union fires
    with probability 1 - prod_{l | k} l/(l+1): 1/2 for k = 6, 7/12 for k = 30."""
    rng = random.Random(7)
    T = 4000 if QUICK else 20000
    hit6 = hit30 = 0
    for _ in range(T):
        p = random_prime(28, rng, lambda x: x % 15 != 0 and x % 2)
        q = random_prime(28, rng, lambda x: x % 15 != 0 and x % 2)
        f = {l: ell_level(p, l) < ell_level(q, l) for l in (2, 3, 5)}
        hit6 += f[2] or f[3]
        hit30 += f[2] or f[3] or f[5]
    out = []; ok = True
    for name, hits, e in (("k=6", hit6, 1 / 2), ("k=30", hit30, 7 / 12)):
        se = math.sqrt(e * (1 - e) / T)
        ok &= abs(hits / T - e) < 4 * se
        out.append(f"{name}: {hits / T:.4f} (exp {e:.4f})")
    report("C5 composite exponents add certificates", ok, f"{T} random 28-bit pairs; " + "; ".join(out))

# ------------------------------------------------------------------ O: Omega <= 3
def O1():
    X = 20000 if QUICK else 200000
    facs = {}
    def F(n):
        if n not in facs: facs[n] = factorize(n)
        return facs[n]
    bad_a = bad_b = 0; n2 = 0
    for N in range(2, X):
        fac = F(N)
        T3 = Omega(fac) == 3
        w = omega(fac); sqf = kfree(fac, 2); cf = kfree(fac, 3)
        sq = all(e % 2 == 0 for e in fac.values())
        rhs = (w == 1 and Omega(fac) == 3) or (w == 2 and not sqf and cf and not sq) or (w == 3 and sqf)
        bad_a += T3 != rhs
        if w == 2:
            n2 += 1
            T2 = lambda n: Omega(F(n)) == 2
            T3f = lambda n: Omega(F(n)) == 3
            r = math.isqrt(N)
            rhs2 = T3f(2 * N) or T3f(N) or (r * r == N and T3f(2 * r))   # T2(M) = T3(2M)
            bad_b += cf != rhs2
    report("O1 Omega=3 versus cubefree", bad_a == 0 and bad_b == 0,
           f"N < {X}: T3 = [omega=1, N=p^3] or [omega=2, not SQF, CF, not square] or [omega=3, SQF]: {bad_a} failures; "
           f"on the {n2} omega = 2 inputs, CF = T3(2N) or T3(N) or [N = M^2 and T3(2M)]: {bad_b} failures")

# ------------------------------------------------------------------ P: permutation signs
def perm_sign(f, N):
    seen = bytearray(N); sign = 1
    img = [f(x) for x in range(N)]
    if len(set(img)) != N:
        return None
    for s in range(N):
        if not seen[s]:
            L = 0; x = s
            while not seen[x]:
                seen[x] = 1; x = img[x]; L += 1
            if L % 2 == 0: sign = -sign
    return sign

def dickson(x, a, k, N):
    # D_k(x, a) via 2x2 matrix power: [D_k, D_{k-1}] = M^(k-1) [D_1, D_0], M = [[x, -a], [1, 0]]
    def mm(A, B):
        return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % N, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % N],
                [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % N, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % N]]
    R = [[1, 0], [0, 1]]; M = [[x % N, (-a) % N], [1, 0]]; e = k - 1
    while e:
        if e & 1: R = mm(R, M)
        M = mm(M, M); e >>= 1
    return (R[0][0] * x + R[0][1] * 2) % N

def P1():
    """Dickson signs (closed form ((a/N)|T_a(Z/N)| / k), PR #54) are the same function of (a, k)
    on p^3 m and on p m; layered power-map signs agree on p^3 m and p1 p2 p3 m with p_i = p mod 4."""
    cases = [(5, 7), (7, 5), (5, 11), (11, 7)] if not QUICK else [(5, 7)]
    ks = [k for k in range(20011, 20200) if is_probable_prime(k)][:3]
    eq = tot = 0
    for p, m in cases:
        N1, N2 = p ** 3 * m, p * m
        for a in (1, -1, 2):
            for k in ks:
                s1 = perm_sign(lambda x: dickson(x, a, k, N1), N1)
                s2 = perm_sign(lambda x: dickson(x, a, k, N2), N2)
                if s1 is None or s2 is None: continue
                tot += 1; eq += s1 == s2
    # layered sigma_k(x) = g (x/g)^k, g = gcd(x, N): sign = lambda(N) (-1/N)
    def layered(N, k):
        def f(x):
            g = math.gcd(x, N)
            if g == N: return 0
            u = x // g; M = N // g
            return g * pow(u, k, M) % N
        return perm_sign(f, N)
    lay = []
    for (p, others, m) in [(5, (13, 17, 29), 7), (7, (11, 19, 23), 5)]:
        N1 = p ** 3 * m; N3 = others[0] * others[1] * others[2] * m
        k = next(k for k in range(3, 10 ** 6, 4) if math.gcd(k, carmichael(N1) * carmichael(N3)) == 1)
        lay.append(layered(N1, k) == layered(N3, k))
    report("P1 sign families see exponents mod 2 only", eq == tot and tot > 0 and all(lay),
           f"Dickson sign on p^3 m equals sign on p m in {eq}/{tot} (a, k) cases; layered sign agrees on "
           f"p^3 m and p1 p2 p3 m (p_i = p mod 4) in {sum(lay)}/{len(lay)}")

def carmichael(N):
    fac = factorize(N); L = 1
    for p, e in fac.items():
        lam = p ** (e - 1) * (p - 1) if p > 2 else (1 if e == 1 else 2 if e == 2 else 2 ** (e - 2))
        L = L * lam // math.gcd(L, lam)
    return L

def main():
    t0 = time.time()
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    for f in (R1, R2, R3, R4, R5, R6, S1, S2, S3, S4, C1, C2, C3, C4, C5, O1, P1):
        if only and f.__name__ not in only:
            continue
        t = time.time(); f(); print(f"      ({time.time() - t:.1f} s)", flush=True)
    npass = sum(ok for _, ok in RESULTS)
    print(f"\n{npass}/{len(RESULTS)} checks passed in {time.time() - t0:.0f} s")

if __name__ == '__main__':
    main()
