"""Arithmetic in R = (Z/N)[X]/(X^r - 1) and exact local formulas."""
from math import gcd
from itertools import product
from sympy import factorint, divisors, totient, n_order

def pmul(f, g, N, r):
    h = [0] * r
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                if b:
                    k = i + j
                    if k >= r: k -= r
                    h[k] += a * b
    return [x % N for x in h]

def ppow(f, e, N, r):
    res = [1 % N] + [0] * (r - 1)
    base = list(f)
    while e:
        if e & 1: res = pmul(res, base, N, r)
        e >>= 1
        if e: base = pmul(base, base, N, r)
    return res

def subst(f, e, N, r):
    """f(X^e) in R."""
    h = [0] * r
    for i, a in enumerate(f):
        h[(i * e) % r] = (h[(i * e) % r] + a) % N
    return h

def aks_defect(f, N, r):
    """f(X)^N - f(X^N) in R."""
    a = ppow(f, N, N, r); b = subst(f, N, N, r)
    return [(x - y) % N for x, y in zip(a, b)]

# ---------- exact formulas (need the factorisation; used only to explain data) ----------
def orbits_count(N, r):
    """# orbits of i -> N*i on Z/r (gcd(N,r)=1) = rank of Fix(X -> X^N)."""
    return sum(totient(d) // (n_order(N, d) if d > 1 else 1) for d in divisors(r))

def fix_power_count(N, r):
    """#{f in R : f^N = f}, gcd(N,r)=1.  Theorem 2."""
    tot = 1
    for p in factorint(N):
        for d in divisors(r):
            o = n_order(p, d) if d > 1 else 1
            tot *= (1 + gcd(N - 1, p**o - 1)) ** (totient(d) // o)
    return tot

def idempotent_count(N, r):
    tot = 1
    for p in factorint(N):
        for d in divisors(r):
            o = n_order(p, d) if d > 1 else 1
            tot *= 2 ** (totient(d) // o)
    return tot

def introspective_count_modp(p, m, r):
    """#{f in F_p[X]/(X^r-1) : f(X)^m = f(X^m)}, gcd(pm, r)=1.  Theorem 3."""
    tot = 1
    for d in divisors(r):
        if d == 1:
            od_p = od_m = 1
        else:
            od_p, od_m = n_order(p, d), n_order(m % d, d) if m % d != 1 else 1
        # subgroup H_d = <p, m> in (Z/d)^*
        H = set()
        g = 0
        for i in range(0, 2 * od_p + 1):
            for j in range(0, 2 * od_m + 1):
                e = pow(p, i) * pow(m, j)
                H.add(e % d if d > 1 else 0)
                if (e - 1) % d == 0 and (i, j) != (0, 0):
                    g = gcd(g, e - 1)
        tot *= (1 + g) ** (totient(d) // len(H))
    return tot
