"""Small number-theory helpers (standard library only)."""
import math, random

def factorize(n):
    """Trial division (fine for the small ranges used here)."""
    fac = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac

def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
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

def random_prime(bits, rng, cond=None):
    while True:
        p = rng.randrange(1 << (bits - 1), 1 << bits) | 1
        if is_probable_prime(p) and (cond is None or cond(p)):
            return p

def iroot(n, k):
    """floor(n^(1/k))."""
    if n < 2:
        return n
    x = int(round(n ** (1.0 / k))) if n < (1 << 1000) else 1 << ((n.bit_length() + k - 1) // k)
    while x ** k > n:
        x -= 1
    while (x + 1) ** k <= n:
        x += 1
    return x

def rad(fac):
    r = 1
    for p in fac:
        r *= p
    return r

def core_m(fac, m):
    """c_m(N) = product of p with m not dividing v_p(N)."""
    r = 1
    for p, e in fac.items():
        if e % m:
            r *= p
    return r

def free_part(fac, m):
    """F_m(N) = prod p^(v_p mod m)."""
    r = 1
    for p, e in fac.items():
        r *= p ** (e % m)
    return r

def kfree(fac, k):
    return all(e < k for e in fac.values())

def Omega(fac):
    return sum(fac.values())

def omega(fac):
    return len(fac)
