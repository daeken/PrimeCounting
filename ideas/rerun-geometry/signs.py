"""Checks C1 and C2 for ideas/rerun-geometry.md (stdlib only, ~10 s).

C1  sgn(x -> x^N on Z/N) for odd squarefree N with gcd(N, p-1) = 1 for all p | N
    predicted: +1 if N = 1 mod 4, -mu(N) if N = 3 mod 4.
C2  'elliptic Zolotarev': for E/F_p with #E odd and gcd(m, #E) = 1,
    sgn([m] on E(F_p)) = (m / #E(F_p)) (Jacobi); and on E(Z/pq) = E(F_p) x E(F_q)
    the sign is the product (m/#E(F_p))(m/#E(F_q)) = (m/#E(Z/N)) when both orders are odd.
"""
import random

def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: t = -t
        a %= n
    return t if n == 1 else 0

def perm_sign(perm):
    n = len(perm); seen = bytearray(n); s = 1
    for i in range(n):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]:
                seen[j] = 1; j = perm[j]; L += 1
            if L % 2 == 0: s = -s
    return s

def C1(limit=6000):
    tested = bad = 0; by = {}
    for N in range(3, limit, 2):
        f = factor(N)
        if any(e > 1 for e in f.values()): continue
        if any((N % (p - 1)) == 0 or __import__('math').gcd(N, p - 1) != 1 for p in f): continue
        perm = [pow(x, N, N) for x in range(N)]
        if len(set(perm)) != N: bad += 1; continue
        s = perm_sign(perm)
        mu = (-1) ** len(f)
        pred = 1 if N % 4 == 1 else -mu
        tested += 1
        key = (len(f), N % 4, s)
        by[key] = by.get(key, 0) + 1
        if s != pred: bad += 1; print("C1 MISMATCH", N, f, s, pred)
    print(f"C1: {tested} valid N < {limit}, mismatches {bad}; (omega, N mod 4, sign) counts: {sorted(by.items())}")

def curve_points(p, a, b):
    pts = [None]
    sq = {}
    for y in range(p): sq.setdefault(y * y % p, []).append(y)
    for x in range(p):
        for y in sq.get((x * x * x + a * x + b) % p, []): pts.append((x, y))
    return pts

def add(P, Q, p, a):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q: l = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else: l = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (l * l - x1 - x2) % p
    return (x3, (l * (x1 - x3) - y1) % p)

def mul(m, P, p, a):
    R = None
    while m:
        if m & 1: R = add(R, P, p, a)
        P = add(P, P, p, a); m >>= 1
    return R

def C2(seed=1, trials=300):
    rng = random.Random(seed)
    primes = [p for p in range(11, 140) if all(p % d for d in range(2, int(p ** .5) + 1))]
    ok = bad = 0
    curves = []
    while len(curves) < 60:
        p = rng.choice(primes); a, b = rng.randrange(p), rng.randrange(p)
        if (4 * a ** 3 + 27 * b * b) % p == 0: continue
        pts = curve_points(p, a, b)
        if len(pts) % 2 == 1: curves.append((p, a, b, pts))
    for (p, a, b, pts) in curves:
        n = len(pts); idx = {P: i for i, P in enumerate(pts)}
        for m in range(2, 12):
            if __import__('math').gcd(m, n) != 1: continue
            s = perm_sign([idx[mul(m, P, p, a)] for P in pts])
            if s == jacobi(m, n): ok += 1
            else: bad += 1; print("C2 MISMATCH", p, a, b, n, m, s)
    print(f"C2 single prime: {ok} (curve, m) pairs agree with (m/#E), {bad} disagree")
    # composite: product permutation on E(F_p) x E(F_q), sign computed directly
    ok2 = bad2 = 0
    for _ in range(trials // 10):
        (p, a1, b1, P1), (q, a2, b2, P2) = rng.sample(curves, 2)
        if p == q: continue
        n1, n2 = len(P1), len(P2)
        i1 = {P: i for i, P in enumerate(P1)}; i2 = {P: i for i, P in enumerate(P2)}
        for m in (2, 3, 5, 7):
            if __import__('math').gcd(m, n1 * n2) != 1: continue
            f1 = [i1[mul(m, P, p, a1)] for P in P1]; f2 = [i2[mul(m, P, q, a2)] for P in P2]
            prod = [f1[i] * n2 + f2[j] for i in range(n1) for j in range(n2)]
            s = perm_sign(prod)
            if s == jacobi(m, n1 * n2): ok2 += 1
            else: bad2 += 1; print("C2 product MISMATCH", p, q, n1, n2, m, s)
    print(f"C2 CRT products: {ok2} agree with (m/#E(Z/N)), {bad2} disagree")

if __name__ == "__main__":
    C1(); C2()
