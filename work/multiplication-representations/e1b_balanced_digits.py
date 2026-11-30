"""E1b. Same as E1 but with balanced digits in (-b/2, b/2].

Negative digits enlarge the family of polynomials with f(b) = N, so more of them may split.
Without nonnegative digits the Brillhart-Filaseta-Odlyzko guarantee is gone: a factor can
evaluate to +-1 at b, giving a trivial split. We count nontrivial splits and trivial ones.

Usage: python3 e1b_balanced_digits.py
"""
import math
import random

import flint

from mrlib import balanced_digits, balanced_semiprime, random_prime


def split_info(N, b):
    d = balanced_digits(N, b)
    if len(d) <= 2 and math.gcd(*[abs(c) for c in d]) == 1:
        return None, False
    content, facs = flint.fmpz_poly(d).factor()
    pieces = []
    if abs(int(content)) != 1:
        pieces.append(abs(int(content)))
    for poly, mult in facs:
        pieces += [abs(int(poly(b)))] * mult
    if len(pieces) <= 1:
        return None, False
    nontriv = {v for v in pieces if 1 < v < N and N % v == 0}
    return nontriv, not nontriv


def main():
    rng = random.Random(20261130)
    print("E1b: balanced-digit polynomials, all bases 3..floor(sqrt N)")
    print(f"{'bits':>4} {'#N':>4} {'mean nontrivial splits':>23} {'mean trivial splits':>20} "
          f"{'med b_min/N^(1/3)':>18}")
    for bits, count in [(20, 150), (24, 100), (28, 40)]:
        nt = tr = 0
        firsts = []
        for _ in range(count):
            N, p, q = balanced_semiprime(bits, rng)
            first = None
            for b in range(3, math.isqrt(N) + 1):
                s, trivial = split_info(N, b)
                if s:
                    nt += 1
                    if first is None:
                        first = b
                elif trivial:
                    tr += 1
            firsts.append(first / N ** (1 / 3) if first else float("inf"))
        firsts.sort()
        print(f"{bits:>4} {count:>4} {nt/count:>23.2f} {tr/count:>20.2f} {firsts[count//2]:>18.2f}")
    rng = random.Random(5)
    tr_primes = nt_primes = 0
    for _ in range(100):
        P = random_prime(24, rng)
        for b in range(3, math.isqrt(P) + 1):
            s, trivial = split_info(P, b)
            nt_primes += bool(s)
            tr_primes += trivial
    print(f"Control, 100 x 24-bit primes: nontrivial splits {nt_primes} (must be 0), "
          f"trivial splits (a factor equal to +-1 at b) {tr_primes}")


if __name__ == "__main__":
    main()
