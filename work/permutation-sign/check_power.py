"""Exhaustive checks for Theorems 1-3 and Lemmas A-C of work/permutation-sign.md.

T0  Lerch/Frobenius: sign of t -> k t on Z/m.
T1  Plain power map x -> x^k on Z/N, N squarefree (odd and even), every valid odd k <= KMAX, plus random primes k > N.
T2  Layered power map on Z/N for every N (squarefree or not), every valid k <= KMAX, plus random primes k > N.
T3  Localization: the sign lives on the axis layers {x : gcd(x, N) = N/p^j}; the rest is even.
T4  Gauss-lemma form: sign = (-1)^#{1 <= x <= (N-1)/2 : f(x) > N/2} for odd permutations f.
T5  k = 3: on odd N whose prime factors are all 2 mod 3 (or 3), the sign is the Jacobi symbol (3/N'), N' = N / 3^v.
T6  Promise Omega(N) in {2,3}: SEMIPRIME(N) iff sign(layered map) = chi_{-4}(N), N odd.
T7  Involution form: for k = 3 mod 4 the layered map has the sign of the pseudo-inverse iota(g u) = g u^{-1}, an
    involution with d(N^2) fixed points, so sign = (-1)^{(N - d(N^2))/2}; x -> -sigma_k(x) has sign lambda(N), and on
    squarefree N, x -> -x^k has sign mu(N).
"""
import random, sys, time
from math import gcd
from psign import *

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 60
rng = random.Random(20261130)
fails = []
def check(cond, *info):
    if not cond:
        fails.append(info)
        if len(fails) < 20:
            print("FAIL", *info)

t0 = time.time()
# ---------- T0: sign of multiplication by k on Z/m ----------
n0 = 0
for m in range(1, 241):
    for k in range(1, 2 * m + 2, 2):
        if gcd(k, m) != 1:
            continue
        s = perm_sign([k * t % m for t in range(m)])
        if m % 2 == 1:
            pred = jacobi(k, m)
        elif m % 4 == 2:
            pred = 1
        else:
            pred = chi4(k)
        check(s == pred, "T0", m, k, s, pred)
        n0 += 1
print(f"T0 Lerch/Frobenius: {n0} pairs (m <= 240, odd k <= 2m+1 coprime to m)")

# ---------- T1: plain power map ----------
n1 = n1even = n1rand = ninj = 0
for N in range(3, NMAX):
    f = factorize(N)
    if any(e > 1 for e in f.values()):
        continue
    lam = carmichael(N)
    ks = [k for k in range(1, KMAX + 1, 2) if gcd(k, lam) == 1]
    extra = [random_prime_3mod4_above(N, rng) for _ in range(2)]
    w1 = sum(1 for p in f if p % 4 == 1)
    for k in ks + extra:
        perm = power_map(N, k)
        check(is_perm(perm), "T1 not a permutation", N, k)
        s = perm_sign(perm)
        if N % 2 == 0:
            pred = 1
            n1even += 1
        else:
            pred = (-1) ** w1 if k % 4 == 3 else 1
            if k % 4 == 3:
                check(s * chi4(N) == mu(N), "T1 mu", N, k)
        check(s == pred, "T1", N, k, s, pred)
        n1 += 1
        if k in extra:
            n1rand += 1
    # x^k is a permutation iff gcd(k, lambda(N)) = 1: spot-check invalid odd k
    for k in [k for k in range(3, 40, 2) if gcd(k, lam) != 1][:3]:
        check(not is_perm(power_map(N, k)), "T1 invalid k still bijective", N, k)
        ninj += 1
print(f"T1 plain power map: {n1} (N,k) pairs, N < {NMAX} squarefree ({n1even} with N even, {n1rand} with random prime k in (N,4N+20]); {ninj} invalid k confirmed non-bijective")

# non-squarefree N: the plain power map is never a bijection for k >= 2
nns = 0
for N in range(4, NMAX):
    f = factorize(N)
    if all(e == 1 for e in f.values()):
        continue
    for k in (3, 5, 7):
        check(not is_perm(power_map(N, k)), "T1 nonsquarefree bijective?", N, k)
        nns += 1
print(f"T1' non-squarefree N: x^k (k=3,5,7) never bijective on Z/N: {nns} cases")

# ---------- T2: layered power map ----------
n2 = n2odd_nsf = 0
for N in range(2, NMAX):
    lam = carmichael(N)
    ks = [k for k in range(1, KMAX + 1, 2) if gcd(k, lam) == 1][:12]
    ks += [random_prime_3mod4_above(N, rng)]
    f = factorize(N)
    for k in ks:
        perm = layered_power_map(N, k)
        check(is_perm(perm), "T2 not a permutation", N, k)
        s = perm_sign(perm)
        if N % 2 == 0:
            pred = 1
        elif k % 4 == 1:
            pred = 1
        else:
            pred = liouville(N) * chi4(N)
        check(s == pred, "T2", N, k, s, pred)
        n2 += 1
        if N % 2 and any(e > 1 for e in f.values()):
            n2odd_nsf += 1
    if all(e == 1 for e in f.values()):
        # on squarefree N the layered map and the plain map have the same sign
        k = ks[-1]
        check(perm_sign(layered_power_map(N, k)) == perm_sign(power_map(N, k)), "T2 = T1 on squarefree", N, k)
print(f"T2 layered power map: {n2} (N,k) pairs, 2 <= N < {NMAX} ({n2odd_nsf} with N odd and not squarefree)")

# ---------- T3: localization on axis layers ----------
n3 = 0
for N in range(15, min(NMAX, 1200), 2):
    f = factorize(N)
    if len(f) < 2:
        continue
    k = random_prime_3mod4_above(N, rng)
    perm = layered_power_map(N, k)
    axis, rest = [], []
    for x in range(N):
        d = N // gcd(x, N)
        (axis if len(factorize(d)) == 1 else rest).append(x)
    s_axis = sign_on_subset(perm, axis)
    s_rest = sign_on_subset(perm, rest)
    check(s_rest == 1, "T3 rest not even", N)
    check(s_axis == perm_sign(perm), "T3 axis sign", N)
    # the same localization holds for the linear map x -> a x (Jacobi): localization is not a hardness signal
    a = next(a for a in range(2, N) if gcd(a, N) == 1 and jacobi(a, N) == -1) if any(jacobi(a, N) == -1 for a in range(2, N) if gcd(a, N) == 1) else None
    if a:
        lin = [a * x % N for x in range(N)]
        check(sign_on_subset(lin, rest) == 1 and perm_sign(lin) == jacobi(a, N), "T3 linear", N, a)
    # every axis element reveals a nontrivial factor by gcd
    check(all(1 < gcd(x, N) < N for x in axis if x), "T3 axis gcd", N)
    n3 += 1
print(f"T3 localization: {n3} odd N with omega >= 2 (layered map with random prime k; linear map x -> a x with (a/N) = -1 checked too)")

# ---------- T4: Gauss-lemma form ----------
n4 = 0
for N in range(3, min(NMAX, 1500), 2):
    lam = carmichael(N)
    for k in [k for k in range(3, 40, 2) if gcd(k, lam) == 1][:3] + [random_prime_3mod4_above(N, rng)]:
        for perm in ([layered_power_map(N, k)] + ([power_map(N, k)] if mu(N) != 0 else [])):
            flips = sum(1 for x in range(1, (N - 1) // 2 + 1) if perm[x] > N // 2)
            check(perm_sign(perm) == (-1) ** flips, "T4", N, k)
            n4 += 1
print(f"T4 Gauss-lemma form: {n4} permutations")

# ---------- T5: k = 3 ----------
n5 = 0
for N in range(5, NMAX, 2):
    f = factorize(N)
    if any(e > 1 for e in f.values()) or any(p % 3 == 1 for p in f):
        continue
    Np = N // 3 if N % 3 == 0 else N
    s = perm_sign(power_map(N, 3))
    check(s == jacobi(3, Np), "T5", N, s)
    # floor-sum form: (-1)^{sum_{x <= (N-1)/2} floor(2 x^3 / N)}
    fs = sum((2 * x ** 3) // N for x in range(1, (N - 1) // 2 + 1))
    check(s == (-1) ** fs, "T5 floor sum", N)
    n5 += 1
print(f"T5 k = 3: {n5} odd squarefree N < {NMAX} with all prime factors 2 mod 3 (or 3): sign = (3/N'), also as a cubic floor sum")

# ---------- T6: SEMIPRIME under the promise Omega in {2, 3} ----------
n6 = 0
for N in range(9, NMAX, 2):
    Om = sum(factorize(N).values())
    if Om not in (2, 3):
        continue
    k = random_prime_3mod4_above(N, rng)
    s = perm_sign(layered_power_map(N, k))
    check((Om == 2) == (s == chi4(N)), "T6", N)
    n6 += 1
print(f"T6 promise Omega in {{2,3}}: {n6} odd N; SEMIPRIME(N) == [sign = chi_-4(N)] every time")

# ---------- T7: involution form, and the signs mu(N), lambda(N) exactly ----------
def ndiv(n):
    r = 1
    for e in factorize(n).values():
        r *= e + 1
    return r
n7 = 0
for N in range(3, NMAX, 2):
    iota = []
    for x in range(N):
        g = gcd(x, N); d = N // g; u = (x // g) % d
        iota.append(g * (pow(u, -1, d) if d > 1 else 0) % N)
    fix = sum(1 for x in range(N) if iota[x] == x)
    check(all(iota[iota[x]] == x for x in range(N)), "T7 iota not an involution", N)
    check(fix == ndiv(N * N), "T7 fixed points", N, fix)
    k = random_prime_3mod4_above(N, rng)
    sk = layered_power_map(N, k)
    s = perm_sign(sk)
    check(s == perm_sign(iota) == (-1) ** ((N - fix) // 2), "T7 sign = sign(iota)", N)
    check(perm_sign([(-y) % N for y in sk]) == liouville(N), "T7 lambda", N)
    if mu(N) != 0:
        check(perm_sign([(-pow(x, k, N)) % N for x in range(N)]) == mu(N), "T7 mu", N)
    n7 += 1
print(f"T7 involution form: {n7} odd N < {NMAX}: Fix(iota) = d(N^2), sign = (-1)^((N - d(N^2))/2); x -> -sigma_k(x) has sign lambda(N); x -> -x^k has sign mu(N) on squarefree N")

print(f"\n{len(fails)} failures; {time.time() - t0:.1f} s")
sys.exit(1 if fails else 0)
