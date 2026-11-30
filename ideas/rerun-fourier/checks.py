"""Sanity checks for ideas/rerun-fourier.md (Fourier/spectral rerun).
Each check prints PASS/FAIL counts. Small ranges; runs in about a minute."""
import cmath, math
from math import gcd
from sympy import factorint, jacobi_symbol, mobius, primerange, isprime, divisors

def jac(a, n):
    return jacobi_symbol(a % n, n)

def odd_range(lo, hi):
    return [n for n in range(lo, hi) if n % 2 == 1]

# F1: sum_x (x(x+1)/N) = mu(N) for squarefree odd N; |A|>1 for non-squarefree
def F1(lim=3000):
    ok = bad = nsq_big = nsq = 0
    for N in odd_range(3, lim):
        A = sum(jac(x * (x + 1), N) for x in range(N))
        f = factorint(N)
        if all(e == 1 for e in f.values()):
            if A == mobius(N): ok += 1
            else: bad += 1
        else:
            nsq += 1
            if abs(A) > 1: nsq_big += 1
    print(f"F1 conic sum = mu(N), squarefree: PASS {ok} FAIL {bad}; non-squarefree with |A|>1: {nsq_big}/{nsq}")

# F1b: prod_p G(1,p) = G(N',N) and (N'/N) = (-1)^C(t,2)
def gsum(a, m):
    return sum(cmath.exp(2j * math.pi * a * x * x / m) for x in range(m))

def F1b(lim=1200):
    ok = bad = okb = badb = 0
    for N in odd_range(3, lim):
        f = factorint(N)
        if len(f) < 2 or any(e > 1 for e in f.values()): continue
        ps = list(f)
        Nd = sum(N // p for p in ps)
        lhs = 1
        for p in ps: lhs *= gsum(1, p)
        rhs = gsum(Nd, N)
        if abs(lhs - rhs) < 1e-6 * N: ok += 1
        else: bad += 1
        t = sum(1 for p in ps if p % 4 == 3)
        if jac(Nd, N) == (-1) ** (t * (t - 1) // 2): okb += 1
        else: badb += 1
    print(f"F1b prod G(1,p) = G(N',N): PASS {ok} FAIL {bad}; (N'/N) = (-1)^C(t,2): PASS {okb} FAIL {badb}")

# F2: DC-leak lemma, mass on pZ_N = |E f_p|^2 * ||f_q||^2 for f = Jacobi(x(x+1)) on N = pq
def F2():
    import numpy as np
    rows = []
    for p, q in [(11, 13), (17, 23), (31, 37), (41, 59)]:
        N = p * q
        f = np.array([float(jac(x * (x + 1), N)) for x in range(N)])
        F = np.fft.fft(f) / N
        mass = sum(abs(F[a]) ** 2 for a in range(0, N, p))
        fp = np.array([float(jac(x * (x + 1), p)) for x in range(p)])
        fq = np.array([float(jac(x * (x + 1), q)) for x in range(q)])
        pred = abs(fp.mean()) ** 2 * (fq ** 2).mean()
        rows.append((p, q, mass, pred))
    ok = all(abs(m - pr) < 1e-9 for _, _, m, pr in rows)
    print("F2 DC-leak lemma:", "PASS" if ok else "FAIL", [(p, q, round(m, 8), round(pr, 8)) for p, q, m, pr in rows])

# F6: |S(a,b;N)| = sqrt(N) |sum_{y^2=ab} e(2y/N)| for odd N, gcd(ab,N)=1
def salie(a, b, N):
    s = 0
    for x in range(1, N):
        if gcd(x, N) != 1: continue
        xi = pow(x, -1, N)
        s += int(jac(x, N)) * cmath.exp(2j * math.pi * (a * x + b * xi) / N)
    return s

def F6(lim=400):
    ok = bad = 0; badlist = []
    for N in odd_range(3, lim):
        for (a, b) in [(1, 1), (1, 4), (2, 3), (3, 5)]:
            if gcd(a * b, N) != 1: continue
            S = salie(a, b, N)
            R = sum(cmath.exp(2j * math.pi * 2 * y / N) for y in range(N) if (y * y - a * b) % N == 0)
            if abs(abs(S) - math.sqrt(N) * abs(R)) < 1e-6 * N: ok += 1
            else:
                bad += 1
                if len(badlist) < 6: badlist.append((N, a, b, dict(factorint(N))))
    print(f"F6 Salie |S| = sqrt(N)|sum over sqrt(ab)|: PASS {ok} FAIL {bad} examples-of-fail {badlist}")

# F6b: factoring from S(1,1;N) for N = pq
def F6b():
    hits = 0; tot = 0
    for p in primerange(11, 60):
        for q in primerange(p + 2, 80):
            N = p * q; tot += 1
            S = salie(1, 1, N)
            val = abs(S) / math.sqrt(N)
            u = next(x for x in range(2, N - 1) if x % p == 1 and x % q == q - 1)  # nontrivial sqrt of 1
            pred = abs(2 * math.cos(4 * math.pi / N) + 2 * math.cos(4 * math.pi * u / N))
            cands = [x for x in range(2, N - 1) if abs(abs(2 * math.cos(4 * math.pi / N) + 2 * math.cos(4 * math.pi * x / N)) - val) < 1e-7]
            if abs(pred - val) < 1e-7 and all(gcd(x - 1, N) in (p, q) or gcd(x + 1, N) in (p, q) for x in cands): hits += 1
    print(f"F6b |S(1,1;pq)|/sqrt(N) = |2cos(4pi/N)+2cos(4pi u/N)| and every matching x gives a factor via gcd(x+-1,N): {hits}/{tot}")

# F8: sum_{q<=M} c_q(N) = sum_{d|N, d<=M} d * Mertens(M/d); weighted version = #{d|N, d<=M}
def ramanujan(q, N):
    g = gcd(q, N)
    return int(sum(d * int(mobius(q // d)) for d in divisors(g)))

def mertens(x):
    return int(sum(int(mobius(k)) for k in range(1, int(x) + 1)))

def F8(lim=600):
    ok1 = bad1 = ok2 = bad2 = 0
    for N in range(2, lim, 7):
        for M in [3, 10, int(math.isqrt(N)) + 1, 25]:
            lhs = sum(ramanujan(q, N) for q in range(1, M + 1))
            rhs = sum(d * mertens(M // d) for d in divisors(N) if d <= M)
            ok1 += lhs == rhs; bad1 += lhs != rhs
            H = lambda k: sum(1.0 / j for j in range(1, k + 1))
            w = float(sum(ramanujan(q, N) * H(M // q) / q for q in range(1, M + 1)))
            cnt = sum(1 for d in divisors(N) if d <= M)
            ok2 += abs(w - cnt) < 1e-9; bad2 += abs(w - cnt) >= 1e-9
    print(f"F8 Farey sum = sum d*Mertens: PASS {ok1} FAIL {bad1}; weighted Farey = #small divisors: PASS {ok2} FAIL {bad2}")

# F9: cycles of T on P^1(Z/N): count = 2^omega, lengths = divisors (squarefree N)
def p1_points(N):
    pts = set()
    for x in range(N):
        for y in range(N):
            if gcd(gcd(x, y), N) != 1: continue
            # normalise by units: pick lexicographically smallest representative
            best = None
            for u in range(1, N):
                if gcd(u, N) != 1: continue
                r = ((u * x) % N, (u * y) % N)
                if best is None or r < best: best = r
            pts.add(best)
    return pts

def F9():
    out = []
    for N in [15, 21, 35, 105, 9, 45]:
        pts = p1_points(N)
        units = [u for u in range(1, N) if gcd(u, N) == 1]
        def norm(x, y):
            return min(((u * x) % N, (u * y) % N) for u in units)
        seen = set(); lens = []
        for P in pts:
            if P in seen: continue
            L = 0; cur = P
            while True:
                seen.add(cur); L += 1
                cur = norm((cur[0] + cur[1]) % N, cur[1])
                if cur == P: break
            lens.append(L)
        out.append((N, len(pts), len(lens), sorted(lens)))
    print("F9 T-cycles on P^1(Z/N) (N, |P1|, #cycles, lengths):", out)

# F10: semiprime Frobenius identity in Z_N[x]/(Phi_r): alpha^(N^f+1) = alpha^(p^f+q^f)
def polymulmod(a, b, mod_poly, N):
    r = len(mod_poly) - 1
    prod = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j, bj in enumerate(b):
            prod[i + j] = (prod[i + j] + ai * bj) % N
    # reduce by monic mod_poly
    for k in range(len(prod) - 1, r - 1, -1):
        c = prod[k]
        if c:
            for t in range(r + 1):
                prod[k - r + t] = (prod[k - r + t] - c * mod_poly[t]) % N
    return (prod[:r] + [0] * r)[:r]

def polypow(a, e, mod_poly, N):
    r = len(mod_poly) - 1
    res = [1] + [0] * (r - 1); base = a[:]
    while e:
        if e & 1: res = polymulmod(res, base, mod_poly, N)
        base = polymulmod(base, base, mod_poly, N); e >>= 1
    return res

def mult_order(a, r):
    k, x = 1, a % r
    while x != 1:
        x = (x * a) % r; k += 1
    return k

def F10():
    import random
    random.seed(1)
    ok = bad = 0
    phi = {5: [1, 1, 1, 1, 1], 7: [1, 1, 1, 1, 1, 1, 1], 9: [1, 0, 0, 1, 0, 0, 1]}  # Phi_r low->high, monic
    for (p, q) in [(11, 13), (17, 29), (23, 41), (101, 103)]:
        N = p * q
        for r, P in phi.items():
            if gcd(r, N) != 1: continue
            fp, fq = mult_order(p, r), mult_order(q, r)
            f = fp * fq // gcd(fp, fq)
            for _ in range(3):
                a = [random.randrange(N) for _ in range(len(P) - 1)]
                lhs = polypow(a, N ** f + 1, P, N)
                rhs = polypow(a, p ** f + q ** f, P, N)
                ok += lhs == rhs; bad += lhs != rhs
    print(f"F10 alpha^(N^f+1) = alpha^(p^f+q^f) in Z_N[x]/Phi_r: PASS {ok} FAIL {bad}")

# F4: Mordell ((p-1)/2)! = (-1)^((h+1)/2) mod p for p = 3 mod 4, p > 3; composite Gauss factorial
def h_minus(N):
    # class number h(-N) for N = 3 mod 4 squarefree, N > 3 (fundamental disc -N)
    s = sum(int(jac(x, N)) for x in range(1, (N + 1) // 2))
    return s // (2 - int(jac(2, N)))

def F4(lim=3000):
    ok = bad = 0
    for p in primerange(7, lim):
        if p % 4 != 3: continue
        h = h_minus(p)
        fac = 1
        for x in range(1, (p - 1) // 2 + 1): fac = fac * x % p
        want = (-1) ** ((h + 1) // 2) % p
        ok += fac == want; bad += fac != want
    # composite: Gauss factorial G = prod_{x<N/2, (x,N)=1} x mod N, check G^2 = +-1 and count nontrivial roots
    sq = nontriv = tot = 0
    for N in odd_range(15, 3000):
        f = factorint(N)
        if len(f) != 2 or any(e > 1 for e in f.values()): continue
        tot += 1
        G = 1
        for x in range(1, (N + 1) // 2):
            if gcd(x, N) == 1: G = G * x % N
        if (G * G) % N in (1, N - 1): sq += 1
        if G not in (1, N - 1) and (G * G) % N == 1: nontriv += 1
    print(f"F4 Mordell congruence: PASS {ok} FAIL {bad}; semiprime Gauss factorial squares to +-1: {sq}/{tot}, nontrivial sqrt of 1: {nontriv}/{tot}")

if __name__ == "__main__":
    import sys
    for name in sys.argv[1:]: globals()[name]()
