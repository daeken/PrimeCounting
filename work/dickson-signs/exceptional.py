"""The exceptional set of the QR reduction (work/dickson-signs.md, section 3).

The test for a non-residue x fails only if S(x) = {p | N : (x/p) = -1} has even size and prod_{p in S} (p^2 - 1)
is a perfect square. For |S| = 2 that means sqf(p^2 - 1) = sqf(q^2 - 1): p and q lie in one Pell family
X^2 - d Y^2 = 1. This script groups the primes p < X by d = sqf(p^2 - 1), lists every class with two or
more primes, checks with exact integers that (p^2 - 1)(q^2 - 1) is a square for every pair in a class, and
checks the Pell gap of Lemma 3.2: q >= 2p + sqrt(3(p^2 - 1)) > 3.6p for every such pair p < q.
Usage: python3 exceptional.py [X]
"""
import sys, time
from math import isqrt
from collections import defaultdict

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6
t0 = time.time()
spf = list(range(X + 2))
for i in range(2, int((X + 1) ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, X + 2, i):
            if spf[j] == j:
                spf[j] = i

def fac(n):
    f = {}
    while n > 1:
        p = spf[n]
        f[p] = f.get(p, 0) + 1
        n //= p
    return f

primes = [p for p in range(3, X + 1, 2) if spf[p] == p]
classes = defaultdict(list)
for p in primes:
    f = fac(p - 1)
    for r, e in fac(p + 1).items():
        f[r] = f.get(r, 0) + e
    d = 1
    for r, e in f.items():
        if e % 2:
            d *= r
    classes[d].append(p)

multi = {d: ps for d, ps in classes.items() if len(ps) >= 2}
pairs = sum(len(ps) * (len(ps) - 1) // 2 for ps in multi.values())
print(f"odd primes below {X}: {len(primes)}; classes d = sqf(p^2 - 1): {len(classes)}")
print(f"classes holding >= 2 primes: {len(multi)}; exceptional pairs (p, q): {pairs} "
      f"out of {len(primes) * (len(primes) - 1) // 2} pairs")
for d, ps in sorted(multi.items(), key=lambda t: t[1][0]):
    print(f"  d = {d:>14d}: primes {ps}")
not_square = gap_fail = 0
min_ratio = None
for d, ps in multi.items():
    for i, p in enumerate(ps):
        for q in ps[i + 1:]:
            prod = (p * p - 1) * (q * q - 1)
            if isqrt(prod) ** 2 != prod:
                not_square += 1
            if not (q > 2 * p and (q - 2 * p) ** 2 >= 3 * (p * p - 1)):
                gap_fail += 1
            if min_ratio is None or q / p < min_ratio[0]:
                min_ratio = (q / p, p, q)
print(f"pairs whose (p^2 - 1)(q^2 - 1) is not a square: {not_square}")
print(f"pairs violating the Pell gap q >= 2p + sqrt(3(p^2 - 1)) (Lemma 3.2): {gap_fail}")
print(f"smallest ratio q/p over all pairs: {min_ratio[0]:.3f} at (p, q) = ({min_ratio[1]}, {min_ratio[2]})")
print(f"time {time.time() - t0:.1f}s")
