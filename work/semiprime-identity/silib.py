"""silib.py -- small shared library for work/semiprime-identity.

Pure Python (no third-party deps).  Big-integer safe: every routine works for
arbitrary-size moduli, which matters because the indistinguishable-pair
construction (fixed_shape_pairs.py) produces 3-almost-primes of several
hundred bits.

Contents
  * primality / factoring helpers for *labelling* inputs (never used inside a
    test being studied): is_probable_prime, small_factor_table, Omega, omega
  * jacobi symbol
  * arithmetic in R = (Z/n)[X]/(h(X)) for a monic h given by its coefficient
    list (low degree first): mul, powmod.  h = X^r - 1 gets a fast path.
"""
import random
from math import gcd

# ---------------------------------------------------------------- primality
_SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]


def is_probable_prime(n, rounds=24):
    """Miller-Rabin with fixed small bases + random bases (labelling only)."""
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    bases = _SMALL_PRIMES[:12] + [random.randrange(2, n - 1) for _ in range(rounds)]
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


def random_prime(bits, cond=lambda p: True, rng=random):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if cond(p) and is_probable_prime(p):
            return p


def spf_table(limit):
    """smallest-prime-factor sieve for 0..limit."""
    spf = list(range(limit + 1))
    i = 2
    while i * i <= limit:
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def factor_small(n, spf):
    f = {}
    while n > 1:
        p = spf[n]
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


# ---------------------------------------------------------------- symbols
def jacobi(a, n):
    """Jacobi symbol (a/n), n odd positive."""
    assert n > 0 and n % 2 == 1
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


# ---------------------------------------------------------------- (Z/n)[X]/(h)
def cyc(r):
    """coefficient list of X^r - 1 (monic, low degree first)."""
    h = [0] * (r + 1)
    h[0] = -1
    h[r] = 1
    return h


def _reduce(c, h, n):
    """reduce polynomial c (list) modulo monic h and n."""
    d = len(h) - 1
    c = [x % n for x in c]
    for i in range(len(c) - 1, d - 1, -1):
        coef = c[i]
        if coef:
            # X^i = X^(i-d) * X^d,  X^d = -(h_0 + ... + h_{d-1} X^{d-1})
            for j in range(d):
                if h[j]:
                    c[i - d + j] = (c[i - d + j] - coef * h[j]) % n
        c[i] = 0
    c = c[:d] + [0] * max(0, d - len(c))
    return c


def mul(a, b, h, n):
    d = len(h) - 1
    # fast path for X^r - 1
    if h[0] == -1 and all(x == 0 for x in h[1:d]) and h[d] == 1:
        c = [0] * d
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k >= d:
                            k -= d
                        c[k] += ai * bj
        return [x % n for x in c]
    c = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                c[i + j] += ai * bj
    return _reduce(c, h, n)


def elem(coeffs, h, n):
    return _reduce(list(coeffs), h, n)


def powmod(a, e, h, n):
    d = len(h) - 1
    result = elem([1], h, n)
    base = elem(a, h, n)
    if e < 0:
        raise ValueError("negative exponent")
    while e:
        if e & 1:
            result = mul(result, base, h, n)
        e >>= 1
        if e:
            base = mul(base, base, h, n)
    return result


def is_zero(a, n):
    return all(x % n == 0 for x in a)


def add(a, b, n):
    return [(x + y) % n for x, y in zip(a, b)]


def sub(a, b, n):
    return [(x - y) % n for x, y in zip(a, b)]


def lcm(a, b):
    return a // gcd(a, b) * b
