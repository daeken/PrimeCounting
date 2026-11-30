"""Congruence criterion (Theorem 4 of work/permutation-sign.md).

For a permutation family whose local sign s(p) on its domain of primes is periodic mod M, let C be the set of
domain classes mod M and H = <C> the subgroup of (Z/M)^* they generate. The global sign prod_{p | N} s(p) on
squarefree N supported on domain primes is a function of N mod M' for some M' iff s extends to a homomorphism
H -> {+-1}. This script computes every local sign directly from the permutation of F_p, finds the least period M,
runs the extension test, and then either
  * verifies global sign = psi(N mod M) on composite N (each sign computed directly on Z/N), or
  * prints witness pairs N1 = N2 with opposite global signs, modulo M and modulo M' = lcm(M, 840).
    Signs of witnesses below 300000 are computed directly on Z/N; larger ones use the CRT product of the directly
    computed local signs (sign of a product of permutations of odd-size sets = product of signs).
"""
import sys
from math import gcd
from itertools import combinations
from psign import *

PMAX = 3000
PR = [p for p in primes_upto(PMAX) if p > 2]

def dickson_vals(M, k, a=1):
    out = []
    for x in range(M):
        d0, d1 = 2 % M, x % M
        for _ in range(k - 1):
            d0, d1 = d1, (x * d1 - a * d0) % M
        out.append(d1)
    return out

def redei_vals(M, k, a):
    out = []
    for x in range(M):
        A, B, rA, rB, e = x % M, 1, 1, 0, k    # (x + t)^k in (Z/M)[t]/(t^2 - a)
        while e:
            if e & 1:
                rA, rB = (rA * A + a * rB * B) % M, (rA * B + rB * A) % M
            A, B = (A * A + a * B * B) % M, (2 * A * B) % M
            e >>= 1
        if gcd(rB, M) != 1:
            return None
        out.append(rA * pow(rB, -1, M) % M)
    return out

BIGK = 6007   # a prime = 3 mod 4 above every N and p used here: "k > N"
FAMILIES = []
for k in (3, 7, 11, 19, 15, 27, 35):
    FAMILIES.append((f"power map x^{k}", (lambda k: lambda p: gcd(k, p - 1) == 1)(k),
                     (lambda k: lambda M: [pow(x, k, M) for x in range(M)])(k)))
FAMILIES.append((f"power map x^k, prime k > N (k = {BIGK})", lambda p: True,
                 lambda M: [pow(x, BIGK, M) for x in range(M)]))
FAMILIES.append((f"x -> -x^k, prime k > N (k = {BIGK})", lambda p: True,
                 lambda M: [(-pow(x, BIGK, M)) % M for x in range(M)]))
for k in (5, 7, 11, 13, 9):
    FAMILIES.append((f"Dickson D_{k}(x,1)", (lambda k: lambda p: gcd(k, p * p - 1) == 1)(k),
                     (lambda k: lambda M: dickson_vals(M, k))(k)))
for k in (7, 11):
    FAMILIES.append((f"Redei R_{k}(x,-1)", (lambda k: lambda p: gcd(k, p - chi4(p)) == 1)(k),
                     (lambda k: lambda M: redei_vals(M, k, -1))(k)))
for a in (2, 3, 5, 6):
    FAMILIES.append((f"affine x -> {a}x", (lambda a: lambda p: a % p != 0)(a),
                     (lambda a: lambda M: [a * x % M for x in range(M)])(a)))

def kron(d, n):
    """Kronecker symbol (d/n) for odd prime n."""
    return jacobi(d, n)

def name_character(psi, M):
    """Find d with psi(h) = (d/p) for every h in H and every prime p = h (mod M) below PMAX."""
    for d in [1] + [s * m for m in range(1, 60) for s in (1, -1) if m > 1 or s == -1]:
        ok = True
        for h, v in psi.items():
            ps = [p for p in PR if p % M == h % M and (2 * d) % p][:6]
            if not ps or any(kron(d, p) != v for p in ps):
                ok = False
                break
        if ok:
            return d
    return None

def local_signs(dom, perm_of):
    return {p: perm_sign(perm_of(p)) for p in PR if dom(p)}

def global_sign(combo, s):
    g = 1
    for p in combo:
        g *= s[p]
    return g

def direct_sign(N, perm_of):
    perm = perm_of(N)
    assert perm is not None and is_perm(perm)
    return perm_sign(perm)

def find_witness(M, dps, s, perm_of, maxN, direct_below=300000):
    seen = {}
    for r in (1, 2, 3):
        for combo in combinations(dps, r):
            N = 1
            for p in combo:
                N *= p
            if N > maxN:
                continue
            g = global_sign(combo, s)
            key = N % M
            if key in seen and seen[key][1] != g:
                N1, g1 = seen[key]
                how = "CRT product of direct local signs"
                if max(N1, N) < direct_below:
                    assert direct_sign(N1, perm_of) == g1 and direct_sign(N, perm_of) == g
                    how = "direct"
                return f"N1 = {N1} {dict(factorize(N1))} sign {g1:+d}, N2 = {N} {dict(factorize(N))} sign {g:+d} ({how})"
            seen.setdefault(key, (N, g))
    return "none found"

def classify(name, dom, perm_of):
    s = local_signs(dom, perm_of)
    if not s:
        return f"{name}: EMPTY domain (no odd prime p < {PMAX} on which it permutes F_p)"
    for M in range(1, 241):
        cls, mem, ok = {}, {}, True
        for p in PR:
            if M % p == 0 or p < 7:
                continue
            r = p % M
            if mem.setdefault(r, dom(p)) != dom(p) or (dom(p) and cls.setdefault(r, s[p]) != s[p]):
                ok = False
                break
        if ok:
            break
    else:
        return f"{name}: no period <= 240"
    C = sorted(cls)
    if not C:
        return f"{name}: domain has no prime >= 7 below {PMAX} (empty family; for Dickson, 3 | k forces 3 | p^2 - 1)"
    psi, queue, conflict = {1 % M: 1}, [1 % M], None
    while queue and conflict is None:
        h = queue.pop()
        for c in C:
            v, hc = psi[h] * cls[c], h * c % M
            if hc not in psi:
                psi[hc] = v
                queue.append(hc)
            elif psi[hc] != v:
                conflict = (h, c)
                break
    head = f"{name}: period M = {M}, domain classes |C| = {len(C)}"
    if conflict is None:
        d = name_character(psi, M)
        dps = [p for p in PR if dom(p) and M % p and p < 120]
        nver = 0
        for r in (2, 3):
            for combo in combinations(dps, r):
                N = 1
                for p in combo:
                    N *= p
                if N <= 6000:
                    assert direct_sign(N, perm_of) == psi[N % M], (name, N)
                    nver += 1
        nm = f"psi = ({d}/.)" if d is not None else "psi (unnamed)"
        return f"{head}, |H| = {len(psi)}: EXTENDS; {nm}; global sign = psi(N) checked directly on {nver} composite N <= 6000"
    dps = [p for p in PR if dom(p) and M % p]
    w1 = find_witness(M, [p for p in dps if p < 300], s, perm_of, 40000)
    M2 = M * 840 // gcd(M, 840)
    w2 = find_witness(M2, [p for p in dps if M2 % p and p < 2500], s, perm_of, 10 ** 8)
    return f"{head}: does NOT extend (relation through h = {conflict[0]}, c = {conflict[1]})\n    mod {M}: {w1}\n    mod {M2}: {w2}"

if __name__ == "__main__":
    for fam in FAMILIES:
        print(classify(*fam), flush=True)
