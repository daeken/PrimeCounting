"""Closed form for the sign of the Dickson permutation D_k(x, a) of Z/N (work/dickson-signs.md, section 1).

T1  local sign on F_p:  sgn = ( (a/p) * (p - (-a/p)) / k )            all a in F_p^*, valid odd k
T2  Hensel factor:      T_a(p) = ( prod_x D_k'(x, a) / p ) = ( (a/p) p / k )   valid odd k, gcd(k, p) = 1
T3  composite N (odd, any exponents), gcd(a, N) = 1, valid k:
        sgn(D_k(., a) on Z/N) = ( (a/N) * |T_a(Z/N)| / k ),  (a/N) the Jacobi symbol,
        |T_a(Z/N)| = #{x^2 + a y^2 = 1 over Z/N} = prod p^(e-1) (p - (-a/p))
T4  the point count |T_a(Z/N)| itself, by brute force on small N
T5  invalid k (gcd(k, p^2 - 1) > 1 for some p | N) never gives a permutation
Usage: python3 check_formula.py [Nmax]
"""
import sys, time, random
from dsign import *

Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 600
rng = random.Random(20261130)
fails = []
counts = {}
def check(tag, cond, *info):
    counts[tag] = counts.get(tag, 0) + 1
    if not cond:
        fails.append((tag,) + info)
        if len(fails) <= 20:
            print("FAIL", tag, *info)

t0 = time.time()
odd_k = [k for k in range(1, 62, 2)]

# T1: local sign on F_p, every a in F_p^*, every valid odd k < 62
for p in primes_upto(150)[1:]:
    for k in odd_k:
        if gcd(k, p * p - 1) != 1:
            continue
        for a in range(1, p):
            perm = dickson_map(p, k, a)
            if not is_perm(perm):
                check("T1-perm", False, p, k, a)
                continue
            pred = jacobi(jacobi(a, p) * (p - jacobi(-a, p)), k)
            check("T1", perm_sign(perm) == pred, p, k, a)

# T2: Hensel factor; D_k'(x, a) = k * E_{k-1}(x, a), E_0 = 1, E_1 = x, E_n = x E_{n-1} - a E_{n-2}
def E(n, x, a, m):
    e0, e1 = 1 % m, x % m
    if n == 0:
        return e0
    for _ in range(n - 1):
        e0, e1 = e1, (x * e1 - a * e0) % m
    return e1
for p in primes_upto(400)[1:]:
    for k in odd_k:
        if k == 1 or gcd(k, p * p - 1) != 1 or k % p == 0:
            continue
        for a in rng.sample(range(1, p), min(p - 1, 6)):
            prod = 1
            for x in range(p):
                prod = prod * k * E(k - 1, x, a, p) % p
            check("T2", jacobi(prod, p) == jacobi(jacobi(a, p) * p, k), p, k, a)

# T3: composite N, small valid k and random primes k in (N + 1, 4N]
A_LIST = [-1, 1, 2, -2, 3, -3, 5, 7]
for N in range(3, Nmax + 1, 2):
    ks = [k for k in (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37) if valid(N, k)][:3]
    ks += [random_prime_between(N + 2, 4 * N + 20, rng) for _ in range(2)]
    for a in A_LIST:
        if gcd(a, N) != 1:
            continue
        for k in ks:
            perm = dickson_map(N, k, a)
            if not is_perm(perm):
                check("T3-perm", False, N, k, a)
                continue
            check("T3", perm_sign(perm) == predicted_sign(N, a, k), N, k, a)
            if jacobi(eps_rad(N, a), k) != jacobi(jacobi(a, N), k):
                # (a / rad N) would predict the wrong sign here: these cases pin the Jacobi symbol (a/N)
                counts["T3 (a/N) != (a/rad N)"] = counts.get("T3 (a/N) != (a/rad N)", 0) + 1
            if len(factorize(N)) < sum(factorize(N).values()):
                counts["T3 non-squarefree"] = counts.get("T3 non-squarefree", 0) + 1

# T4: point counts of x^2 + a y^2 = 1 over Z/N
for N in range(3, 160, 2):
    for a in (-1, 1, 2, 3, -3):
        if gcd(a, N) != 1:
            continue
        sq = {}
        for y in range(N):
            sq.setdefault(a * y * y % N, 0)
            sq[a * y * y % N] += 1
        cnt = sum(sq.get((1 - x * x) % N, 0) for x in range(N))
        check("T4", cnt == psi_star(N, a), N, a)

# T5: invalid k never permutes
for N in range(3, 400, 2):
    for k in (3, 5, 7, 9, 11, 13, 15):
        if not valid(N, k):
            check("T5", not is_perm(dickson_map(N, k, 1)) and not is_perm(dickson_map(N, k, -1)), N, k)

from collections import Counter
print("failures by test:", dict(Counter(f[0] for f in fails)))
for tag in sorted(counts):
    print(f"{tag:22s} {counts[tag]:7d} cases")
print(f"failures: {len(fails)}   time {time.time() - t0:.1f}s")
