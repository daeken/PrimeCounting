"""A scoped null: do simple computable streams predict the one-parameter Dickson signs? (dickson-signs.md, section 5)

For balanced 64-bit semiprimes N = pq and random primes k in (N, 2N], compare the oracle answers
  O_phi(k) = sgn(D_k(., -1) on Z/N) * ((-1/N)/k) = (phi(N)/k)     and     O_1(k) = sgn(D_k(., 1)) = (|C(Z/N)|/k)
with Jacobi symbols of integers computable from N: N + 1, N - 1, N, N + 1 - 2 ceil(sqrt N) (phi at p = q),
N + 1 + 2 ceil(sqrt N) (sigma at p = q). Agreement 1/2 means no correlation. This tests these predictors only.
Usage: python3 predictors.py
"""
import random
from math import isqrt
from dsign import *

rng = random.Random(77)
def rand_prime(bits):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(p):
            return p

names = ["N+1", "N-1", "N", "N+1-2r", "N+1+2r"]
agree = {(o, c): 0 for o in ("phi", "C") for c in names}
total = 0
for _ in range(200):
    while True:
        p, q = rand_prime(32), rand_prime(32)
        if p < q < 2 * p:
            break
    N = p * q
    r = isqrt(N) + 1
    phi = (p - 1) * (q - 1)
    C = (p - jacobi(-1, p)) * (q - jacobi(-1, q))
    preds = dict(zip(names, (N + 1, N - 1, N, N + 1 - 2 * r, N + 1 + 2 * r)))
    for _ in range(200):
        k = random_prime_between(N + 2, 2 * N, rng)
        o = {"phi": jacobi(phi, k), "C": jacobi(C, k)}
        for c, v in preds.items():
            s = jacobi(v, k)
            for key in o:
                agree[(key, c)] += o[key] == s
        total += 1
print(f"{total} (N, k) pairs, 200 balanced 64-bit semiprimes, 200 primes k in (N, 2N] each")
for key in ("phi", "C"):
    print(f"  oracle (" + ("phi(N)" if key == "phi" else "|C(Z/N)|") + "/k): agreement with " +
          ", ".join(f"({c}/k) {agree[(key, c)] / total:.4f}" for c in names))
print(f"  (one standard deviation at 1/2: {0.5 / total ** 0.5:.4f})")
