"""E1. Digit polynomials: multiplication = convolution + carries.

For N and a base b, f_{N,b}(x) = sum d_i x^i with d_i the base-b digits of N, so f(b) = N.
If f = g*h in Z[x] (content counts as a factor), then N = g(b)*h(b). By Brillhart-Filaseta-
Odlyzko (1981) a nontrivial factorisation of f always gives a nontrivial factorisation of N,
and f is irreducible whenever N is prime. The question here is quantitative: for how many
bases does the digit polynomial of a semiprime split, and how small is the first such base?
A split at base b means the base-b schoolbook product of the two factors has no carries.

Usage: python3 e1_digit_polys.py            (about a minute)
"""
import math
import random
import sys
import time

import flint

from mrlib import balanced_semiprime, digits, is_probable_prime, isqrt_exact, random_prime


def split_divisors(N, b):
    """Return the set of nontrivial divisors of N exposed by factoring f_{N,b} over Z, or set()."""
    d = digits(N, b)
    deg = len(d) - 1
    g = 0
    for c in d:
        g = math.gcd(g, c)
    if deg == 1 and g == 1:
        return set()
    if deg == 2 and g == 1:
        c0, c1, c2 = d
        if isqrt_exact(c1 * c1 - 4 * c2 * c0) is None:
            return set()
    content, facs = flint.fmpz_poly(d).factor()
    found = set()
    content = int(content)
    if content not in (1, -1):
        found.add(abs(content))
    if len(facs) == 1 and facs[0][1] == 1 and not found:
        return set()
    for poly, mult in facs:
        v = abs(int(poly(b)))
        found.add(v)
    return {v for v in found if 1 < v < N and N % v == 0}


def scan(N, bmax):
    """All bases 2..bmax at which f_{N,b} splits, with the divisors exposed."""
    out = []
    for b in range(2, bmax + 1):
        s = split_divisors(N, b)
        if s:
            out.append((b, s))
    return out


def main():
    rng = random.Random(20261130)
    t0 = time.time()
    print("E1: digit-polynomial splits for balanced semiprimes N = pq, all bases 2..floor(sqrt N)")
    print(f"{'bits':>4} {'#N':>4} {'mean#splits':>11} {'med b_min/N^(1/3)':>18} "
          f"{'med b_min/sqrt(N)':>18} {'P(split b<=64)':>15} {'P(split b<=N^(1/4))':>20} "
          f"{'P(split b<=N^(1/3))':>20} {'bad':>4}")
    for bits, count in [(20, 200), (24, 150), (28, 80), (32, 40), (36, 15)]:
        nsplits, ratios3, ratios2 = [], [], []
        small64 = quarter = third = bad = 0
        for _ in range(count):
            N, p, q = balanced_semiprime(bits, rng)
            r = math.isqrt(N)
            hits = scan(N, r)
            for b, s in hits:
                if not s <= {p, q}:
                    bad += 1
            nsplits.append(len(hits))
            if hits:
                bmin = hits[0][0]
                ratios3.append(bmin / N ** (1 / 3))
                ratios2.append(bmin / math.sqrt(N))
                small64 += bmin <= 64
                quarter += bmin <= N ** 0.25
                third += bmin <= N ** (1 / 3)
            else:
                ratios3.append(float("inf"))
                ratios2.append(float("inf"))
        ratios3.sort()
        ratios2.sort()
        print(f"{bits:>4} {count:>4} {sum(nsplits)/count:>11.2f} {ratios3[count//2]:>18.2f} "
              f"{ratios2[count//2]:>18.3f} {small64/count:>15.3f} {quarter/count:>20.3f} "
              f"{third/count:>20.3f} {bad:>4}")
        sys.stdout.flush()

    # Where do the splitting bases sit?  Histogram of log_N(b) over all splits, 28-bit semiprimes.
    rng = random.Random(7)
    hist = [0] * 10
    total = 0
    deg_hist = {}
    for _ in range(80):
        N, p, q = balanced_semiprime(28, rng)
        for b, s in scan(N, math.isqrt(N)):
            e = math.log(b) / math.log(N)
            hist[min(9, int(e * 20))] += 1
            dg = len(digits(N, b)) - 1
            deg_hist[dg] = deg_hist.get(dg, 0) + 1
            total += 1
    print("\nPosition of splitting bases, 80 x 28-bit semiprimes: histogram of log_N(b) in bins of 0.05")
    for i, h in enumerate(hist):
        print(f"  [{i*0.05:.2f},{(i+1)*0.05:.2f}): {h}")
    print("  by degree of f_{N,b}:", dict(sorted(deg_hist.items())), " total", total)

    # Controls.
    rng = random.Random(11)
    prime_splits = 0
    for _ in range(100):
        P = random_prime(24, rng)
        prime_splits += len(scan(P, math.isqrt(P)))
    print(f"\nControl: 100 random 24-bit primes, total splits over all bases <= sqrt(P): {prime_splits}"
          " (BFO theorem predicts 0)")

    # Numbers with more prime factors: N = p*q*r with three ~8-bit primes (24 bits).
    rng = random.Random(13)
    tot, first = 0, []
    for _ in range(100):
        while True:
            a, b_, c = (random_prime(8, rng) for _ in range(3))
            if len({a, b_, c}) == 3:
                break
        N = a * b_ * c
        hits = scan(N, math.isqrt(N))
        tot += len(hits)
        first.append(hits[0][0] if hits else float("inf"))
    first.sort()
    print(f"3-almost-primes (three 8-bit primes, ~24 bits): mean #splits {tot/100:.2f}, "
          f"median b_min {first[50]}, P(b_min<=64) {sum(f<=64 for f in first)/100:.2f}")
    print(f"elapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
