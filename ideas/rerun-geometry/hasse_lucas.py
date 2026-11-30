"""Check C4 for ideas/rerun-geometry.md: the Lucas factorization of the Hasse-type polynomial
H_n(l) = sum_k C((n-1)/2, k)^2 l^k (odd n). Claim: for a prime p | n with m = n/p,
H_n(l) = H_p(l) * H_m(l) (mod p) for every integer l. So for squarefree n = pq,
H_n(l) = H_p(l) H_q(l) (mod n): the cofactor enters as a truncation index, not an exponent."""
from math import comb
def H(n, l, mod):
    return sum(comb((n - 1) // 2, k) ** 2 * pow(l, k, mod) for k in range((n - 1) // 2 + 1)) % mod
def factor(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0: f.append(d); n //= d
        d += 1
    return f + ([n] if n > 1 else [])
ok = bad = 0
for n in range(9, 700, 2):
    fs = factor(n)
    if len(fs) < 2: continue
    for p in set(fs):
        m = n // p
        for l in range(-3, 6):
            if H(n, l, p) == (H(p, l, p) * H(m, l, p)) % p: ok += 1
            else: bad += 1; print("mismatch", n, p, l)
print(f"C4: {ok} (n, p, l) cases agree, {bad} disagree")
