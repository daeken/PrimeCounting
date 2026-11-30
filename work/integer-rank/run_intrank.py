"""Round-3 probe: the integer / division-free RANK crux for omega(N).

Resolves the single open 'escape test' from rank-descent.md sec.3 & frobenius.md:
can the rank/nullity of an integer Berlekamp/Frobenius M(N) be computed
division-free (Faddeev-LeVerrier / Bareiss) without inverting a zero-divisor,
AND does it yield omega?

Three parts:
  (V) VERIFY the CRT identity  z(N) = min_{p|N} nu_p  (division-free nullity is a
      MINIMUM over primes, not a COUNT) on small N with known factorization.
  (A) AUC of division-free (over Z/N) and integer-lift (over Z) invariants vs
      omega on the magnitude-matched benchmark.
  (S) side-exit (zero-divisor) rate: the only way elimination sees per-prime
      structure is the factoring branch.
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'real-arith'))
from ntlib import is_probable_prime, random_prime
import objects as ob
import linalg as la

# ---------------- matched dataset (same hygiene as round 2) ----------------
def gen_dataset(W_bits, omega, count, rng, frac_window=0.10):
    pbits = W_bits // omega
    out, seen, att = [], set(), 0
    while len(out) < count and att < count * 500:
        att += 1
        ps = []
        ok = True
        for _ in range(omega):
            p = random_prime(pbits, rng)
            if p in ps:
                ok = False; break
            ps.append(p)
        if not ok:
            continue
        N = 1
        for p in ps:
            N *= p
        if N.bit_length() != W_bits or N in seen:
            continue
        if (math.log2(N) % 1.0) >= frac_window:
            continue
        seen.add(N); out.append((N, ps))
    return out

def auc(pos, neg):
    n1, n2 = len(pos), len(neg)
    if n1 == 0 or n2 == 0:
        return float('nan')
    comb = sorted(pos + neg); rank = {}; j = 0; n = len(comb)
    while j < n:
        k = j
        while k + 1 < n and comb[k + 1] == comb[j]:
            k += 1
        rank[comb[j]] = (j + k) / 2.0 + 1; j = k + 1
    R1 = sum(rank[v] for v in pos)
    U1 = R1 - n1 * (n1 + 1) / 2.0
    a = U1 / (n1 * n2)
    return max(a, 1 - a)

# ---------------- (V) verify z(N) = min_p nu_p ----------------
def charpoly_mod(M, m):
    return la.faddeev_leverrier_mod([[x % m for x in row] for row in M], m)

def local_nullity(Q_intlift, p, a_exp):
    """trailing-zero count of charpoly(Q - I) over Z/p^a (algebraic nullity)."""
    pe = p ** a_exp
    B = la.faddeev_leverrier_mod([[(Q_intlift[i][j] - (1 if i == j else 0)) % pe
                                   for j in range(len(Q_intlift))]
                                  for i in range(len(Q_intlift))], pe)
    return la.trailing_zero_count_mod(B, pe)

def verify_crt_identity(rng, trials=200):
    print("(V) VERIFY  z(N) = min_{p|N} nu_p   (division-free nullity = MIN, not COUNT)")
    fname, f = 'f5a', ob.POLYS['f5a']
    bad = 0; tested = 0; examples = []
    for _ in range(trials):
        omega = rng.choice([2, 3, 4])
        ps = []
        while len(ps) < omega:
            p = random_prime(rng.choice([7, 8, 9]), rng)  # small primes, >5=deg
            if p > 5 and p not in ps:
                ps.append(p)
        N = 1
        for p in ps:
            N *= p
        Q = ob.frobenius_matrix(f, N)
        B = ob.minus_I(Q, N)
        cp = la.faddeev_leverrier_mod(B, N)
        zN = la.trailing_zero_count_mod(cp, N)
        nus = [local_nullity(Q, p, 1) for p in ps]
        tested += 1
        if zN != min(nus):
            bad += 1
            if len(examples) < 3:
                examples.append((N, ps, zN, nus))
        elif len(examples) < 2:
            examples.append((N, sorted(ps), zN, nus))
    for (N, ps, zN, nus) in examples[:3]:
        print(f"    N={N} omega={len(ps)}  z(N)={zN}  nu_p={nus}  min={min(nus)}  "
              f"[{'OK' if zN==min(nus) else 'MISMATCH'}]")
    print(f"    => {tested-bad}/{tested} satisfy z(N)=min_p nu_p. "
          f"z(N) ignores how MANY primes share the min => no omega content.\n")
    return bad == 0

# ---------------- features (factor-free, division-free / integer-lift) -------
def features(N, f):
    Q = ob.frobenius_matrix(f, N)          # entries in [0,N) = canonical lift
    B = ob.minus_I(Q, N)
    r = len(Q)
    out = {}
    # --- division-free over Z/N ---
    cpB = la.faddeev_leverrier_mod(B, N)
    cpQ = la.faddeev_leverrier_mod(Q, N)
    out['zB (df-nullity Q-I)'] = float(la.trailing_zero_count_mod(cpB, N))
    out['zQ (df-nullity Q)']   = float(la.trailing_zero_count_mod(cpQ, N))
    out['trace Q /N']          = (sum(Q[i][i] for i in range(r)) % N) / N
    out['det(Q) modN /N']      = (cpQ[0] * ((-1) ** r)) % N / N  # c_0 = (-1)^r det
    out['cp1(B) /N']           = cpB[1] / N
    # --- integer lift over Z (fraction-free) ---
    detZ = la.bareiss_det(Q)
    out['log|det_Z(Q)|']       = math.log2(abs(detZ)) if detZ else 0.0
    out['rankQ(B) over Q']     = float(la.frac_free_rank_Q(B))
    cpZ = la.charpoly_Z(B)
    out['#zero int-cp coeffs'] = float(sum(1 for c in cpZ if c == 0))
    out['gcd(det_Z,N)>1']      = 1.0 if math.gcd(abs(detZ) % N if detZ else 0, N) not in (1, N) else 0.0
    return out

# ---------------- main ----------------
def main():
    rng = random.Random(31337)
    print("=" * 70)
    print("ROUND-3: integer / division-free rank of Berlekamp-Frobenius M(N)")
    print("=" * 70)
    verify_crt_identity(random.Random(99))

    W = int(sys.argv[1]) if len(sys.argv) > 1 else 192
    COUNT = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    FNAME = sys.argv[3] if len(sys.argv) > 3 else 'f5a'
    f = ob.POLYS[FNAME]
    print(f"(A) AUC vs omega.  f={FNAME} deg {len(f)-1}, N~{W} bits, {COUNT}/class, "
          f"magnitude-matched.\n")
    data = {om: gen_dataset(W, om, COUNT, rng) for om in (2, 3, 4)}
    for om in (2, 3, 4):
        print(f"    omega={om}: {len(data[om])} N")
    print()

    names = None
    scores = {}
    xlog = {om: [] for om in (2, 3, 4)}
    for om in (2, 3, 4):
        for N, ps in data[om]:
            fe = features(N, f)
            if names is None:
                names = list(fe.keys())
                scores = {nm: {o: [] for o in (2, 3, 4)} for nm in names}
            for nm in names:
                scores[nm][om].append(fe[nm])
            xlog[om].append(math.log2(N))

    import numpy as np
    def resid(sc, cls):
        xs = []; ys = []
        for c in cls:
            xs += xlog[c]; ys += sc[c]
        x = np.array(xs, float); y = np.array(ys, float)
        g = ~(np.isnan(x) | np.isnan(y))
        if g.sum() < 5 or np.allclose(y[g], y[g][0]):
            return {c: list(sc[c]) for c in cls}
        mu = x[g].mean(); sd = x[g].std() or 1.0
        B = lambda xx: np.vstack([np.ones_like((xx-mu)/sd), (xx-mu)/sd,
                                  ((xx-mu)/sd)**2, ((xx-mu)/sd)**3]).T
        co, *_ = np.linalg.lstsq(B(x[g]), y[g], rcond=None)
        return {c: list(np.array(sc[c], float) - B(np.array(xlog[c], float)) @ co) for c in cls}

    print(f"    {'invariant':24s} {'raw2v3':>7s} {'raw2v4':>7s} | "
          f"{'ctl2v3':>7s} {'ctl2v4':>7s}  verdict")
    print("    " + "-" * 64)
    for nm in names:
        a23 = auc(scores[nm][2], scores[nm][3]); a24 = auc(scores[nm][2], scores[nm][4])
        r23 = resid(scores[nm], (2, 3)); r24 = resid(scores[nm], (2, 4))
        c23 = auc(r23[2], r23[3]); c24 = auc(r24[2], r24[4])
        sep = max(c23, c24)
        verd = "SEPARATES" if sep > 0.60 else ("weak?" if sep > 0.56 else "null")
        print(f"    {nm:24s} {a23:7.3f} {a24:7.3f} | {c23:7.3f} {c24:7.3f}  {verd}")
    print("    " + "-" * 64)

    # best linear combo over all features
    import numpy as np
    def build(cA, cB):
        X, y = [], []
        for lab, c in ((1, cA), (0, cB)):
            for i in range(len(data[c])):
                X.append([scores[nm][c][i] for nm in names]); y.append(lab)
        X = np.nan_to_num(np.array(X, float)); y = np.array(y, float)
        mu = X.mean(0); sd = X.std(0); sd[sd == 0] = 1
        return (X - mu) / sd, y
    def cvauc(X, y, folds=5, seed=1):
        rs = np.random.RandomState(seed); idx = rs.permutation(len(y)); aus = []
        for fo in range(folds):
            te = idx[fo::folds]; tr = np.setdiff1d(idx, te)
            w = np.zeros(X.shape[1]); b = 0.0
            for _ in range(300):
                p = 1/(1+np.exp(-(X[tr]@w+b))); g = p-y[tr]
                w -= 0.1*(X[tr].T@g/len(tr)+0.01*w); b -= 0.1*g.mean()
            s = X[te]@w+b
            aus.append(auc(list(s[y[te]==1]), list(s[y[te]==0])))
        return float(np.mean(aus))
    print("    best CV linear classifier over ALL invariants:")
    for (a, b) in ((2, 3), (2, 4)):
        X, y = build(a, b)
        print(f"      omega {a} vs {b}: CV-AUC = {cvauc(X, y):.3f}")

    # ---------------- (S) side-exit rate ----------------
    print("\n(S) side-exit: fraction of N where Gaussian elimination on (Q-I) over")
    print("    Z/N meets a zero-divisor pivot = outputs a proper factor (factoring).")
    for om in (2, 3, 4):
        hits = 0
        for N, ps in data[om]:
            Q = ob.frobenius_matrix(f, N)
            B = ob.minus_I(Q, N)
            g = la.gauss_elim_sideexit(B, N)
            if g is not None and 1 < g < N and N % g == 0:
                hits += 1
        print(f"    omega={om}: {hits}/{len(data[om])} side-exits "
              f"({'these ARE factorizations' if hits else 'none at this size'})")

if __name__ == '__main__':
    main()
