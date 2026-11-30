"""Round-4 experiment: linear (polytope/Presburger) counts are omega-blind;
the omega-sensitive bare counts live on nonlinear varieties (hyperbola/circle/
modular) that Barvinok cannot touch and that are factoring-gated.
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'real-arith'))
from ntlib import random_prime
import counts as C

def gen_dataset(W_bits, omega, count, rng, frac_window=0.10):
    pbits = W_bits // omega
    out, seen, att = [], set(), 0
    while len(out) < count and att < count * 500:
        att += 1
        ps = []; ok = True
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
    U1 = sum(rank[v] for v in pos) - n1 * (n1 + 1) / 2.0
    a = U1 / (n1 * n2)
    return max(a, 1 - a)

def main():
    rng = random.Random(4242)
    print("=" * 66)
    print("ROUND-4: bare counts of omega via Barvinok / Presburger lattice lens")
    print("=" * 66)

    # (V) validate the Ehrhart quasi-poly closed form vs brute force
    bad = sum(1 for N in range(0, 400) if C.quasi_2x3y(N) != C.quasi_2x3y_brute(N))
    print(f"(V) Ehrhart quasi-poly closed form: {400-bad}/400 agree with brute force\n")

    W = int(sys.argv[1]) if len(sys.argv) > 1 else 192
    COUNT = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    print(f"Magnitude-matched benchmark: N~{W} bits, {COUNT}/class.\n")
    data = {om: gen_dataset(W, om, COUNT, rng) for om in (2, 3, 4)}
    for om in (2, 3, 4):
        print(f"  omega={om}: {len(data[om])} N")
    xlog = {om: [math.log2(N) for N, _ in data[om]] for om in (2, 3, 4)}
    print()

    import numpy as np
    def resid(sc, cls):
        xs = sum((xlog[c] for c in cls), []); ys = sum((sc[c] for c in cls), [])
        x = np.array(xs, float); y = np.array(ys, float)
        g = ~(np.isnan(x) | np.isnan(y))
        if g.sum() < 5 or np.allclose(y[g], y[g][0]):
            return {c: list(sc[c]) for c in cls}
        mu = x[g].mean(); sd = x[g].std() or 1.0
        B = lambda xx: np.vstack([np.ones_like((xx-mu)/sd), (xx-mu)/sd,
                                  ((xx-mu)/sd)**2, ((xx-mu)/sd)**3]).T
        co, *_ = np.linalg.lstsq(B(x[g]), y[g], rcond=None)
        return {c: list(np.array(sc[c], float) - B(np.array(xlog[c], float)) @ co) for c in cls}

    # features
    feats = {}
    # LINEAR (factor-free, Barvinok-computable): take log of the count to tame size,
    #   then size-control removes the magnitude part, leaving any (N mod m)/omega signal.
    for nm, fn in C.LINEAR_COUNTS.items():
        feats[nm] = ('linear', lambda N, ps, fn=fn: math.log2(fn(N) + 1))
    # MULTIPLICATIVE/QUADRATIC (factor-GATED references):
    feats['M1 d(N)=2^omega *gated']  = ('mult', lambda N, ps: float(C.d_from_primes(ps)))
    feats['M2 Omega(N) *gated']      = ('mult', lambda N, ps: float(C.Omega(ps)))
    feats['M3 r_2(N) *gated']        = ('mult', lambda N, ps: float(C.r2_from_primes(ps)))

    scores = {nm: {om: [] for om in (2, 3, 4)} for nm in feats}
    for om in (2, 3, 4):
        for N, ps in data[om]:
            for nm, (_, fn) in feats.items():
                scores[nm][om].append(fn(N, ps))

    print(f"  {'count':34s} {'raw2v3':>7s} {'raw2v4':>7s} | {'ctl2v3':>7s} {'ctl2v4':>7s}")
    print("  " + "-" * 70)
    for nm, (kind, _) in feats.items():
        a23 = auc(scores[nm][2], scores[nm][3]); a24 = auc(scores[nm][2], scores[nm][4])
        r23 = resid(scores[nm], (2, 3)); r24 = resid(scores[nm], (2, 4))
        c23 = auc(r23[2], r23[3]); c24 = auc(r24[2], r24[4])
        tag = "  <- LINEAR: omega-blind" if kind == 'linear' else "  <- GATED (needs factoring)"
        print(f"  {nm:34s} {a23:7.3f} {a24:7.3f} | {c23:7.3f} {c24:7.3f}{tag}")
    print("  " + "-" * 70)
    print("  Linear/polytope counts: AUC->0.5 after size control (Ehrhart = magnitude")
    print("  + N mod m, both omega-blind). Multiplicative counts separate but each is")
    print("  a count on a NONLINEAR variety (xy=N, x^2+y^2=N) = not a polytope, and")
    print("  factoring-gated to compute. The Barvinok hypotheses exclude exactly the")
    print("  omega-sensitive cases.")

if __name__ == '__main__':
    main()
