"""Shared helpers for work/dickson-signs (standard library only).

Imports the permutation-sign helpers (factorize, is_prime, jacobi, perm_sign, ...) from
../permutation-sign/psign.py and adds Dickson polynomials D_k(x, a) and the closed forms of
work/dickson-signs.md.
"""
import os, sys
from math import gcd, isqrt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "permutation-sign"))
from psign import factorize, is_prime, primes_upto, jacobi, chi4, perm_sign, is_perm  # noqa: E402,F401


def dickson(k, x, a, m):
    """D_k(x, a) mod m, i.e. the Lucas sequence V_k(P=x, Q=a): D_k(u + a/u, a) = u^k + (a/u)^k."""
    x %= m
    a %= m
    # fast doubling on (V_j, V_{j+1}, Q^j)
    v0, v1, q = 2 % m, x, 1 % m
    for bit in bin(k)[2:]:
        if bit == "1":
            v0, v1, q = (v0 * v1 - x * q) % m, (v1 * v1 - 2 * q * a) % m, q * q % m * a % m
        else:
            v0, v1, q = (v0 * v0 - 2 * q) % m, (v0 * v1 - x * q) % m, q * q % m
    return v0


def dickson_map(N, k, a):
    return [dickson(k, x, a, N) for x in range(N)]


def leg(a, p):
    """Legendre/Jacobi symbol with a sign convention for +-1 numerators: leg(-1, k) = (-1/k)."""
    return jacobi(a % p, p)


def psi_star(N, a):
    """|T_a(Z/N)| for the conic T_a: x^2 + a y^2 = 1 (odd N, gcd(a, N) = 1): prod p^(e-1) (p - (-a/p))."""
    r = 1
    for p, e in factorize(N).items():
        r *= p ** (e - 1) * (p - jacobi(-a, p))
    return r


def eps_rad(N, a):
    """prod over p | N of (a/p), i.e. the Jacobi symbol (a / rad N)."""
    r = 1
    for p in factorize(N):
        r *= jacobi(a, p)
    return r


def predicted_sign(N, a, k):
    """Closed form: sgn(D_k(., a) on Z/N) = ( (a/N) * |T_a(Z/N)| / k ), with (a/N) the Jacobi symbol in {+-1}."""
    return jacobi(jacobi(a, N), k) * jacobi(psi_star(N, a), k)


def valid(N, k):
    """D_k(x, a) permutes Z/N (gcd(a, N) = 1) iff gcd(k, p^2 - 1) = 1 for every p | N, and also p does not
    divide k when p^2 | N."""
    for p, e in factorize(N).items():
        if gcd(k, p * p - 1) != 1:
            return False
        if e >= 2 and k % p == 0:
            return False
    return True


def sqfree_kernel(n):
    """Squarefree kernel n0 of n > 0 (n = n0 * t^2); trial division, for the small n used here."""
    n0 = 1
    for p, e in factorize(n).items():
        if e % 2:
            n0 *= p
    return n0


def random_prime_between(lo, hi, rng):
    while True:
        k = rng.randrange(lo, hi)
        if k % 2 and is_prime(k):
            return k


def psi_star_f(fac, a):
    """|T_a(Z/N)| from a known factorization {p: e} (used only to play the oracle at sizes where
    trial division is too slow)."""
    r = 1
    for p, e in fac.items():
        r *= p ** (e - 1) * (p - jacobi(-a, p))
    return r


def predicted_sign_f(fac, a, k):
    N = 1
    for p, e in fac.items():
        N *= p ** e
    return jacobi(jacobi(a, N), k) * jacobi(psi_star_f(fac, a), k)
