"""glib.py -- shared helpers for work/growing-identity.

Dependencies: numpy and python-flint (`pip install python-flint numpy`).

Contents
  * labelling helpers (they FACTOR N; never used inside a test being studied):
    spf_sieve, factorize, omega_class, is_prime, random_prime
  * small-number helpers: ord_mod, aks_shape (the AKS rule "least prime r with
    ord_r(N) > B", r not dividing N)
  * arithmetic in R_N = (Z/N)[X]/(X^r - 1) via flint.nmod_poly (word-size N,
    i.e. N < 2^63) or flint.fmpz_mod_poly (any N): Ring.elem, Ring.pow,
    Ring.sigma (the automorphism X -> X^k), Ring.is_zero, Ring.coeff0.
"""
import random
from math import gcd

import numpy as np
import flint

# ----------------------------------------------------------------- labelling


def spf_sieve(limit):
    """smallest-prime-factor table for 0..limit (numpy int32), vectorised."""
    spf = np.zeros(limit + 1, dtype=np.int32)
    r = int(limit ** 0.5) + 1
    small = np.ones(r + 1, dtype=bool)
    small[:2] = False
    for i in range(2, int(r ** 0.5) + 1):
        if small[i]:
            small[i * i:: i] = False
    for p in np.nonzero(small)[0]:
        p = int(p)
        block = spf[p * p:: p]
        block[block == 0] = p
        spf[p] = p
    zero = spf == 0
    idx = np.nonzero(zero)[0]
    spf[idx] = idx  # remaining entries are primes (or 0, 1)
    return spf


def factorize(n, spf):
    f = {}
    while n > 1:
        p = int(spf[n])
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


def omega_class(f):
    """class label of an integer from its factorisation dict."""
    Om = sum(f.values())
    om = len(f)
    if Om == 1:
        return "prime"
    if Om == 2:
        return "pq" if om == 2 else "p^2"
    if Om == 3:
        return "pqr" if om == 3 else "Om3-nonsq"
    return "Om>=4"


CLASSES = ["prime", "pq", "p^2", "pqr", "Om3-nonsq", "Om>=4"]


def is_prime(n):
    """BPSW-type probable-prime test (flint).  fmpz.is_prime() would also prove
    primality, which is slow for large primes and, in python-flint 0.9.0, can hang on
    Carmichael numbers that are strong pseudoprimes to base 2 (seen on 127-bit
    Chernick numbers, e.g. 35829551005176608853992685119210691241)."""
    return n >= 2 and bool(flint.fmpz(n).is_probable_prime())


def random_prime(bits, rng=random, cond=lambda p: True):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if cond(p) and is_prime(p):
            return p


def jacobi(a, n):
    """Jacobi symbol (a/n), n odd positive."""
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


# ----------------------------------------------------------------- small numbers


def ord_mod(a, r):
    """multiplicative order of a mod r (gcd(a, r) = 1, r small)."""
    a %= r
    if r == 1:
        return 1
    x, k = a, 1
    while x != 1:
        x = x * a % r
        k += 1
        if k > r:
            raise ValueError("not a unit")
    return k


def _small_primes(limit):
    s = np.ones(limit + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i:: i] = False
    return [int(x) for x in np.nonzero(s)[0]]


SMALL_PRIMES = _small_primes(200000)


def aks_shape(N, B):
    """AKS shape rule: least prime r with r not dividing N and ord_r(N) > B."""
    for r in SMALL_PRIMES:
        if r <= B + 1:
            continue  # ord_r(N) <= r - 1 <= B
        if N % r == 0:
            continue
        if ord_mod(N % r, r) > B:
            return r
    raise ValueError("no shape found")


# ----------------------------------------------------------------- (Z/N)[X]/(X^r - 1)


class Ring:
    """(Z/N)[X]/(X^r - 1).  Elements are flint polynomials of degree < r."""

    def __init__(self, N, r):
        self.N, self.r = N, r
        if N < (1 << 63):
            self.word = True
            self.mod = flint.nmod_poly([N - 1] + [0] * (r - 1) + [1], N)
        else:
            self.word = False
            self.ctx = flint.fmpz_mod_poly_ctx(N)
            self.mod = self.ctx([N - 1] + [0] * (r - 1) + [1])

    def elem(self, coeffs):
        """coefficients low degree first; reduced mod X^r - 1."""
        c = [0] * self.r
        for i, v in enumerate(coeffs):
            c[i % self.r] = (c[i % self.r] + v) % self.N
        if self.word:
            return flint.nmod_poly(c, self.N)
        return self.ctx(c)

    def X_pow(self, e, coef=1):
        """coef * X^(e mod r)."""
        c = [0] * self.r
        c[e % self.r] = coef % self.N
        return self.elem(c)

    def pow(self, g, e):
        if e == 0:
            return self.elem([1])
        return g.pow_mod(e, self.mod)

    def mul(self, a, b):
        return (a * b) % self.mod

    def coeffs(self, g):
        c = [int(x) for x in g.coeffs()]
        return c + [0] * (self.r - len(c))

    def sigma(self, g, k):
        """automorphism X -> X^k (k coprime to r)."""
        c = self.coeffs(g)
        out = [0] * self.r
        for i, v in enumerate(c):
            if v:
                j = i * k % self.r
                out[j] = (out[j] + v) % self.N
        return self.elem(out)

    def is_zero(self, g):
        return g.is_zero()

    def coeff0(self, g):
        return self.coeffs(g)[0]


def lcm(a, b):
    return a // gcd(a, b) * b
