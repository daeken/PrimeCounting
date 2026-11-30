"""Number-theory utilities for the real/integer-arithmetic probe.
Pure stdlib (no sympy/gmpy); uses Python's native bigints and pow().
All randomness seeded for reproducibility by the caller.
"""
import random
import math

# ---------- primality ----------
_SMALL_PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]

def is_probable_prime(n, rounds=40, rng=None):
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    rng = rng or random
    for _ in range(rounds):
        a = rng.randrange(2, n - 1)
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
    """Random prime with exactly `bits` bits (top bit set)."""
    if bits < 2:
        return 2
    while True:
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(n, rounds=25, rng=rng):
            return n

# ---------- strong-liar (Monier) EXACT count, needs factorization ----------
def strong_liar_count_squarefree(primes):
    """EXACT number of strong (Miller-Rabin) liars in [1, N-1] for
    N = prod(primes), squarefree, via Monier's formula.
    primes: list of DISTINCT odd primes. Returns integer count."""
    r = len(primes)
    s_list = []
    d_list = []
    for p in primes:
        m = p - 1
        s = 0
        while m % 2 == 0:
            m //= 2
            s += 1
        s_list.append(s)
        d_list.append(m)  # odd part of p-1
    N = 1
    for p in primes:
        N *= p
    # n-1 = 2^S * D
    m = N - 1
    S = 0
    while m % 2 == 0:
        m //= 2
        S += 1
    D = m
    prod_gcd = 1
    for d_i in d_list:
        prod_gcd *= math.gcd(D, d_i)
    nu = min(s_list)
    # (2^{r*nu}-1)/(2^r-1)
    geom = (pow(2, r * nu) - 1) // (pow(2, r) - 1)
    return (1 + geom) * prod_gcd

def strong_liar_count_bruteforce(N):
    """Brute-force count of strong liars in [1,N-1] (for unit tests, small N)."""
    d = N - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    cnt = 0
    for a in range(1, N):
        if math.gcd(a, N) != 1:
            continue
        x = pow(a, d, N)
        if x == 1 or x == N - 1:
            cnt += 1
            continue
        witness = False
        for _ in range(s - 1):
            x = x * x % N
            if x == N - 1:
                witness = True
                break
        if witness:
            cnt += 1
    return cnt
