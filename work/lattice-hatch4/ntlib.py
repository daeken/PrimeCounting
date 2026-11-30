"""Minimal number-theory helpers (no sympy dependency).

Deterministic Miller-Rabin for n < 3.3e24, probabilistic (fixed bases) above.
Prime generation for magnitude-matched omega-class samples.
"""
import random

_SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]


def is_probable_prime(n, rounds=12, rng=None):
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
    # deterministic witnesses good well past our sizes, plus random extras
    witnesses = list(_SMALL_PRIMES)
    rng = rng or random
    for _ in range(rounds):
        witnesses.append(rng.randrange(2, n - 1))
    for a in witnesses:
        a %= n
        if a < 2:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime_bits(bits, rng):
    """A random prime with exactly `bits` bits (top bit set)."""
    assert bits >= 2
    while True:
        cand = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(cand, rng=rng):
            return cand


def make_N_with_omega(omega, total_bits, rng, frac_window=(0.0, 0.05),
                      max_tries=20000):
    """Product of `omega` DISTINCT primes of ~equal bit-length, with
    N pinned to exactly total_bits and frac(log2 N) inside frac_window.

    Returns (N, [primes]) or raises on repeated failure.
    """
    import math
    per = total_bits // omega
    lo, hi = frac_window
    for _ in range(max_tries):
        primes = []
        ok = True
        # distribute leftover bits across the first few primes
        sizes = [per] * omega
        leftover = total_bits - per * omega
        for i in range(leftover):
            sizes[i] += 1
        seen = set()
        for b in sizes:
            # retry a few times to keep primes distinct
            for _ in range(20):
                p = random_prime_bits(b, rng)
                if p not in seen:
                    seen.add(p)
                    primes.append(p)
                    break
            else:
                ok = False
                break
        if not ok:
            continue
        N = 1
        for p in primes:
            N *= p
        if N.bit_length() != total_bits:
            continue
        f = math.log2(N) - (total_bits - 1)  # frac part of log2 above the msb
        # log2(N) in [total_bits-1, total_bits); fractional offset above msb:
        frac = math.log2(N) - math.floor(math.log2(N))
        if lo <= frac < hi:
            return N, sorted(primes)
    raise RuntimeError(f"could not sample omega={omega} at {total_bits} bits")


if __name__ == "__main__":
    rng = random.Random(1)
    for w in (2, 3, 4):
        N, ps = make_N_with_omega(w, 192, rng)
        import math
        print(f"omega={w} bits={N.bit_length()} frac={math.log2(N)%1:.3f} "
              f"primes_bits={[p.bit_length() for p in ps]}")
