"""Cheap numerical checks for ideas/semiprime-round.md (S1, S3). Pure Python, no deps."""
import cmath, math, random, sys
from math import gcd

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def mu(n):
    f = factor(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)

# S1 parity identity: sum_{x mod N} ((x^2+c)/N) = mu(N) for odd squarefree N, gcd(c,N)=1
def parity_check(limit=1500):
    bad = 0; tested = 0; nonsq = []
    for N in range(3, limit, 2):
        for c in (1, 2, 3, 5, 7):
            if gcd(c, N) != 1: continue
            s = sum(jacobi(x * x + c, N) for x in range(N))
            if mu(N) != 0:
                tested += 1
                if s != mu(N): bad += 1
            elif len(nonsq) < 6 and c == 1:
                nonsq.append((N, factor(N), s))
    print(f"[S1 parity] squarefree cases tested={tested} mismatches={bad}")
    print(f"[S1 parity] non-squarefree examples (N, factors, sum):", nonsq)

# S1 Kloosterman 4th moment: mean_a |K(a,1;N)|^4 / N^2 ~ 2^omega
def kloost(a, b, N):
    s = 0.0
    for x in range(1, N):
        if gcd(x, N) == 1:
            s += math.cos(2 * math.pi * ((a * x + b * pow(x, -1, N)) % N) / N)
    return s

def kloost_check():
    cases = [(11 * 13, "pq"), (17 * 19, "pq"), (23 * 29, "pq"), (5 * 7 * 11, "pqr"), (7 * 11 * 13, "pqr"),
             (5 * 5 * 13, "p^2q"), (7 * 7 * 11, "p^2q")]
    for N, kind in cases:
        units = [a for a in range(1, N) if gcd(a, N) == 1]
        m4 = [kloost(a, 1, N) ** 4 / N ** 2 for a in units]
        mean = sum(m4) / len(m4)
        var = sum((v - mean) ** 2 for v in m4) / len(m4)
        print(f"[S1 Kloosterman] N={N:5d} {kind:5s} mean|K|^4/N^2={mean:6.3f} rel.var={var / mean ** 2:6.2f}")

# S3 genus criterion: h(D) by counting reduced primitive forms
def classno(D):
    assert D < 0 and D % 4 in (0, 1)
    h, a = 0, 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a): continue
            c = (b * b - D) // (4 * a)
            if c < a: continue
            if c == a and b < 0: continue
            if gcd(gcd(a, abs(b)), c) != 1: continue
            h += 1
        a += 1
    return h

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def genus_check(limit=1200, ells=(1, 3, 7, 11, 19, 23, 31, 43, 47, 59)):
    stats = {}
    for N in range(15, limit, 2):
        f = factor(N)
        if any(e > 1 for e in f.values()) or len(f) not in (2, 3): continue
        w = len(f)
        best, used = None, 0
        for l in ells:
            if N % l == 0 or l in f: continue
            m = l * N
            if m % 4 != 3: continue
            used += 1
            # fundamental D=-m, 2-rank = omega(m)-1 = omega(N) (if l>1) or omega(N)-1 (l=1)
            r2 = w if l > 1 else w - 1
            ex = v2(classno(-m)) - r2  # excess = 0 iff 4-rank 0
            best = ex if best is None else min(best, ex)
            if best == 0: break
        stats.setdefault(w, []).append(best)
    for w, L in sorted(stats.items()):
        ok = sum(1 for b in L if b == 0)
        print(f"[S3 genus] omega={w}: N tested={len(L)}, some l gave 4-rank 0 (v2 = 2-rank exactly): {ok} ({100 * ok / len(L):.1f}%)")

if __name__ == "__main__":
    random.seed(1)
    parity_check()
    kloost_check()
    genus_check()
