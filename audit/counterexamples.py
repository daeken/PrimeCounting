#!/usr/bin/env python3
"""Runnable counterexamples behind REVIEW_CHECKLIST.md (Python 3 standard library only).

Each check prints PASS or FAIL with a one-line reason. A reviewer can run

    python3 audit/counterexamples.py

in about a minute. Every check is an inexpensive test of whether an argument proves
computational hardness or only describes an encoding. Item numbers match
REVIEW_CHECKLIST.md.
"""
import math
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

RNG = random.Random(20261130)
RESULTS = []


def report(tag, ok, msg):
    RESULTS.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}: {msg}")


# ---------------------------------------------------------------- helpers
def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return [i for i, f in enumerate(flags) if f]


SMALL = sieve(20000)


def is_probable_prime(n):
    if n < 2:
        return False
    for p in SMALL[:60]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    bases = SMALL[:13] + [RNG.randrange(2, n - 1) for _ in range(6)]
    for a in bases:
        a %= n
        if a in (0, 1, n - 1):
            continue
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


def brent(n):
    if n % 2 == 0:
        return 2
    while True:
        y, c, m = RNG.randrange(1, n), RNG.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g


def factorint(n):
    out = {}
    for p in SMALL[:200]:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        d = brent(m)
        stack += [d, m // d]
    return out


def omega(n):
    return len(factorint(n))


def Omega(n):
    return sum(factorint(n).values())


def iroot(n, k):
    lo, hi = 0, 1 << (n.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def is_perfect_power(n):
    return any(iroot(n, k) ** k == n for k in range(2, n.bit_length() + 1))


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


def random_prime(bits, cond=None):
    while True:
        c = RNG.getrandbits(bits) | (1 << (bits - 1)) | 1
        if (cond is None or cond(c)) and is_probable_prime(c):
            return c


def crt(residues, moduli):
    x, M = 0, 1
    for r, m in zip(residues, moduli):
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x, M


def poisson(lam):
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= RNG.random()
        if p <= L:
            return k
        k += 1


def small_part_count(Q, y):
    """omega_{<=y}(Q) and the y-rough part of Q (trial division, exact)."""
    cnt = 0
    for p in SMALL:
        if p > y:
            break
        if Q % p == 0:
            cnt += 1
            while Q % p == 0:
                Q //= p
    return cnt, Q


# ---------------------------------------------------------------- checks
def c1_log_reconstruction():
    """C1: O(n) bits of log N determine N (real-arith Lemma 0, SYNTHESIS 5)."""
    ok = True
    for n in (64, 256, 1024):
        N = random_prime(n // 2) * random_prime(n // 2)
        nb = N.bit_length()
        getcontext().prec = int((nb + 60) * 0.30103) + 30
        scale = 2 ** (nb + 5)
        y = Decimal(int(Decimal(N).ln() * scale)) / scale  # |y - log N| < 2^-(nb+5)
        ok &= int(y.exp().to_integral_value()) == N
    # the premise of Lemma 0: one 1-bit window holds omega=2 and omega=3 numbers ...
    a = random_prime(32) * random_prime(32)
    b = random_prime(21) * random_prime(21) * random_prime(22)
    same_window = a.bit_length() == b.bit_length()
    # ... but their logs differ by > 1/max(a,b), visible at about nb+1 bits.
    gap = abs(math.log2(a) - math.log2(b))
    report("C1 log reconstruction", ok and same_window and gap > 0,
           "log N truncated to (bits+5) fractional bits recovers N exactly for "
           "64/256/1024-bit semiprimes; same 1-bit window != same log")


def c2_single_residue():
    """C2: one coprime, non-adaptive residue reveals N (jacobi-escape Thm 2.2)."""
    ok = True
    for n in (64, 512, 2048):
        N = RNG.getrandbits(n) | (1 << (n - 1)) | 1
        a = 1 << (n - 1)
        ok &= math.gcd(a, N) == 1 and a < N and N == a + N % a
    report("C2 residue mod 2^(n-1)", ok,
           "a = 2^(n-1) is coprime to odd n-bit N, a < N, and N = a + (N mod a)")


def c3_crt_small():
    """C3: residues at all primes <= K ~ 0.7n determine N (CRT)."""
    rows, ok = [], True
    for n in (64, 256, 1024, 2048):
        N = RNG.getrandbits(n) | (1 << (n - 1))
        mods, M = [], 1
        for p in SMALL:
            mods.append(p)
            M *= p
            if M > (1 << n):
                break
        x, _ = crt([N % p for p in mods], mods)
        ok &= x == N
        rows.append(f"n={n}:K={mods[-1]}")
    report("C3 CRT, small moduli", ok,
           "N mod q for all primes q <= K reconstructs N; " + ", ".join(rows))


def c4_crt_large():
    """C4: residues at primes r > y = n^2 determine N (gcc.md 1-2 family)."""
    ok, rows = True, []
    for n in (64, 256, 1024):
        N = RNG.getrandbits(n) | (1 << (n - 1))
        y = n * n
        use, M, c = [], 1, y + 1
        while M <= N:
            if is_probable_prime(c):
                use.append(c)
                M *= c
            c += 1
        x, _ = crt([N % p for p in use], use)
        ok &= x == N
        rows.append(f"n={n}: {len(use)} primes in ({y},{use[-1]}]")
    r = random_prime(80)
    N = RNG.getrandbits(64)
    ok &= N % r == N
    report("C4 CRT, large moduli", ok,
           "sigma({N mod r : r > y}) = sigma(N); " + "; ".join(rows) +
           "; and N mod r = N for one prime r > N")


def c5_binomial_parity():
    """C5: same Gaussian limit, equal first m-1 moments, opposite parity, TV = 1."""
    m = 12
    ev = {k: math.comb(m, k) for k in range(0, m + 1, 2)}
    od = {k: math.comb(m, k) for k in range(1, m + 1, 2)}
    se, so = sum(ev.values()), sum(od.values())

    def mom(d, s, j):
        return Fraction(sum(k ** j * w for k, w in d.items()), s)

    equal = all(mom(ev, se, j) == mom(od, so, j) for j in range(1, m))
    differs_at_m = mom(ev, se, m) != mom(od, so, m)
    tv = Fraction(1)  # disjoint supports
    thr_e = Fraction(sum(w for k, w in ev.items() if k >= 7), se)
    thr_o = Fraction(sum(w for k, w in od.items() if k >= 7), so)
    report("C5 Bin(12,1/2) | even vs | odd", equal and differs_at_m and thr_e != thr_o,
           f"moments 1..{m-1} identical, moment {m} differs, TV = {tv}; "
           f"P(X>=7)={float(thr_e):.3f} vs {float(thr_o):.3f}, so equal means do not "
           "control threshold tests")


def c6_grh_ranges():
    """C6: where GRH error terms beat main terms, versus the moduli the notes used."""
    rows, ok = [], True
    eps = 0.05
    for n in (512, 2048, 8192):          # log2 N
        lnN = n * math.log(2)
        lx = n / 2                       # log2 x, x = sqrt(N) = size of p, q
        grh_marginal = lx / 2 - 2 * math.log2(lnN / 2)      # m < sqrt(x)/log^2 x
        grh_bilinear = n / 2 - 6 * math.log2(lnN)           # pq mod r, r < sqrt(N)/log^6 N
        z = n * (0.25 - eps)
        k = math.ceil(math.log(lnN))                         # k = O(log log N) moments
        hist = 64 * n                                        # lcm of n history moduli of 64 bits
        ok &= 2 * z > grh_marginal and k * z > grh_bilinear and hist > n
        rows.append(f"log2N={n}: GRH(p-marginal) m<2^{grh_marginal:.0f}, "
                    f"GRH(bilinear pq) r<2^{grh_bilinear:.0f}, z^2=2^{2*z:.0f}, "
                    f"z^{k}=2^{k*z:.0f}, history modulus ~2^{hist}")
    report("C6 GRH ranges", ok, "z^k leaves every GRH range for k>=2 (marginal) or k>=3 "
           "(bilinear); a CRT-conditioned history modulus exceeds N itself")
    for r in rows:
        print("       " + r)


def c7_omega_vs_Omega():
    """C7: SEMIPRIME is Omega=2; omega=2 plus 'not a perfect power' is not enough."""
    p, q = random_prime(20), random_prime(20)
    N = p * p * q
    ok = omega(12) == 2 and Omega(12) == 3
    ok &= omega(N) == 2 and Omega(N) == 3 and not is_perfect_power(N)
    report("C7 omega vs Omega", ok,
           "omega(12)=2, Omega(12)=3; N=p^2 q has omega=2, is not a perfect power, "
           "and is not a semiprime")


def c8_additive_weights():
    """C8: congruence weights are not count-blind (additive-functional Thm 2)."""
    F = lambda n: sum(1 for p in factorint(n) if p % 4 == 1)
    ok = F(65) == 2 and F(21) == 0 and 65 % 4 == 21 % 4 == 1
    ok &= all(omega(n) == sum(1 for _ in factorint(n)) for n in (30, 210, 65))
    D = 4 * 3 * 5 * 7 * 11 * 13
    p = random_prime(20, lambda c: c % 4 == 1)
    q = random_prime(20, lambda c: c % 4 == 1)
    N = p * q
    p2 = random_prime(20, lambda c: c % 4 == 3 and math.gcd(c, D) == 1)
    target = N * pow(p2, -1, D) % D
    q2 = target + D * RNG.randrange(1 << 8, 1 << 12)
    while not is_probable_prime(q2):
        q2 += D
    N2 = p2 * q2
    ok &= N % D == N2 % D and F(N) == 2 and F(N2) == 0
    report("C8 additive weights", ok,
           f"g=1 is a congruence weight with F=omega; g=1[p=1 mod 4]: F(65)=2, F(21)=0; "
           f"semiprimes with equal residue mod {D} have F=2 and F=0")


def c9_canonical_lift():
    """C9: a fixed lift convention can carry all of N (integer-rank Thm 2)."""
    N = random_prime(40) * random_prime(40)
    canon = [[1, 1], [0, (-1) % N]]          # representatives in [0, N)
    sym = [[1, 1], [0, -1]]                   # representatives in (-N/2, N/2]
    det_c = canon[0][0] * canon[1][1] - canon[0][1] * canon[1][0]
    det_s = sym[0][0] * sym[1][1] - sym[0][1] * sym[1][0]
    ok = det_c != det_s and det_c + 1 == N
    report("C9 canonical lift", ok,
           "det of the [0,N) lift of [[1,1],[0,-1]] is N-1 (recovers N); the symmetric "
           "lift gives -1. Lift dependence does not imply absence of information")


def c10_valuations():
    """C10: exact division is not set difference of prime supports (consistency-gate L1.2)."""
    a, b = 3 * 7 ** 2, 5 * 7
    g = math.gcd(a, b)
    ok = (a // g) % 7 == 0                     # 7 survives the division
    N1 = 48                                    # N1 + 1 = 49
    N2 = 13                                    # N2 + 1 = 14
    same_mod7 = N1 % 7 == N2 % 7
    div1 = ((N1 + 1) // math.gcd(N1 + 1, 7)) % 7 == 0
    div2 = ((N2 + 1) // math.gcd(N2 + 1, 7)) % 7 == 0
    ok &= same_mod7 and div1 != div2
    report("C10 valuations", ok,
           "147/gcd(147,35)=21 still has 7; whether 7 | (N+1)/gcd(N+1,7) depends on "
           "N mod 49, not N mod 7")


def c11_hybrid_boundary(trials=250):
    """C11: a repeated query across a hybrid boundary exposes the simulator."""
    y = 1000
    agree = 0
    for _ in range(trials):
        N = random_prime(24) * random_prime(24)
        Q = N + 2
        true = omega(Q)
        small, _ = small_part_count(Q, y)
        lam = max(0.0, math.log(math.log(Q)) - math.log(math.log(y)))
        sim = small + poisson(lam)
        agree += sim == true
    p_h1 = agree / trials
    report("C11 hybrid boundary", p_h1 < 0.9,
           f"D = [a1 == a2] on a repeated query: Pr=1 in H0 (all real) and in H2 "
           f"(memoized simulator), Pr={p_h1:.2f} in H1 (simulated, then real)")


def c12_prime_atom_distinguisher(trials=300):
    """C12: sampled counts fail poly-time checks on public atoms (gcc Thm 2, gate Thm 1)."""
    y = 1000
    acc_sim = 0
    for _ in range(trials):
        N = random_prime(32) * random_prime(32)
        Q = N + 1
        small, L = small_part_count(Q, y)
        lam = max(0.0, math.log(math.log(Q)) - math.log(math.log(y)))
        s = poisson(lam)
        if L == 1:
            acc = s == 0
        elif is_probable_prime(L) or any(is_probable_prime(iroot(L, k)) and iroot(L, k) ** k == L
                                         for k in range(2, L.bit_length())):
            acc = s == 1
        else:
            acc = s >= 2
        acc_sim += acc
    P = random_prime(64)
    lamP = math.log(math.log(P)) - math.log(math.log(y))
    const_acc = sum(poisson(lamP) == 1 for _ in range(2000)) / 2000
    adv = 1 - acc_sim / trials
    report("C12 public-atom checks", adv > 0.2 and const_acc < 0.6,
           f"check 'large part is 1 / prime power / composite' accepts the true answer "
           f"always and the sampled answer {acc_sim/trials:.2f} of the time (advantage "
           f"{adv:.2f}); constant query P prime: sample = 1 only {const_acc:.2f}")


def c13_symbol_vectors():
    """C13: poly-many residue symbols are not 'a function of N mod a fixed D'."""
    lo, hi = 1 << 14, 1 << 15
    odd_primes = SMALL[1:]
    out = []
    for K in (4, 40):
        qs = odd_primes[:K]
        groups = {}
        for N in range(lo | 1, hi, 2):
            if iroot(N, 2) ** 2 == N:
                continue
            v = tuple(jacobi(q, N) for q in qs)
            groups.setdefault(v, set()).add(omega(N))
        mixed = sum(1 for s in groups.values() if len(s) > 1)
        out.append((K, len(groups), mixed))
    ok = out[0][2] > 0 and out[1][2] == 0
    report("C13 symbol vectors", ok,
           "; ".join(f"K={K}: {g} distinct vectors, {m} mix different omega" for K, g, m in out)
           + " (15-bit window; D grows with K)")


def c14_korselt():
    """C14: an IDZ conjunction can carry count information (jacobi-escape Thm 3.2)."""
    def passes_all(N):
        return all(pow(a, N, N) == a for a in range(N))
    carm = [561, 1105, 1729]
    ok = all(passes_all(N) and omega(N) >= 3 for N in carm)
    semis = [N for N in range(6, 2000) if Omega(N) == 2 and omega(N) == 2]
    ok &= not any(passes_all(N) for N in semis)
    report("C14 Korselt", ok,
           "N | a^N - a for all a holds for 561, 1105, 1729 (omega=3) and for no squarefree "
           "semiprime < 2000; composites passing it have >= 3 prime factors")


def main():
    quick = "--quick" in sys.argv
    c1_log_reconstruction()
    c2_single_residue()
    c3_crt_small()
    c4_crt_large()
    c5_binomial_parity()
    c6_grh_ranges()
    c7_omega_vs_Omega()
    c8_additive_weights()
    c9_canonical_lift()
    c10_valuations()
    c11_hybrid_boundary(100 if quick else 250)
    c12_prime_atom_distinguisher(120 if quick else 300)
    c13_symbol_vectors()
    c14_korselt()
    print(f"\n{sum(RESULTS)}/{len(RESULTS)} checks passed")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
