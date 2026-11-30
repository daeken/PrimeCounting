"""Shared helpers for work/multiplication-representations experiments.
Standard library plus python-flint (pip install python-flint) for polynomial factoring.
"""
import math
import random

_SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]


def is_probable_prime(n):
    """Deterministic Miller-Rabin for n < 3.3e24, strong probable prime beyond."""
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _SMALL_PRIMES[:13]:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits, rng):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(p):
            return p


def balanced_semiprime(bits, rng):
    """N = p*q with p, q distinct primes of bits//2 bits each (N has bits or bits-1 bits)."""
    h = bits // 2
    while True:
        p, q = random_prime(h, rng), random_prime(bits - h, rng)
        if p != q:
            return min(p, q) * max(p, q), min(p, q), max(p, q)


def factorize_small(n):
    """Trial division; only for small n (experiments)."""
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def Omega(n):
    return sum(factorize_small(n).values())


def digits(n, b):
    """Base-b digits of n, least significant first."""
    out = []
    while n:
        n, r = divmod(n, b)
        out.append(r)
    return out or [0]


def balanced_digits(n, b):
    """Balanced base-b digits in (-b/2, b/2], least significant first."""
    out = []
    while n:
        r = n % b
        if r > b // 2:
            r -= b
        out.append(r)
        n = (n - r) // b
    return out or [0]


def isqrt_exact(m):
    if m < 0:
        return None
    r = math.isqrt(m)
    return r if r * r == m else None
