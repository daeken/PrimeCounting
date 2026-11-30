"""Brute-force checks of the elementary identities quoted in work/multiplication-representations.md.

Each check prints one line and asserts. Nothing here is evidence about complexity; it only confirms
that the algebra quoted in the note is stated correctly.

  F1  d_k(N) is a polynomial in k of degree Omega(N), and d_{-1}(N) = mu(N)            (section 3.2)
  F2  Kronecker-Hurwitz: sum_t H(4N - t^2) = 2 sigma(N) - sum_{d|N} min(d, N/d)          (section 3.4)
  F3  homotopy types of lens spaces L(N, q), N odd: |(Z/N)^x / (+-squares)| = 2^w or 2^(w-1)  (3.9)
  F4  SL_2(Z/N) on (Z/N)^2: d(N) orbits; |Fix(g)| > 1 iff gcd(2 - tr g, N) > 1; for squarefree N
      the mass of the mean on g with gcd(2 - tr g, N) = 1 is prod(1 - a_p) and on tr g = 2 mod N is
      prod(1 + a_p), a_p = p/(p^2 - 1), so the rest, d(N) - 2 - O(sum 1/(p p')), is on factor witnesses (4.10)
  F5  coprime base of {m, N} for an N-unit m: one element iff m^j = N^i                    (section 5, T2)

Usage: python3 facts_check.py      (under a minute)
"""
import math
from fractions import Fraction
from itertools import product

from mrlib import factorize_small


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def omega_big(n):
    return sum(factorize_small(n).values())


def mu(n):
    f = factorize_small(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def d_k(n, k):
    """Number of ordered k-fold factorizations, extended to all integers k by the binomial formula."""
    out = Fraction(1)
    for p, a in factorize_small(n).items():
        c = Fraction(1)
        for i in range(a):                      # C(k + a - 1, a)
            c *= Fraction(k + a - 1 - i, i + 1)
        out *= c
    return out


def check_f1(limit=400):
    for n in range(2, limit):
        # finite differences of order Omega+1 vanish, order Omega does not
        w = omega_big(n)
        vals = [d_k(n, k) for k in range(0, w + 3)]
        diffs = vals
        for _ in range(w):
            diffs = [b - a for a, b in zip(diffs, diffs[1:])]
        assert all(x == diffs[0] for x in diffs) and diffs[0] != 0, n
        assert d_k(n, -1) == mu(n), n
    print(f"F1 ok: d_k(N) has degree Omega(N) in k and d_(-1) = mu, for 2 <= N < {limit}")


def hurwitz_H(n):
    """Hurwitz class number H(n) for n >= 0 (H(0) = -1/12), by reduced forms of discriminant -n."""
    if n == 0:
        return Fraction(-1, 12)
    if n % 4 in (1, 2):
        return Fraction(0)
    total = Fraction(0)
    a = 1
    while 3 * a * a <= n:
        for b in range(-a + 1, a + 1):
            if (b * b + n) % (4 * a):
                continue
            c = (b * b + n) // (4 * a)
            if c < a or (c == a and b < 0):
                continue
            w = Fraction(1)
            if a == b == c:
                w = Fraction(1, 3)
            elif b == 0 and a == c:
                w = Fraction(1, 2)
            total += w
        a += 1
    return total


def check_f2(limit=300):
    for N in range(1, limit):
        lhs = sum(hurwitz_H(4 * N - t * t) for t in range(-2 * math.isqrt(N) - 1, 2 * math.isqrt(N) + 2)
                  if 4 * N - t * t >= 0)
        rhs = 2 * sum(divisors(N)) - sum(min(d, N // d) for d in divisors(N))
        assert lhs == rhs, (N, lhs, rhs)
    print(f"F2 ok: Kronecker-Hurwitz relation for 1 <= N < {limit}")


def check_f3(limit=600):
    for N in range(3, limit, 2):
        units = [q for q in range(1, N) if math.gcd(q, N) == 1]
        pm_sq = {(s * x * x) % N for x in units for s in (1, -1)}
        classes = len(units) // len(pm_sq)
        w = len(factorize_small(N))
        minus_one_square = all(p % 4 == 1 for p in factorize_small(N))
        assert classes == (2 ** w if minus_one_square else 2 ** (w - 1)), N
    print(f"F3 ok: homotopy-type count of lens spaces L(N, q) is 2^w or 2^(w-1) for odd 3 <= N < {limit}")


def check_f4(Ns=(6, 9, 10, 12, 15, 21)):
    for N in Ns:
        vecs = list(product(range(N), repeat=2))
        G = [(a, b, c, d) for a, b, c, d in product(range(N), repeat=4) if (a * d - b * c) % N == 1]
        fix_total = 0
        for a, b, c, d in G:
            fix = sum(1 for x, y in vecs if (a * x + b * y) % N == x and (c * x + d * y) % N == y)
            fix_total += fix
            g = math.gcd((2 - a - d) % N, N)
            assert (fix > 1) == (g > 1), (N, (a, b, c, d))
        assert fix_total % len(G) == 0 and fix_total // len(G) == len(divisors(N)), N
    print(f"F4 ok: SL_2(Z/N) has d(N) orbits on (Z/N)^2 and |Fix(g)| > 1 iff gcd(2 - tr g, N) > 1, N in {Ns}")
    # mass decomposition, brute force against the product formula, squarefree N
    for N in (15, 21, 35, 30):
        vecs = list(product(range(N), repeat=2))
        G = [(a, b, c, d) for a, b, c, d in product(range(N), repeat=4) if (a * d - b * c) % N == 1]
        m1 = mN = mW = Fraction(0)
        for a, b, c, d in G:
            fix = sum(1 for x, y in vecs if (a * x + b * y) % N == x and (c * x + d * y) % N == y)
            g = math.gcd((2 - a - d) % N, N)
            if g == 1:
                m1 += fix
            elif g == N:
                mN += fix
            else:
                mW += fix
        m1, mN, mW = m1 / len(G), mN / len(G), mW / len(G)
        ps = list(factorize_small(N))
        ap = [Fraction(p, p * p - 1) for p in ps]
        assert m1 == math.prod(1 - x for x in ap) and mN == math.prod(1 + x for x in ap), N
        assert m1 + mN + mW == len(divisors(N)), N
    rows = []
    for ps in ((101,), (101, 103), (101, 103, 107), (101, 103, 107, 109)):
        ap = [Fraction(p, p * p - 1) for p in ps]
        m1, mN = math.prod(1 - x for x in ap), math.prod(1 + x for x in ap)
        rows.append(f"w={len(ps)}: d(N)={2 ** len(ps)}, gcd=1 part {float(m1):.4f}, tr=2 mod N part {float(mN):.4f}, "
                    f"witness part {float(2 ** len(ps) - m1 - mN):.4f}")
    print("F4b ok: mean |Fix(g)| = d(N) splits as prod(1 - a_p) + prod(1 + a_p) + (factor-witness mass), "
          "checked by brute force for N in (15, 21, 35, 30); e.g. primes near 100:")
    for r in rows:
        print("      " + r)


def coprime_base(nums):
    """Factor refinement (naive, quadratic): pairwise coprime base B with every input a product of
    powers of elements of B."""
    base = [x for x in nums if x > 1]
    changed = True
    while changed:
        changed = False
        for i in range(len(base)):
            for j in range(i + 1, len(base)):
                g = math.gcd(base[i], base[j])
                if g > 1:
                    x, y = base[i], base[j]
                    new = [g, x // g, y // g]
                    base = [b for k, b in enumerate(base) if k not in (i, j)] + [t for t in new if t > 1]
                    changed = True
                    break
            if changed:
                break
    return sorted(set(base))


def check_f5():
    import random
    rng = random.Random(5)
    primes = [p for p in range(3, 200) if all(p % r for r in range(2, int(p ** 0.5) + 1))]
    for _ in range(2000):
        ps = rng.sample(primes, rng.randint(1, 3))
        N = math.prod(p ** rng.randint(1, 3) for p in ps)
        m = math.prod(p ** rng.randint(0, 4) for p in ps)
        if m == 1:
            continue
        B = coprime_base([m, N])
        dependent = any(m ** j == N ** i for i in range(1, 8) for j in range(1, 8))
        assert (len(B) == 1) == dependent, (m, N, B)
        if len(B) > 1:
            assert all(1 < math.gcd(b, N) < N for b in B), (m, N, B)
    print("F5 ok: for N-units m, the coprime base of {m, N} is a single element iff m^j = N^i; "
          "otherwise every base element shares a proper factor with N")


if __name__ == "__main__":
    check_f1()
    check_f2()
    check_f3()
    check_f4()
    check_f5()
