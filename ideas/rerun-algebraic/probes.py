"""Sanity probes for ideas/rerun-algebraic.md (pure Python, no deps).

P1  (X+a)^N == sigma_p((X+a)^(N/p))  in F_p[X]/(X^r-1)                 [F2]
P3  |Aut_{Z/N}(Z/N[Y]/(Y^2-1))| == 2^omega (brute force)                 [C6]
P4  Fermat liars of N=pq == g^2 and fixed points of x->x^N == (1+g)^2    [C12]
P5  BLS: p,q == 1 mod F, F > N^(1/3)  =>  N's base-F digits factor N     [C10]
P6  #orbits of SL_2(Z/N) on (Z/N)^2 == tau(N)                            [C15]
P7  sign(x->bx on Z/N) == Jacobi(b/N); total non-residue => (-1)^omega   [C4]
P8  sign of x->x^k on F_p depends only on p mod 4k?  (k = 3,5,7)          [C4 lemma]
P9  mixed-character torus Korselt test accepts twin-prime semiprimes      [C16]
"""
import math, random, itertools
random.seed(1)

def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def factor(n):
    f, d = [], 2
    while d*d <= n:
        while n % d == 0: f.append(d); n//=d
        d += 1
    if n > 1: f.append(n)
    return f

def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a//=2
            if n % 8 in (3,5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def perm_sign(perm):
    seen = [False]*len(perm); s = 1
    for i in range(len(perm)):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]: seen[j] = True; j = perm[j]; L += 1
            if L % 2 == 0: s = -s
    return s

# ---------- P1 ----------
def polmul(a, b, r, m):
    c = [0]*r
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: c[(i+j) % r] = (c[(i+j) % r] + x*y) % m
    return c

def polpow(a, e, r, m):
    res = [1] + [0]*(r-1); base = a[:]
    while e:
        if e & 1: res = polmul(res, base, r, m)
        base = polmul(base, base, r, m); e >>= 1
    return res

def sigma(a, k, r, m):
    c = [0]*r
    for i, x in enumerate(a): c[(i*k) % r] = (c[(i*k) % r] + x) % m
    return c

def P1():
    ok = 0; tot = 0
    for (p, q) in [(101, 103), (211, 197), (307, 401), (499, 113)]:
        N = p*q
        for r in (7, 11, 13):
            for a in (1, 2, 5):
                f = [a % N, 1] + [0]*(r-2)
                lhs = [x % p for x in polpow(f, N, r, N)]
                rhs = sigma(polpow([a % p, 1] + [0]*(r-2), q, r, p), p, r, p)
                tot += 1; ok += (lhs == rhs)
    print(f"P1 (X+a)^N == sigma_p((X+a)^q) mod p : {ok}/{tot}")

# ---------- P3 ----------
def P3():
    rows = []
    for N in (15, 21, 35, 105, 165, 1155):
        # automorphisms of Z_N[Y]/(Y^2-1) fixing Z_N: Y -> u + vY with
        # (u+vY)^2 = 1 and {1, u+vY} a Z_N-basis (v a unit)
        cnt = 0
        for u in range(N):
            for v in range(N):
                if math.gcd(v, N) != 1: continue
                if (u*u + v*v) % N == 1 and (2*u*v) % N == 0: cnt += 1
        rows.append((N, cnt, 2**len(set(factor(N)))))
    print("P3 |Aut| vs 2^omega :", rows, "all equal:", all(c == t for _, c, t in rows))

# ---------- P4 ----------
def P4():
    semis_ok = 0; semis = 0; tri_sq = 0; tris = 0
    primes = [p for p in range(101, 3000) if is_prime(p)]
    for _ in range(300):
        p, q = random.sample(primes, 2); N = p*q
        g = math.gcd(p-1, q-1)
        liars = math.gcd(N-1, p-1) * math.gcd(N-1, q-1)          # Monier
        fixed = (1 + math.gcd(N-1, p-1)) * (1 + math.gcd(N-1, q-1))
        semis += 1; semis_ok += (liars == g*g and fixed == (1+g)**2)
    for _ in range(300):
        p, q, s = random.sample(primes[:120], 3); N = p*q*s
        liars = math.prod(math.gcd(N-1, x-1) for x in (p, q, s))
        tris += 1; tri_sq += (math.isqrt(liars)**2 == liars)
    # brute-force check of Monier on small N
    bf = []
    for N in (91, 561, 15*17, 7*11*13):
        c = sum(1 for a in range(1, N) if math.gcd(a, N) == 1 and pow(a, N-1, N) == 1)
        fx = sum(1 for a in range(N) if pow(a, N, N) == a)
        fs = factor(N)
        bf.append((N, c, math.prod(math.gcd(N-1, x-1) for x in fs), fx, math.prod(1+math.gcd(N-1, x-1) for x in fs)))
    print(f"P4 semiprime liars==g^2 & fixed==(1+g)^2: {semis_ok}/{semis}; "
          f"triprime liar count is a square: {tri_sq}/{tris}; brute-force Monier:", bf)

# ---------- P5 ----------
def P5():
    ok = 0; tot = 0
    for _ in range(200):
        F = 2*random.randrange(5*10**5, 5*10**6)
        good = [u for u in range(1, 60) if is_prime(1 + u*F)]
        if len(good) < 2: continue
        u, v = random.sample(good, 2); p, q = 1 + u*F, 1 + v*F
        N = p*q
        if F**3 <= N: continue
        # N = 1 + (u+v)F + uv F^2 ; uv < F so digits separate
        M = (N - 1)
        s_lo = (M // F) % F            # u+v (may carry if u+v >= F; not here)
        prod_ = M // (F*F)
        if (M // F) % F != (u+v) % F: pass
        # solve t^2 - s t + prod = 0
        disc = s_lo*s_lo - 4*prod_
        r = math.isqrt(disc) if disc >= 0 else -1
        tot += 1
        if r >= 0 and r*r == disc:
            uu = (s_lo + r)//2; ok += (1 + uu*F) in (p, q)
    print(f"P5 BLS N^(1/3) factoring from base-F digits: {ok}/{tot}")

# ---------- P6 ----------
def P6():
    rows = []
    for N in (15, 21, 35, 45, 105):
        seen = set(); orbits = 0
        for v0 in itertools.product(range(N), repeat=2):
            if v0 in seen: continue
            orbits += 1; stack = [v0]; seen.add(v0)
            while stack:
                x, y = stack.pop()
                for w in (((-y) % N, x), ((x + y) % N, y)):   # S, T
                    if w not in seen: seen.add(w); stack.append(w)
        tau = len([d for d in range(1, N+1) if N % d == 0])
        rows.append((N, orbits, tau))
    print("P6 #SL2-orbits vs tau(N):", rows, "all equal:", all(o == t for _, o, t in rows))

# ---------- P7 ----------
def P7():
    rows = []
    for N in (3*5*7, 7*11, 11*13*17, 3*7*11*19):
        fs = factor(N)
        ok = all(perm_sign([(b*x) % N for x in range(N)]) == jacobi(b, N)
                 for b in range(1, N) if math.gcd(b, N) == 1)
        tnr = [b for b in range(1, N) if all(jacobi(b, p) == -1 for p in fs)]
        par = all(jacobi(b, N) == (-1)**len(fs) for b in tnr)
        rows.append((N, ok, len(tnr), par))
    print("P7 (N, Zolotarev ok, #total-non-residues, Jacobi==(-1)^omega):", rows)

# ---------- P8 ----------
def P8():
    out = {}
    for k in (3, 5, 7):
        table = {}; clash = 0; n = 0
        for p in range(11, 6000):
            if not is_prime(p) or math.gcd(k, p-1) != 1: continue
            s = perm_sign([pow(x, k, p) for x in range(p)])
            key = p % (4*k); n += 1
            if key in table and table[key] != s: clash += 1
            table.setdefault(key, s)
        out[k] = (n, clash, dict(sorted(table.items())))
    print("P8 sign(x->x^k on F_p) vs p mod 4k  (k: #primes, #clashes, table):")
    for k, v in out.items(): print("   ", k, v)

# ---------- P9 ----------
def P9():
    """Torus Korselt test: x^(N+1) == 1 on the norm-1 torus of Z/N[sqrt d].
    Pure inert version (all p+1 | N+1) is impossible for squarefree pq, but with mixed
    characters a twin-prime product q(q+2) passes: (q+2)-1 = q+1 | (q+1)^2 = N+1."""
    def mul(x, y, d, N):
        return ((x[0]*y[0] + d*x[1]*y[1]) % N, (x[0]*y[1] + x[1]*y[0]) % N)
    def pw(x, e, d, N):
        r = (1, 0)
        while e:
            if e & 1: r = mul(r, x, d, N)
            x = mul(x, x, d, N); e >>= 1
        return r
    twins = [q for q in range(101, 20000) if is_prime(q) and is_prime(q+2)][:25]
    passed = 0; tried = 0
    for q in twins:
        N = q*(q+2)
        d = next(d for d in range(2, 500) if jacobi(d, q) == -1 and jacobi(d, q+2) == 1)
        ok = True
        for _ in range(20):
            a, b = random.randrange(N), random.randrange(1, N)
            num, den = (a % N, b % N), (a % N, (-b) % N)      # x = (a+b√d)/(a-b√d)
            nd = (den[0]*den[0] - d*den[1]*den[1]) % N
            if math.gcd(nd, N) != 1: continue
            inv = pow(nd, -1, N)
            den_inv = (den[0]*inv % N, (-den[1])*inv % N)      # conj(den)/norm(den)
            x = mul(num, den_inv, d, N)
            if pw(x, N+1, d, N) != (1, 0): ok = False; break
        tried += 1; passed += ok
    # control: random semiprimes with the same mixed-character d
    ctrl = 0; ctot = 0
    primes = [p for p in range(1001, 5000) if is_prime(p)]
    for _ in range(25):
        p, q = random.sample(primes, 2); N = p*q
        d = next((d for d in range(2, 500) if jacobi(d, p) == -1 and jacobi(d, q) == 1), None)
        if d is None: continue
        ok = True
        for _ in range(20):                                    # same 20-element test as above
            a, b = random.randrange(N), random.randrange(1, N)
            nd = (a*a - d*b*b) % N
            if math.gcd(nd, N) != 1: continue
            inv = pow(nd, -1, N); x = mul((a, b), (a*inv % N, b*inv % N), d, N)
            if pw(x, N+1, d, N) != (1, 0): ok = False; break
        ctot += 1; ctrl += ok
    print(f"P9 twin-prime semiprimes passing the mixed torus test: {passed}/{tried}; "
          f"random semiprimes passing: {ctrl}/{ctot}")

if __name__ == "__main__":
    import sys, time
    for name in (sys.argv[1:] or ["P1","P3","P4","P5","P6","P7","P8","P9"]):
        random.seed(name); t = time.time(); globals()[name](); print(f"   [{name} {time.time()-t:.1f}s]", flush=True)
