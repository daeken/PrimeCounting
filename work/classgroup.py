"""
classgroup.py  --  Genus theory / class-group 2-rank as a route to omega(N).

Reproduces every numerical claim in work/classgroup.md.

Separation of concerns (the project's house rule):
  * factor()/omega() are GROUND TRUTH, used only to LABEL data and to build the
    'hidden' Redei matrix.  They never appear inside a class-group OBSERVABLE.
  * The class-group observables -- reduced-form enumeration, ambiguous forms,
    the form class number h(-4N), v_2(h) -- are computed with NO factoring of N.
    (They are merely EXPONENTIALLY expensive; that is the whole point.)

Run:  python3 work/classgroup.py
"""
import math
from math import isqrt, gcd

# ----------------------------------------------------------------------------
# Ground truth (labels only)
# ----------------------------------------------------------------------------
def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def omega(n):
    return len(factor(n))

# ----------------------------------------------------------------------------
# Class-group side (no factoring of N)
# ----------------------------------------------------------------------------
def reduced_forms(D):
    """All reduced PRIMITIVE pos-def forms (a,b,c), disc b^2-4ac = D < 0.
       |b| <= a <= c, with b >= 0 when |b|=a or a=c.  Count = form class number."""
    assert D < 0 and D % 4 in (0, 1)
    out = []
    amax = isqrt(-D // 3)
    for a in range(1, amax + 1):
        b = -a + ((a + D) % 2)          # least b >= -a with b = D (mod 2)
        while b <= a:
            num = b * b - D
            if num % (4 * a) == 0:
                c = num // (4 * a)
                if c >= a and gcd(gcd(abs(a), abs(b)), abs(c)) == 1:
                    if abs(b) == a or a == c:
                        if b >= 0:
                            out.append((a, b, c))
                    else:
                        out.append((a, b, c))
            b += 2
    return out

def class_number_forms(D):
    return len(reduced_forms(D))

def ambiguous_forms(D):
    """2-torsion of the form class group: reduced forms with b=0, a=b, or a=c."""
    return [(a, b, c) for (a, b, c) in reduced_forms(D)
            if b == 0 or a == b or a == c]

def two_rank(N):
    na = len(ambiguous_forms(-4 * N))
    return round(math.log2(na))

# ----------------------------------------------------------------------------
# Analytic class number via the finite Dirichlet sum (O(|D|) terms)
# ----------------------------------------------------------------------------
def kronecker(a, n):
    """Kronecker symbol (a|n) by reciprocity recursion -- no factoring."""
    if n == 0:
        return 1 if a in (1, -1) else 0
    if n < 0:
        n = -n
    res = 1
    if n % 2 == 0:
        if a % 2 == 0:
            return 0
        v = 0
        while n % 2 == 0:
            n //= 2; v += 1
        if v % 2 == 1 and a % 8 in (3, 5):
            res = -res
    a %= n
    t = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return res * t if n == 1 else 0

def class_number_analytic(D):
    """h(D) = w/(2|D|) * |sum_{a=1}^{|D|-1} (D|a) a|, w=2 for D < -4.  O(|D|) cost."""
    Dabs = -D
    S = sum(kronecker(D, a) * a for a in range(1, Dabs))
    return abs(S) // Dabs

def v2(n):
    v = 0
    while n and n % 2 == 0:
        n //= 2; v += 1
    return v

# ----------------------------------------------------------------------------
# Redei matrix -> 4-rank (indexed by the prime divisors -- needs factoring)
# ----------------------------------------------------------------------------
def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return -1 if r == p - 1 else r

def redei_4rank(N):
    """Odd squarefree model: 4-rank = (t-1) - rank_F2(Redei matrix of (p_i|p_j)).
       (Omits the 2-adic row proper to D=-4N, so it can undercount by the 8/2-part.)"""
    ps = sorted(factor(N).keys()); t = len(ps)
    M = [[0] * t for _ in range(t)]
    for i in range(t):
        for j in range(t):
            if i != j:
                M[i][j] = 0 if legendre(ps[j], ps[i]) == 1 else 1
    for i in range(t):
        M[i][i] = sum(M[i][j] for j in range(t) if j != i) % 2
    # F2 rank
    r = 0
    for c in range(t):
        piv = next((i for i in range(r, t) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(t):
            if i != r and M[i][c]:
                M[i] = [(x + y) % 2 for x, y in zip(M[i], M[r])]
        r += 1
    return (t - 1) - r


if __name__ == "__main__":
    print("=== (A) exact 2-rank rule, checked with ZERO mismatches on [2, 8000) ===")
    print("    r2(N) := 2-rank of Cl(-4N) = omega(N) - 1 + [N mod 8 in {0,1,5}]")
    bad = 0
    for N in range(2, 8000):
        pred = omega(N) - 1 + (1 if N % 8 in (0, 1, 5) else 0)
        if two_rank(N) != pred:
            bad += 1
    print(f"    mismatches on [2,8000): {bad}")
    print("    => r2 and omega are poly-time inter-reducible (N mod 8 is free).\n")

    print("=== (B) ambiguous forms ARE factorizations of N ===")
    for N in [15, 105, 1155, 2310]:
        amb = ambiguous_forms(-4 * N)
        div = set()
        for (a, b, c) in amb:
            for seed in (a, c, a + c, abs(b)):
                g = gcd(seed, N)
                if 1 < g < N:
                    div.add(min(g, N // g))
        print(f"    N={N:5d}: {len(amb):2d} ambiguous forms -> divisors {sorted(div)}  (true {sorted(factor(N))})")

    print("\n=== (C) v2(h) overcounts the 2-rank when a 4-rank is present ===")
    print(f"    {'N':>6} {'omega':>5} {'h':>5} {'v2(h)':>5} {'2-rank':>6} {'4-rank(Redei)':>13}")
    for N in [21, 105, 1155, 2310, 15015, 5460, 7735]:
        h = class_number_forms(-4 * N)
        print(f"    {N:>6} {omega(N):>5} {h:>5} {v2(h):>5} {two_rank(N):>6} {redei_4rank(N):>13}")
    print("    => you cannot read omega from v2(h): the 2-RANK is needed, not the valuation.")

    print("\n=== (D) analytic class-number sum costs O(|D|) = O(N) terms (exp in log N) ===")
    print("    (finite Dirichlet sum shown for fundamental -4N, i.e. N = 1,2 mod 4 squarefree)")
    for N in [101, 1009, 10009]:
        h1, h2 = class_number_analytic(-4 * N), class_number_forms(-4 * N)
        print(f"    N={N:>6}: finite sum has {4*N-1:>6} terms; analytic h={h1}, form-count h={h2}, "
              f"agree={h1==h2}")
