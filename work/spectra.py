#!/usr/bin/env python3
"""
Hardness evidence for counting prime factors.

(A) Walsh-Hadamard (Boolean-Fourier) spectrum of factor-count-sensitive
    predicates as functions of the n bits of N:
        - omega(N) mod 2      (= mu-sign on squarefree N)
        - Omega(N) mod 2      (= Liouville lambda sign)
        - semiprime indicator [omega(N)=2 and squarefree]  (RSA-modulus detector)
    compared against an "easy" control [N mod 3 == 0] and the all-noise
    reference. We report Fourier weight by degree level, best low-degree
    (= bounded junta) correlation, and noise sensitivity NS_delta.

(B) Cheap-character rank experiment (fourier #13 / #5): for odd N, the
    F2-rank of the quadratic characters that are *evaluable without
    factoring* vs omega(N). Models them as: Jacobi symbol (.|N) plus
    characters of small conductor q<=Qmax (require q|N to be a character
    of (Z/N)*). Confirms rank stays O(small primes of N)+1, never omega.

(C) Multiplier / group-testing identity underpinning the oracle analysis:
    omega(m*N) - omega(N) = #{p in primes(m) : p does NOT divide N}.
"""
import sys, math, random
from sympy import factorint, primerange, jacobi_symbol

# ----------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------
def omega(n):
    return 0 if n < 2 else len(factorint(n))

def Omega(n):
    return 0 if n < 2 else sum(factorint(n).values())

def is_squarefree(n):
    if n < 1: return False
    return all(e == 1 for e in factorint(n).values())

def is_semiprime_sqfree(n):
    f = factorint(n)
    return len(f) == 2 and all(e == 1 for e in f.values())

# ----------------------------------------------------------------------
# (A) Walsh-Hadamard spectrum
# ----------------------------------------------------------------------
def walsh_hadamard(vec):
    """In-place fast WHT; vec length 2^n. Returns scaled transform
    f_hat(S) = (1/2^n) sum_x f(x) chi_S(x), with chi_S the +-1 char."""
    a = vec[:]
    h = 1
    n = len(a)
    while h < n:
        for i in range(0, n, h*2):
            for j in range(i, i+h):
                x = a[j]; y = a[j+h]
                a[j] = x + y
                a[j+h] = x - y
        h *= 2
    inv = 1.0 / n
    return [c*inv for c in a]

def popcount(x):
    return bin(x).count("1")

def spectrum_report(name, f_bool, n):
    """f_bool: list of +-1 over [0,2^n). Report degree-weight profile,
    best low-degree correlation, noise sensitivity."""
    N = 1 << n
    fh = walsh_hadamard(f_bool)          # fh[S] = Fourier coeff
    # Parseval check: sum fh^2 == mean(f^2) == 1 for +-1 valued
    total = sum(c*c for c in fh)
    # weight by degree (Hamming weight of S)
    W = [0.0]*(n+1)
    for S in range(N):
        W[popcount(S)] += fh[S]*fh[S]
    # best low-degree correlation: fraction of Fourier weight on levels <= d
    cum = []
    run = 0.0
    for d in range(n+1):
        run += W[d]
        cum.append(run)
    # noise sensitivity NS_delta = (1 - sum_S (1-2d)^{|S|} fh(S)^2)/2
    def NS(delta):
        s = 0.0
        for S in range(N):
            s += ((1-2*delta)**popcount(S)) * fh[S]*fh[S]
        return (1.0 - s)/2.0
    mean = fh[0]   # f_hat(emptyset) = E[f]
    out = {
        "name": name, "n": n, "parseval": total, "mean": mean,
        "W_by_degree": W, "cum_weight_le_d": cum,
        "NS": {d: NS(d) for d in (0.05, 0.10, 0.25, 0.5)},
    }
    return out

def run_spectra(n):
    N = 1 << n
    print(f"\n=== (A) Walsh spectrum, cube [0,2^{n}) = {N} points ===")
    targets = {}
    om  = [omega(x) for x in range(N)]
    Om  = [Omega(x) for x in range(N)]
    sqf = [is_squarefree(x) for x in range(N)]
    targets["omega mod2 (mu-sign)"] = [(-1)**(om[x] & 1) for x in range(N)]
    targets["Omega mod2 (Liouville)"] = [(-1)**(Om[x] & 1) for x in range(N)]
    targets["semiprime indicator"] = [(-1 if (om[x]==2 and sqf[x]) else 1) for x in range(N)]
    targets["[N mod 3 ==0] (easy control)"] = [(-1 if x%3==0 else 1) for x in range(N)]
    # a genuinely random control
    rng = random.Random(1); targets["random control"] = [rng.choice((-1,1)) for _ in range(N)]

    reports = {}
    for name, fb in targets.items():
        reports[name] = spectrum_report(name, fb, n)
    # print compact summary
    print(f"{'target':<34}{'E[f]':>8}{'wt<=1':>9}{'wt<=2':>9}{'wt<=3':>9}"
          f"{'NS.05':>8}{'NS.10':>8}{'NS.25':>8}")
    for name, r in reports.items():
        c = r["cum_weight_le_d"]
        def g(i): return c[i] if i < len(c) else c[-1]
        print(f"{name:<34}{r['mean']:>8.3f}{g(1):>9.3f}{g(2):>9.3f}{g(3):>9.3f}"
              f"{r['NS'][0.05]:>8.3f}{r['NS'][0.10]:>8.3f}{r['NS'][0.25]:>8.3f}")
    return reports

# ----------------------------------------------------------------------
# (B) cheap-character rank experiment
# ----------------------------------------------------------------------
def f2_rank(rows):
    """rank over F2 of a list of int bitmasks."""
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
            basis.sort(reverse=True)
    return len(basis)

def cheap_quadratic_rank(N, Qmax=64, n_eval=400, seed=0):
    """Build the F2 space V spanned by evaluation vectors of quadratic
    characters of (Z/N)*. Atoms = quadratic char at each prime p|N
    (Legendre (a|p)). 'Cheap' set = Jacobi (a|N) plus quadratic chars of
    small conductor q<=Qmax that actually divide N (so they are genuine
    characters of (Z/N)*). Compare rank(cheap) to omega and to rank(all atoms)."""
    rng = random.Random(seed)
    primes_N = sorted(factorint(N).keys())
    if 2 in primes_N:   # work with odd part; prime 2 is an O(1) correction
        return None
    # sample units
    units = []
    while len(units) < n_eval:
        a = rng.randrange(2, N)
        if math.gcd(a, N) == 1:
            units.append(a)
    def bitvec(fn):
        v = 0
        for i, a in enumerate(units):
            if fn(a) == -1:
                v |= (1 << i)
        return v
    # atoms: Legendre symbol at each prime p|N  -> full 2-torsion basis
    atom_vecs = [bitvec(lambda a, p=p: jacobi_symbol(a % p, p)) for p in primes_N]
    rank_atoms = f2_rank(atom_vecs)          # should equal omega(N)
    # cheap generators
    cheap = []
    cheap.append(bitvec(lambda a: jacobi_symbol(a, N)))        # Jacobi (a|N)
    for q in range(3, Qmax+1, 2):
        if N % q == 0:
            # quadratic character mod q (real char); use Legendre if q prime
            if len(factorint(q)) == 1 and list(factorint(q).values())[0] == 1:
                cheap.append(bitvec(lambda a, q=q: jacobi_symbol(a % q, q)))
    rank_cheap = f2_rank(cheap)
    small_primes_of_N = sum(1 for p in primes_N if p <= Qmax)
    return {
        "N": N, "omega": len(primes_N), "rank_atoms": rank_atoms,
        "rank_cheap": rank_cheap, "small_primes<=Qmax": small_primes_of_N,
    }

def run_cheap(trials=30, bits=34, Qmax=64, seed=0):
    print(f"\n=== (B) cheap quadratic-character rank vs omega (odd N ~2^{bits}) ===")
    print(f"{'N':>22}{'omega':>7}{'rank(all atoms)':>17}{'rank(cheap)':>13}{'small p|N':>11}")
    rng = random.Random(seed)
    rows = []
    done = 0
    # include some deliberately multi-factor and some semiprime N
    while done < trials:
        # random odd N around the target size with a few prime factors
        k = rng.randint(1, 6)
        ps = []
        for _ in range(k):
            ps.append(int(list(primerange(3, 1<<12))[rng.randrange(0, len(list(primerange(3,1<<12))))]))
        import functools, operator
        N = functools.reduce(operator.mul, ps, 1)
        if N < 3 or N % 2 == 0:
            continue
        r = cheap_quadratic_rank(N, Qmax=Qmax, seed=seed+done)
        if r is None:
            continue
        rows.append(r); done += 1
        print(f"{r['N']:>22}{r['omega']:>7}{r['rank_atoms']:>17}"
              f"{r['rank_cheap']:>13}{r['small_primes<=Qmax']:>11}")
    # summary
    max_gap = max(r["omega"] - r["rank_cheap"] for r in rows)
    print(f"\n  rank(cheap) - (small primes of N) is always <= 1 : "
          f"{all(r['rank_cheap'] <= r['small_primes<=Qmax']+1 for r in rows)}")
    print(f"  max( omega - rank(cheap) ) over trials = {max_gap}  "
          f"(this gap is exactly 'what factoring buys')")
    return rows

# ----------------------------------------------------------------------
# (C) multiplier identity for the oracle analysis
# ----------------------------------------------------------------------
def run_multiplier(trials=8, seed=3):
    print("\n=== (C) omega(mN) - omega(N) = #{p|m : p does not divide N} ===")
    rng = random.Random(seed)
    primeslist = list(primerange(3, 200))
    ok = True
    for _ in range(trials):
        N = rng.randrange(10**6, 10**7) | 1
        S = rng.sample(primeslist, rng.randint(1, 8))   # square-free multiplier
        import functools, operator
        m = functools.reduce(operator.mul, S, 1)
        lhs = omega(m*N) - omega(N)
        rhs = sum(1 for p in S if N % p != 0)
        ok &= (lhs == rhs)
        print(f"  N={N:>9}  |S|={len(S)}  omega(mN)-omega(N)={lhs:>2}  "
              f"#(p in S, p!|N)={rhs:>2}  {'ok' if lhs==rhs else 'MISMATCH'}")
    print(f"  identity holds on all trials: {ok}")
    return ok

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    run_spectra(n)
    run_cheap(trials=24, Qmax=64, seed=7)
    run_multiplier()
