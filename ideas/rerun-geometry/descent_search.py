"""Check C3 for ideas/rerun-geometry.md: is there a Euclid-type recursion for
H(x, D) = sum_{0<a<x} (a/D) mod 8 (queued as S3(b) in ideas/rerun-merged.md section 3.2)?

Method: functional-determinacy test. For every odd D in [3, DMAX] and odd x in [3, D), with
r = D mod x, build feature tuples that a one-step descent (x, D) -> (r, x) could use and measure
how much of H(x, D) mod 8 they leave undetermined (conditional entropy, bits). A true descent of
that form gives 0 bits. Positive control: the Jacobi symbol (x/D) itself under the same step.
stdlib only; ~1 min at DMAX = 2001.
"""
import math, sys
from collections import defaultdict

def jacobi(a, n):
    a %= n; t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: t = -t
        a %= n
    return t if n == 1 else 0

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2001
# prefix[D][x] = sum_{0<a<x} (a/D), for odd D
prefix = {}
for D in range(3, DMAX + 1, 2):
    s, row = 0, [0, 0]
    for a in range(1, D):
        s += jacobi(a, D); row.append(s)   # row[x] = sum_{a<x}
    prefix[D] = row

def H(x, D):
    if x <= 1 or D <= 1: return 0
    return prefix[D][x] if x <= D else None

def cond_entropy(pairs):
    groups = defaultdict(lambda: defaultdict(int))
    for f, t in pairs: groups[f][t] += 1
    tot = len(pairs); h = 0.0; pure = 0; hb = 0.0; nb = 0
    for g in groups.values():
        n = sum(g.values())
        if len(g) == 1: pure += n
        for c in g.values(): h -= c / tot * math.log2(c / n)
        if n >= 30:
            nb += n
            for c in g.values(): hb -= c * math.log2(c / n)
    marg = defaultdict(int)
    for _, t in pairs: marg[t] += 1
    h0 = -sum(c / tot * math.log2(c / tot) for c in marg.values())
    return h0, h, len(groups), pure / tot, (hb / nb if nb else float('nan')), nb / tot

def run(pop_name, Dfilter):
    A, B, C, J = [], [], [], []
    for D in range(3, DMAX + 1, 2):
        if not Dfilter(D): continue
        for x in range(3, D, 2):
            r = D % x
            if r == 0: continue
            t = H(x, D) % 8
            q = D // x
            hr = H(r, x) % 8
            fA = (D % 8, x % 8, q % 8, hr)
            if r % 2 == 1 and r > 1:
                r2 = x % r
                hr2 = H(r2, r) % 8 if r2 > 1 else 0
                jr = jacobi(r, x)
            else:
                hr2, jr = -1, 2
            fB = fA + (r % 8, jacobi(x, D), jr, hr2, H(x - r, x) % 8 if x - r > 1 else 0)
            fC = (D % 16, x % 16, q % 16, r % 16, hr, jacobi(x, D))
            A.append((fA, t)); B.append((fB, t)); C.append((fC, t))
            if r % 2 == 1:
                J.append(((D % 8, x % 8, r % 8, jacobi(r, x) if r > 0 else 0), jacobi(x, D)))
    for name, data in (("control (x/D) <- (r/x), D,x,r mod 8", J),
                       ("A: D,x,q mod 8 + H(r,x) mod 8", A),
                       ("B: A + r mod 8, (x/D), (r/x), H(x mod r, r), H(x-r, x)", B),
                       ("C: D,x,q,r mod 16 + H(r,x) mod 8 + (x/D)", C)):
        h0, h, ng, pure, hbig, cov = cond_entropy(data)
        print(f"[{pop_name}] {name}: n={len(data)}, groups={ng}, H(target)={h0:.3f} bits, "
              f"H(target|features)={h:.3f} bits, share in single-valued groups={pure:.3f}; "
              f"groups with >=30 members cover {cov:.2f} of data, H there={hbig:.3f} bits")

if __name__ == "__main__":
    run("D prime", is_prime)
    run("D odd squarefree composite", lambda D: not is_prime(D) and all(D % (p * p) for p in range(3, int(D ** .5) + 1, 2)))

# C3b. Stronger form: is H(x, D) mod 8 a function of (D mod 8, x mod 8) and the whole sequence of
# continued-fraction digits of D/x reduced mod m? Every finite-state descent that reads the Euclid
# quotients mod m (as the Jacobi symbol does, with m = 8) would make it so. Collisions decide.
def cf_digits(D, x):
    out = []
    while x:
        out.append(D // x); D, x = x, D % x
    return tuple(out)

def run_cf(m, pop_name, Dfilter):
    T, J = [], []
    for D in range(3, DMAX + 1, 2):
        if not Dfilter(D): continue
        for x in range(3, D, 2):
            if math.gcd(x, D) != 1: continue
            key = (D % 8, x % 8, tuple(a % m for a in cf_digits(D, x)))
            T.append((key, H(x, D) % 8)); J.append((key, jacobi(x, D)))
    for name, data in (("control (x/D)", J), ("H(x,D) mod 8", T)):
        h0, h, ng, pure, hbig, cov = cond_entropy(data)
        coll = sum(1 for _ in data) - ng
        print(f"[{pop_name}] CF digits mod {m}, {name}: n={len(data)}, groups={ng}, H={h0:.3f}, "
              f"H|key={h:.3f}, groups>=30 cover {cov:.2f}, H there={hbig:.3f}")

if __name__ == "__main__" and len(sys.argv) > 2:
    for m in (2, 4, 8):
        run_cf(m, "D prime", is_prime)
