#!/usr/bin/env python3
"""Checks for work/squarefree-qr.md.  Standard library only.

Checks S1-S9, S11a and S12a/b are exact (brute force over small moduli).  S11b plays
the oracles from known factors at 60 bits.  S10 is an informational probe that also
plays the oracles from known factors; it is a scoped null, not a proof.

    python3 work/squarefree-qr/checks.py          # all checks, about 1 minute
    python3 work/squarefree-qr/checks.py --quick  # smaller ranges
"""
import cmath
import math
import random
import sys
from collections import Counter
from functools import reduce
from itertools import product

QUICK = "--quick" in sys.argv
RESULTS = []


def report(name, ok, detail):
    RESULTS.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


# ---------------------------------------------------------------- arithmetic

def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def rad(n):
    return math.prod(factor(n)) if n > 1 else 1


def core(n):
    """Product of the primes with odd exponent (the squarefree kernel)."""
    return math.prod(p for p, e in factor(n).items() if e % 2) if n > 1 else 1


def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                s = -s
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            s = -s
        a %= n
    return s if n == 1 else 0


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def unit_squares(N):
    return {x * x % N for x in range(N) if math.gcd(x, N) == 1}


def qr_table(N):
    """QR_N on 0..N-1: None for non-units, True/False for units."""
    sq = unit_squares(N)
    return [None if math.gcd(a, N) > 1 else (a in sq) for a in range(N)]


def odd_composites(lo, hi):
    return [N for N in range(lo, hi) if N % 2 and not is_prime(N)]


# ------------------------------------------- S1: QR_N factors through rad(N)

def check_radical_invariance(limit):
    tested = nonsf = 0
    for N in range(3, limit, 2):
        M = rad(N)
        tN, tM = qr_table(N), qr_table(M)
        for a in range(N):
            if tN[a] != tM[a % M]:
                report("S1 radical invariance", False, f"N={N}, a={a}")
                return
        tested += 1
        nonsf += M != N
    report("S1 radical invariance", True,
           f"QR_N(a) = QR_rad(N)(a mod rad N) for every a, all {tested} odd N < {limit} "
           f"({nonsf} not squarefree)")


# --------------------- S2: Hensel lemma for oracles (finite (Z/N)[x]/(f))

def polymulmod(u, v, f, M):
    """u, v: coefficient lists of length d; f: monic, given as list c0..c_{d-1}
    meaning x^d = -(c0 + c1 x + ... ).  Arithmetic mod M."""
    d = len(f)
    prod_ = [0] * (2 * d - 1)
    for i, ui in enumerate(u):
        if ui:
            for j, vj in enumerate(v):
                prod_[i + j] += ui * vj
    for k in range(2 * d - 2, d - 1, -1):
        c = prod_[k] % M
        if c:
            prod_[k] = 0
            for j in range(d):
                prod_[k - d + j] -= c * f[j]
    return tuple(x % M for x in prod_[:d])


def polypow(u, e, f, M):
    d = len(f)
    r = tuple([1 % M] + [0] * (d - 1))
    b = u
    while e:
        if e & 1:
            r = polymulmod(r, b, f, M)
        b = polymulmod(b, b, f, M)
        e >>= 1
    return r


def is_unit_elt(u, f, M):
    """Unit iff the determinant of multiplication-by-u is a unit mod M."""
    d = len(f)
    basis = [tuple(1 if i == j else 0 for i in range(d)) for j in range(d)]
    cols = [polymulmod(u, b, f, M) for b in basis]
    mat = [[cols[j][i] for j in range(d)] for i in range(d)]
    det = determinant(mat) % M
    return math.gcd(det, M) == 1


def determinant(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return sum((-1) ** j * m[0][j] * determinant([row[:j] + row[j + 1:] for row in m[1:]])
               for j in range(n))


def kth_powers(f, M, k):
    d = len(f)
    units = [u for u in product(range(M), repeat=d) if is_unit_elt(u, f, M)]
    return units, {polypow(u, k, f, M) for u in units}


def check_hensel_oracles(limit):
    # monic f, as functions of N (the coefficients may depend on N arbitrarily)
    families = {
        "x^2+1": lambda N: [1, 0],
        "x^2-N": lambda N: [-N, 0],
        "x^2+x+N+2": lambda N: [N + 2, 1],
        "x^2-(N mod 7)x-3": lambda N: [-3, -(N % 7)],
        "x^3-2": lambda N: [-2, 0, 0],
    }
    cases = mism = 0
    for N in range(9, limit, 2):
        M = rad(N)
        if M == N:
            continue                      # the content is at non-squarefree N
        for name, fam in families.items():
            f = fam(N)
            d = len(f)
            if d == 3 and N > 45:
                continue
            for k in (2, 3, 4, 5, 6):
                if math.gcd(k, N) != 1:
                    continue
                unitsN, powN = kth_powers(f, N, k)
                _, powM = kth_powers(f, M, k)
                for u in unitsN:
                    ub = tuple(x % M for x in u)
                    if (u in powN) != (ub in powM):
                        mism += 1
                cases += 1
    report("S2 Hensel lemma for oracles", mism == 0,
           f"{cases} (N, f, k) cases, non-squarefree odd N < {limit}, gcd(k, N) = 1: "
           f"k-th-power status of every unit = status of its image mod rad N ({mism} mismatches)")
    # contrast: k = N (N-th power residuosity) does not factor through rad(N)
    found = []
    for N in range(9, 400, 2):
        M = rad(N)
        if M == N:
            continue
        powN = {pow(x, N, N) for x in range(N) if math.gcd(x, N) == 1}
        u = 1 + N // min(p for p, e in factor(N).items() if e >= 2)   # u = 1 mod rad N
        if u % M == 1 and u not in powN:
            found.append(N)
    nonsf = sum(1 for N in range(9, 400, 2) if rad(N) != N)
    report("S2' NR is not radical-invariant", len(found) == nonsf,
           f"for all {nonsf} non-squarefree odd N < 400, u = 1 + N/p (p^2 | N) is 1 mod rad N "
           f"but not an N-th power mod N")


# ------------------- S3: QR and Jacobi are the same functions on pq and p^3 q

def check_parity_invariance():
    ps = [3, 5, 7, 11, 13]
    pairs = [(p, q) for p in ps for q in ps if p != q]
    ok_same = ok_diff = 0
    for p, q in pairs:
        M = p * q
        N3 = p ** 3 * q
        tM = qr_table(M)
        tN = qr_table(N3)
        same = all(tN[a] == tM[a % M] and jacobi(a, N3) == jacobi(a, M) for a in range(N3))
        ok_same += same
        N2 = p * p * q
        differ = any(jacobi(a, N2) != jacobi(a, M) for a in range(N2))
        ok_diff += differ
    report("S3 exponent-parity invariance", ok_same == len(pairs) and ok_diff == len(pairs),
           f"QR and Jacobi agree on every integer for N = p^3 q and pq ({ok_same}/{len(pairs)} pairs); "
           f"Jacobi differs between p^2 q and pq ({ok_diff}/{len(pairs)})")


# ------------- S4: Jacobi symbol already has period rad(N); Gauss sum dichotomy

def minimal_period(vals, N):
    for t in sorted(d for d in range(1, N + 1) if N % d == 0):
        if all(vals[(a + t) % N] == vals[a] for a in range(N)):
            return t
    return N


def check_jacobi_period_gauss(limit):
    bad = 0
    count = 0
    for N in range(3, limit, 2):
        vals = [jacobi(a, N) for a in range(N)]
        if minimal_period(vals, N) != rad(N):
            bad += 1
        count += 1
    report("S4a Jacobi period", bad == 0,
           f"minimal period of a -> (a/N) is rad(N) for all {count} odd N < {limit}")
    bad = 0
    count = 0
    for N in range(3, min(limit, 1500), 2):
        G = sum(jacobi(a, N) * cmath.exp(2j * math.pi * a / N) for a in range(N))
        sf = rad(N) == N
        if sf and abs(abs(G) - math.sqrt(N)) > 1e-6:
            bad += 1
        if not sf and abs(G) > 1e-6:
            bad += 1
        count += 1
    report("S4b Gauss sum dichotomy", bad == 0,
           f"|G(1, (./N))| = sqrt(N) if N squarefree and 0 otherwise, all {count} odd N < {min(limit, 1500)}")
    # the QR indicator has the same dichotomy at frequency 1
    bad = 0
    count = 0
    for N in range(15, 700, 2):
        if is_prime(N):
            continue
        t = qr_table(N)
        S = sum(cmath.exp(2j * math.pi * a / N) for a in range(N) if t[a])
        sf = rad(N) == N
        if (not sf and abs(S) > 1e-6) or (sf and abs(S) < 1e-6):
            bad += 1
        count += 1
    report("S4c QR Fourier coefficient", bad == 0,
           f"sum over squares a of e(a/N) is 0 iff N is not squarefree, all {count} odd composite N < 700")


# ---------------------- S5: the marked character triple for omega(N) = 2

def conductor(chi, N):
    """Smallest d | N with chi(a) = 1 for every unit a = 1 mod d."""
    for d in sorted(x for x in range(1, N + 1) if N % x == 0):
        if all(chi(a) == 1 for a in range(1, N, d) if math.gcd(a, N) == 1):
            return d
    return N


def check_marked_triple():
    ps = [3, 5, 7, 11]
    shapes = [(1, 1), (2, 1), (1, 2), (3, 1)]
    n_ok = n = 0
    split_ok = split_n = 0
    for p in ps:
        for q in ps:
            if p >= q:
                continue
            for a_, b_ in shapes:
                N = p ** a_ * q ** b_
                if N > 3000:
                    continue
                chis = {
                    "chi_p": lambda x, p=p: jacobi(x, p),
                    "chi_q": lambda x, q=q: jacobi(x, q),
                    "chi_pq": lambda x, p=p, q=q: jacobi(x, p) * jacobi(x, q),
                }
                J = lambda x, N=N: jacobi(x, N)
                conds = sorted(conductor(c, N) for c in chis.values())
                cJ = conductor(J, N)
                n += 1
                n_ok += (conds == sorted([p, q, p * q]) and cJ == core(N)
                         and (cJ == N) == (rad(N) == N))
                if (a_, b_) == (2, 1):
                    split_n += 1
                    t = qr_table(N)
                    split_ok += all(t[x] == (jacobi(x, p) == 1 and jacobi(x, p * q) == 1)
                                    for x in range(N) if math.gcd(x, N) == 1)
    report("S5 marked triple", n_ok == n and split_ok == split_n,
           f"{n} moduli p^a q^b: conductors of the three characters are {{p, q, pq}}, "
           f"cond(J) = core(N), cond(J) = N iff squarefree; for p^2 q, QR_N(a) = "
           f"[(a/p) = 1 and (a/pq) = 1] ({split_ok}/{split_n})")


# ------------- S6: NR on power queries is a divisibility oracle for L | N

def check_nr_power_queries(limit):
    bad = 0
    count = 0
    slice_ok = 0
    for N in range(9, limit, 2):
        if is_prime(N):
            continue
        units = [x for x in range(1, N) if math.gcd(x, N) == 1]
        H = {pow(x, N, N) for x in units}
        f = factor(N)
        L = 1
        for p, e in f.items():
            L = L * (p ** (e - 1) * math.gcd(N, p - 1)) // math.gcd(L, p ** (e - 1) * math.gcd(N, p - 1))
        maxo = 1
        for x in units:
            o = next(k for k in range(1, N + 1) if pow(x, k, N) in H)
            maxo = max(maxo, o)
            # {k : x^k in H} = o Z on 1..2N
            if any((pow(x, k, N) in H) != (k % o == 0) for k in range(1, 2 * N + 1, 7)):
                bad += 1
                break
            if L % o:
                bad += 1
                break
        if maxo != L or N % L:
            bad += 1
        slice_ok += (L == 1) == (math.gcd(N, phi(N)) == 1)
        count += 1
    report("S6 NR power queries", bad == 0 and slice_ok == count,
           f"{count} odd composite N < {limit}: x^k is an N-th power iff o(x) | k, o(x) | L | N, "
           f"max o(x) = L = lcm(p^(e-1) gcd(N, p-1)); L = 1 iff gcd(N, phi(N)) = 1")


# ------ S7: lambda'(N) = lcm(p-1) is radical-invariant yet decides SQF off a slice

def check_lambda_prime(limit):
    agree = total = offslice = 0
    for N in range(9, limit, 2):
        f = factor(N)
        lp = reduce(lambda a, b: a * b // math.gcd(a, b), [p - 1 for p in f], 1)
        assert lp == reduce(lambda a, b: a * b // math.gcd(a, b), [p - 1 for p in factor(rad(N))], 1)
        units = [x for x in range(1, N) if math.gcd(x, N) == 1]
        test = all(pow(x, lp, N) == 1 for x in units)   # "x^lambda' = 1 for all units"
        sf = rad(N) == N
        on_slice = all(lp % p for p, e in f.items() if e >= 2)
        if on_slice:
            agree += test == sf
            total += 1
        else:
            offslice += 1
    report("S7 lambda' contrast", agree == total,
           f"x^lambda'(N) = 1 for all units iff N squarefree, on all {total} odd N < {limit} where no p with "
           f"p^2 | N divides lambda'(N) ({offslice} N off that slice)")


# ----- S8: in the generic group model the (QR, J) transcript law is the same

def check_generic_law():
    """Exact law of a fixed adaptive generic program on pq, p^2 q, p q^2 and p^3 q.
    Program: sample units x, y; ask J(x), J(y), QR(x), QR(y); if QR(x) ask QR(x*y), else
    ask QR(x*y^3); then ask QR(x^2*y) and J(x*y).  The joint law of the answers is
    tabulated exactly over all unit pairs."""
    def transcript(N, x, y):
        J = lambda z: jacobi(z, N)
        t = qr_table_cache[N]
        xy = x * y % N
        x2y = x * x * y % N
        xy3 = x * pow(y, 3, N) % N
        first = t[x]
        nxt = t[xy] if first else t[xy3]
        return (J(x), J(y), t[x], t[y], nxt, t[x2y], J(xy))
    qr_table_cache = {}
    groups = []
    for p, q in [(3, 5), (3, 7), (5, 7), (3, 11), (5, 11), (7, 11)]:
        groups.append([p * q, p * p * q, p * q * q, p ** 3 * q])
    ok = 0
    for grp in groups:
        laws = []
        for N in grp:
            qr_table_cache[N] = qr_table(N)
            units = [x for x in range(1, N) if math.gcd(x, N) == 1]
            c = Counter(transcript(N, x, y) for x in units for y in units)
            tot = len(units) ** 2
            laws.append({k: v / tot for k, v in c.items()})
        # compare laws up to relabeling J -> J (J is a fixed nonzero functional in each case)
        keys = set().union(*laws)
        ok += all(abs(laws[0].get(k, 0) - L.get(k, 0)) < 1e-12 for L in laws[1:] for k in keys)
    report("S8 generic transcript law", ok == len(groups),
           f"a fixed adaptive multiplicative program has the same exact transcript law on pq, p^2 q, "
           f"p q^2, p^3 q ({ok}/{len(groups)} prime pairs)")


# ----- S9: QR mod N^2 on multiples of N sees only "N is a perfect square"

def check_nonunit_qr():
    bad = count = 0
    for N in range(3, 160, 2):
        M = N * N
        sq = {x * x % M for x in range(M)}
        is_square_N = math.isqrt(N) ** 2 == N
        for u in range(1, N):
            if math.gcd(u, N) != 1:
                continue
            ans = (N * u % M) in sq
            if ans and not is_square_N:
                bad += 1
        count += 1
    report("S9 non-unit QR mod N^2", bad == 0,
           f"N*u is never a square mod N^2 unless N is a perfect square, all {count} odd N < 160")


# ----- S11: quartic residuosity plus Jacobi certifies some square factors

def v2(m):
    return (m & -m).bit_length() - 1


def check_quartic_certificate(limit):
    """A = [J is trivial on H2 = {h : h^2 is a 4th power}],  B = [-1 is a square mod N].
    Claim: A = [every p with odd exponent is 1 mod 4], B = [every p | N is 1 mod 4]; so A and not B
    certifies a square factor, and it fires exactly when the odd-exponent primes are 1 mod 4 and
    some (even-exponent) prime is 3 mod 4."""
    bad = fired = nonsf = 0
    for N in range(9, limit, 2):
        f = factor(N)
        if len(f) < 2:
            continue
        units = [x for x in range(1, N) if math.gcd(x, N) == 1]
        fourth = {pow(x, 4, N) for x in units}
        A = all(jacobi(h, N) == 1 for h in units if (h * h % N) in fourth)
        B = ((N - 1) in {x * x % N for x in units})
        A_pred = all(p % 4 == 1 for p, e in f.items() if e % 2)
        B_pred = all(p % 4 == 1 for p in f)
        if A != A_pred or B != B_pred:
            bad += 1
        sf = all(e == 1 for e in f.values())
        if sf and (A and not B):
            bad += 1
        if not sf:
            nonsf += 1
            fired += A and not B
    report("S11a quartic certificate (exhaustive)", bad == 0,
           f"odd N < {limit} with omega >= 2: A, B as predicted for every N, the certificate "
           f"'A and not B' never fires on squarefree N, and fires on {fired} of {nonsf} non-squarefree N")


def quartic_cert_from_factors(N, f, rng, t=40):
    """Run the randomized certificate, playing QR4 from the factors (Hensel: h is a 4th power mod
    p^e iff it is one mod p)."""
    def is4(h):
        return all(pow(h % p, (p - 1) // math.gcd(4, p - 1), p) == 1 for p in f)
    def is2(h):
        return all(pow(h % p, (p - 1) // 2, p) == 1 for p in f)
    kept = 0
    A = True
    while kept < t:
        h = rng.randrange(2, N)
        if math.gcd(h, N) != 1:
            continue
        if is4(h * h % N):
            kept += 1
            if jacobi(h, N) == -1:
                A = False
                break
    B = is2(N - 1)
    return A and not B


def check_quartic_large(rng, n_each):
    fired = {"pq": 0, "p2q": 0}
    pred_ok = 0
    for cls in ("pq", "p2q"):
        for _ in range(n_each):
            if cls == "pq":
                p, q = rand_prime(30, rng), rand_prime(30, rng)
                N, f = p * q, {p: 1, q: 1}
            else:
                p, q = rand_prime(20, rng), rand_prime(20, rng)
                N, f = p * p * q, {p: 2, q: 1}
            if p == q:
                continue
            c = quartic_cert_from_factors(N, f, rng)
            fired[cls] += c
            if cls == "p2q":
                pred_ok += c == (p % 4 == 3 and q % 4 == 1)
            else:
                pred_ok += c is False
    report("S11b quartic certificate (60-bit, randomized)", fired["pq"] == 0 and pred_ok == 2 * n_each,
           f"never fires on {n_each} balanced pq; fires on {fired['p2q']}/{n_each} random p^2 q "
           f"(predicted: p = 3, q = 1 mod 4, frequency 1/4), matching the prediction on every input")


def level(p, j):
    return min(j, v2(p - 1))


def check_two_power_types(limit, j=3):
    """With membership in G^(2^i), i <= j: height of J = min over odd-exponent primes of
    level(p) - 1, where level(p) = min(j, v2(p-1)).  Brute force: J is in 2^i (dual) iff J kills
    the 2^i-torsion of A = G/G^(2^j), i.e. iff J(h) = 1 whenever h^(2^i) is a 2^j-th power."""
    bad = cnt = 0
    for N in range(15, limit, 2):
        f = factor(N)
        if len(f) < 2 or all(e % 2 == 0 for e in f.values()):
            continue
        units = [x for x in range(1, N) if math.gcd(x, N) == 1]
        top = {pow(x, 2 ** j, N) for x in units}
        height = -1
        for i in range(0, j):
            if all(jacobi(h, N) == 1 for h in units if pow(h, 2 ** i, N) in top):
                height = i
            else:
                break
        pred = min(level(p, j) for p, e in f.items() if e % 2) - 1
        bad += height != pred
        cnt += 1
    report("S12a height of J", bad == 0,
           f"{cnt} odd N < {limit} (omega >= 2, not a square): the largest i with J trivial on "
           f"{{h : h^(2^i) in G^(2^{j})}} is min over odd-exponent p of min({j}, v2(p-1)) - 1")


def check_generic_law_quartic():
    """Exact law of a fixed adaptive program that uses QR, QR4 and J on x, y uniform units.
    Prediction (generic group theorem): equal for p^2 q and p'q' when the level multisets agree
    and the J heights agree; different when level(p) < level(q) for p^2 q."""
    def prog(N, sq, fo, x, y):
        J = lambda z: jacobi(z, N)
        xx, yy, xy = x * x % N, y * y % N, x * y % N
        a = (J(x), J(y), x in sq, y in sq, xx in fo, yy in fo, xy in sq, (xx * y) % N in fo)
        b = (xy * xy % N) in fo if a[4] else (xx * yy % N * x % N) in fo
        return a + (b,)
    def law(N):
        units = [x for x in range(1, N) if math.gcd(x, N) == 1]
        sq = {x * x % N for x in units}
        fo = {pow(x, 4, N) for x in units}
        c = Counter(prog(N, sq, fo, x, y) for x in units for y in units)
        tot = len(units) ** 2
        return {k: v / tot for k, v in c.items()}
    def same(L1, L2):
        keys = set(L1) | set(L2)
        return all(abs(L1.get(k, 0) - L2.get(k, 0)) < 1e-12 for k in keys)
    # (p^2 q, squarefree partner with the same residues mod 4 at each prime)
    equal_cases = [(5 * 5 * 3, 5 * 3), (13 * 13 * 7, 13 * 7), (3 * 3 * 7, 3 * 7), (5 * 5 * 13, 5 * 13)]
    diff_cases = [(3 * 3 * 5, 3 * 5), (7 * 7 * 13, 7 * 13), (3 * 3 * 13, 3 * 13)]
    ok_eq = sum(same(law(a), law(b)) for a, b in equal_cases)
    ok_df = sum(not same(law(a), law(b)) for a, b in diff_cases)
    report("S12b generic law with QR4", ok_eq == len(equal_cases) and ok_df == len(diff_cases),
           f"same exact transcript law for p^2 q and pq when level(p) >= level(q) ({ok_eq}/{len(equal_cases)}); "
           f"different when level(p) < level(q) ({ok_df}/{len(diff_cases)})")


# ----- S10: probe of cheap statistics of the marked triple (scoped, empirical)

def rand_prime(bits, rng):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(p):
            return p


SMALL_PRIMES = primes_upto(20000)[1:]


def triple_stats(chi, X):
    vals = [chi(a) for a in range(1, X + 2)]
    lnr = next((l for l in SMALL_PRIMES if chi(l) == -1), 10 ** 9)
    psum = abs(sum(vals[:X])) / math.sqrt(X)
    ac = sum(vals[i] * vals[i + 1] for i in range(X)) / X
    return lnr, psum, ac


def probe(n_each, rng, bits_sf, bits_p2q, X):
    """Play the oracle from known factors.  Class "pq": balanced pq with primes of bits_sf bits.
    Class "p2q": p^2 q with p, q of bits_p2q bits.  For J and the two unmarked characters compute the
    least prime non-residue, |sum_{a<=X} chi(a)|/sqrt(X) and the lag-1 autocorrelation over [1, X].
    Score: how often J's statistic is the largest (or smallest) of the three.  If a statistic could
    see which character has the composite conductor, these frequencies would differ between classes."""
    stats = {"pq": Counter(), "p2q": Counter()}
    for cls in ("pq", "p2q"):
        done = 0
        while done < n_each:
            if cls == "pq":
                p, q = rand_prime(bits_sf, rng), rand_prime(bits_sf, rng)
                chis = [lambda a, p=p: jacobi(a, p), lambda a, q=q: jacobi(a, q)]
                J = lambda a, p=p, q=q: jacobi(a, p * q)
            else:
                p, q = rand_prime(bits_p2q, rng), rand_prime(bits_p2q, rng)
                chis = [lambda a, p=p: jacobi(a, p), lambda a, p=p, q=q: jacobi(a, p * q)]
                J = lambda a, q=q: jacobi(a, q)
            if p == q:
                continue
            done += 1
            st = [triple_stats(c, X) for c in [J] + chis]
            for i, name in enumerate(("lnr", "psum", "autocorr")):
                v = [s[i] for s in st]
                stats[cls][name + ": J largest"] += v[0] > max(v[1:])
                stats[cls][name + ": J smallest"] += v[0] < min(v[1:])
    return stats


def print_probe(title, st, n_each):
    print(f"[INFO] {title}")
    for key in sorted(st["pq"]):
        a, b = st["pq"][key] / n_each, st["p2q"][key] / n_each
        se = math.sqrt((a * (1 - a) + b * (1 - b)) / n_each) or 1e-9
        print(f"         {key:20s}  pq {a:.3f}   p^2q {b:.3f}   diff {a - b:+.3f}  ({(a - b) / se:+.1f} se)")


def main():
    lim = 400 if QUICK else 1200
    check_radical_invariance(lim)
    check_hensel_oracles(60 if QUICK else 110)
    check_parity_invariance()
    check_jacobi_period_gauss(lim)
    check_marked_triple()
    check_nr_power_queries(300 if QUICK else 700)
    check_lambda_prime(800 if QUICK else 3000)
    check_generic_law()
    check_nonunit_qr()
    check_quartic_certificate(1200 if QUICK else 2500)
    check_two_power_types(700 if QUICK else 1500)
    check_generic_law_quartic()
    rng = random.Random(20261130)
    check_quartic_large(rng, 100 if QUICK else 400)
    n_a = 60 if QUICK else 150
    n_b = 60 if QUICK else 200
    X = 4000
    st = probe(n_a, rng, 20, 13, X)
    print_probe(f"S10a probe, small conductors: pq with 20-bit primes, p^2 q with 13-bit primes "
                f"(N about 40 bits), X = {X}, {n_a} moduli per class", st, n_a)
    st = probe(n_b, rng, 36, 24, X)
    print_probe(f"S10b probe, conductors >> X: pq with 36-bit primes, p^2 q with 24-bit primes "
                f"(N about 72 bits), X = {X}, {n_b} moduli per class", st, n_b)
    print(f"\n{sum(RESULTS)}/{len(RESULTS)} checks passed")


if __name__ == "__main__":
    main()
