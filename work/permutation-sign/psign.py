"""Shared helpers for work/permutation-sign (standard library only)."""
from math import gcd
import random

def factorize(n):
    """Trial-division factorization {p: e}; fine for the small n used here."""
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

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
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # deterministic below 3.3e24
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

def jacobi(a, n):
    """Jacobi symbol (a/n), n odd positive."""
    assert n > 0 and n % 2 == 1
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0

def chi4(n):
    """chi_{-4}(n) = (-1/n) for odd n."""
    return 1 if n % 4 == 1 else -1

def mu(n):
    f = factorize(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)

def liouville(n):
    return (-1) ** sum(factorize(n).values())

def carmichael(n):
    lam = 1
    for p, e in factorize(n).items():
        if p == 2:
            l = 1 if e == 1 else 2 if e == 2 else 2 ** (e - 2)
        else:
            l = (p - 1) * p ** (e - 1)
        lam = lam * l // gcd(lam, l)
    return lam

def perm_sign(perm):
    """Sign of a permutation of range(len(perm)) via its cycle decomposition."""
    n = len(perm)
    seen = bytearray(n)
    s = 1
    for i in range(n):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]:
                seen[j] = 1
                j = perm[j]
                L += 1
            if L % 2 == 0:
                s = -s
    return s

def is_perm(perm):
    return len(set(perm)) == len(perm)

def sign_on_subset(perm, subset):
    """Sign of perm restricted to an invariant subset (checks invariance)."""
    idx = {x: i for i, x in enumerate(subset)}
    sub = [idx[perm[x]] for x in subset]  # KeyError if not invariant
    return perm_sign(sub)

def power_map(N, k):
    return [pow(x, k, N) for x in range(N)]

def layered_power_map(N, k):
    """sigma_k(x) = g * ((x/g)^k mod N/g), g = gcd(x, N): a bijection of Z/N whenever gcd(k, lambda(N)) = 1."""
    out = []
    for x in range(N):
        g = gcd(x, N)
        d = N // g
        u = (x // g) % d
        out.append(g * pow(u, k, d) % N)
    return out

def random_prime_3mod4_above(N, rng):
    """A random prime k = 3 (mod 4) in (N, 4N + 20]: valid for every N because k > p + 1 for all p | N."""
    while True:
        k = rng.randrange(N + 2, 4 * N + 21)
        if k % 4 == 3 and is_prime(k):
            return k
