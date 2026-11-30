"""Round-2 empirical probe: do any factor-free poly(log N) invariants over
Z / R / log N separate omega among magnitude-matched products of equal-size
primes?  Reports AUC (Mann-Whitney) per invariant for omega=2 vs 3 and 2 vs 4.

Methodology (from frobenius-probe hygiene note): all classes share the SAME
narrow N-window; primes within each N are equal-size; primes large enough that
no poly trial-division reaches them.
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ntlib import (is_probable_prime, random_prime,
                   strong_liar_count_squarefree, strong_liar_count_bruteforce)
import invariants as inv

def unit_test_monier():
    """Verify Monier formula against brute force on small squarefree composites."""
    bad = 0
    tested = 0
    small_primes = [3,5,7,11,13,17,19,23,29,31,37,41,43]
    import itertools
    for r in (2, 3):
        for combo in itertools.combinations(small_primes, r):
            N = 1
            for p in combo:
                N *= p
            if N > 3_000_000:
                continue
            exact = strong_liar_count_squarefree(list(combo))
            brute = strong_liar_count_bruteforce(N)
            tested += 1
            if exact != brute:
                bad += 1
                if bad <= 5:
                    print(f"  MISMATCH N={N} primes={combo} formula={exact} brute={brute}")
    print(f"Monier unit test: {tested-bad}/{tested} agree with brute force")
    return bad == 0

def gen_dataset(W_bits, omega, count, rng, frac_window=0.10):
    """`count` squarefree N, each with `omega` equal-size primes, where N is
    pinned to a tight magnitude window: bit_length==W_bits AND
    frac(log2 N) in [0, frac_window). This makes log2 N nearly identical across
    ALL omega-classes, so size cannot leak into any feature (no reliance on
    residualization). Returns list of (N, primes)."""
    pbits = W_bits // omega
    out = []
    seen = set()
    attempts = 0
    cap = count * 400
    while len(out) < count and attempts < cap:
        attempts += 1
        primes = []
        ok = True
        for _ in range(omega):
            p = random_prime(pbits, rng)
            if p in primes:
                ok = False
                break
            primes.append(p)
        if not ok:
            continue
        N = 1
        for p in primes:
            N *= p
        if N.bit_length() != W_bits or N in seen:
            continue
        if (math.log2(N) % 1.0) >= frac_window:
            continue
        seen.add(N)
        out.append((N, primes))
    return out

def residualize(scores_by_class, classes, xlog_by_class):
    """Remove dependence on log2(N): fit score ~ a+b*x+c*x^2 over the POOLED
    samples of the given classes, return residuals per class. Kills any
    magnitude-monotone leak (e.g. a smooth real-analytic function of N)."""
    xs = []
    ys = []
    for c in classes:
        xs += xlog_by_class[c]
        ys += scores_by_class[c]
    import numpy as np
    x = np.array(xs, float); y = np.array(ys, float)
    good = ~(np.isnan(x) | np.isnan(y))
    if good.sum() < 5 or np.allclose(y[good], y[good][0]):
        return {c: list(scores_by_class[c]) for c in classes}
    # center & scale regressor (range is narrow ~190-192; essential for cond.)
    mu = x[good].mean(); sd = x[good].std() or 1.0
    def basis(xx):
        z = (xx - mu) / sd
        return np.vstack([np.ones_like(z), z, z ** 2, z ** 3]).T
    try:
        coef, *_ = np.linalg.lstsq(basis(x[good]), y[good], rcond=None)
    except Exception:
        return {c: list(scores_by_class[c]) for c in classes}
    out = {}
    for c in classes:
        xc = np.array(xlog_by_class[c], float)
        pred = basis(xc) @ coef
        out[c] = list(np.array(scores_by_class[c], float) - pred)
    return out

def auc(pos_scores, neg_scores):
    """Mann-Whitney AUC: P(random pos > random neg), ties=0.5. Symmetric
    report folded to [0.5,1] via max(auc,1-auc)."""
    pos = sorted(pos_scores)
    allv = sorted([(v, 1) for v in pos_scores] + [(v, 0) for v in neg_scores])
    # rank-sum
    n1 = len(pos_scores); n2 = len(neg_scores)
    if n1 == 0 or n2 == 0:
        return float('nan')
    # assign average ranks
    ranks = {}
    i = 0
    vals = sorted(v for v, _ in allv)
    # compute rank sum of positives with tie handling
    combined = sorted(pos_scores + neg_scores)
    # build rank lookup with average ranks
    rank_of = {}
    j = 0
    n = len(combined)
    while j < n:
        k = j
        while k + 1 < n and combined[k + 1] == combined[j]:
            k += 1
        avg = (j + k) / 2.0 + 1  # 1-indexed average rank
        rank_of[combined[j]] = avg
        j = k + 1
    R1 = sum(rank_of[v] for v in pos_scores)
    U1 = R1 - n1 * (n1 + 1) / 2.0
    a = U1 / (n1 * n2)
    return max(a, 1 - a)

def main():
    rng = random.Random(20261130)
    print("=" * 68)
    print("ROUND-2 PROBE: real/integer/log invariants vs omega")
    print("=" * 68)
    ok = unit_test_monier()
    if not ok:
        print("WARNING: Monier formula failed unit test; reference density unreliable")
    print()

    W = int(sys.argv[1]) if len(sys.argv) > 1 else 192
    COUNT = int(sys.argv[2]) if len(sys.argv) > 2 else 250
    MR_M = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    print(f"N-window: ~{W} bits.  {COUNT} samples/class.  MR bases m={MR_M}.")
    print(f"omega=2 primes ~{W//2}b, omega=3 ~{W//3}b, omega=4 ~{W//4}b "
          f"(all >> any poly trial-division bound)\n")

    data = {}
    for om in (2, 3, 4):
        data[om] = gen_dataset(W, om, COUNT, rng)
        sizes = [N.bit_length() for N, _ in data[om]]
        print(f"  omega={om}: {len(data[om])} N, bitlen {min(sizes)}-{max(sizes)}")
    print()

    # feature names in order; MR features computed ONCE per N (shared bases)
    FACTOR_FREE = ['S0 log2(N) [size ctrl]', 'A1 frac(sqrt N)', 'A2 frac(cbrt N)',
                   'A3 frac(phi*N)', 'B1 N mod 5040', 'C1 Fib gcd-ladder K200',
                   'E1 floor-sum K400', 'E2 small-div-count K400', 'F1 theta_3(q(N))',
                   'G1 smooth-omega B1e4', 'D1 MR strong-liar frac',
                   'D2 MR euler frac', 'D3 MR hit(-1) frac']
    GATED = ['R1* exact SL density', 'R2* omega (cheat)']
    ALLNAMES = FACTOR_FREE + GATED

    def features_of(N, primes, rng):
        mr = inv.mr_features(N, MR_M, rng)
        return {
            'S0 log2(N) [size ctrl]': math.log2(N),
            'A1 frac(sqrt N)': inv.feat_frac_sqrt(N),
            'A2 frac(cbrt N)': inv.feat_frac_cbrt(N),
            'A3 frac(phi*N)': inv.feat_frac_golden(N),
            'B1 N mod 5040': inv.feat_N_mod_M(N),
            'C1 Fib gcd-ladder K200': inv.feat_fib_gcd_ladder(N, 200),
            'E1 floor-sum K400': inv.feat_floor_sum(N, 400),
            'E2 small-div-count K400': inv.feat_small_divisor_count(N, 400),
            'F1 theta_3(q(N))': inv.feat_theta(N),
            'G1 smooth-omega B1e4': inv.feat_smooth_omega(N, 10000),
            'D1 MR strong-liar frac': mr['mr_strong_frac'],
            'D2 MR euler frac': mr['mr_euler_frac'],
            'D3 MR hit(-1) frac': mr['mr_minusone_frac'],
            'R1* exact SL density': inv.ref_exact_strong_liar_density(primes),
            'R2* omega (cheat)': inv.ref_omega(primes),
        }

    scores = {name: {om: [] for om in (2, 3, 4)} for name in ALLNAMES}
    for om in (2, 3, 4):
        frng = random.Random(777 + om)
        for N, primes in data[om]:
            f = features_of(N, primes, frng)
            for name in ALLNAMES:
                scores[name][om].append(f.get(name, float('nan')))
    feats = {n: None for n in ALLNAMES}

    xlog = {om: [math.log2(N) for N, _ in data[om]] for om in (2, 3, 4)}

    print("RAW AUC (may include magnitude leak) and SIZE-CONTROLLED AUC")
    print("(features residualized against a+b*log2 N+c*log2^2 N before AUC)\n")
    print(f"{'invariant':26s} {'raw 2v3':>8s} {'raw 2v4':>8s} | "
          f"{'ctl 2v3':>8s} {'ctl 2v4':>8s}  verdict")
    print("-" * 74)
    for name, fn in feats.items():
        raw = {om: [v for v in scores[name][om] if not math.isnan(v)] for om in (2,3,4)}
        a23 = auc(raw[2], raw[3]); a24 = auc(raw[2], raw[4])
        # size-controlled (residualized), computed pairwise
        r23 = residualize(scores[name], (2, 3), xlog)
        r24 = residualize(scores[name], (2, 4), xlog)
        c23 = auc([v for v in r23[2] if not math.isnan(v)],
                  [v for v in r23[3] if not math.isnan(v)])
        c24 = auc([v for v in r24[2] if not math.isnan(v)],
                  [v for v in r24[4] if not math.isnan(v)])
        sep = max(c23, c24)
        verd = "SEPARATES" if sep > 0.60 else ("weak?" if sep > 0.55 else "null")
        star = " *gated" if name.startswith('R') else ""
        print(f"{name:26s} {a23:8.3f} {a24:8.3f} | {c23:8.3f} {c24:8.3f}  {verd}{star}")
    print("-" * 74)
    print("AUC folded to [0.5,1]; 0.5=no separation. n~%d/class. "
          "'ctl' = size leak removed." % COUNT)

    # ---- sampling-lemma quantification: exact density vs estimable density ----
    print("\nSAMPLING-LEMMA GAP (exact arithmetic separates; estimate cannot):")
    for om in (2, 3, 4):
        dens = scores['R1* exact SL density'][om]
        est = scores['D1 MR strong-liar frac'][om]
        mean_d = sum(dens) / len(dens)
        allzero = all(e == 0.0 for e in est)
        need = int(1.0 / mean_d) if mean_d > 0 else -1
        print(f"  omega={om}: exact SL density mean={mean_d:.3e}  "
              f"=> ~{need:,} random bases to see ONE strong liar; "
              f"estimate@m={MR_M} all-zero={allzero}")
    print("  => the omega signal lives in a value of size ~N^{-1}; reading it by"
          "\n     sampling needs ~N^{1-o(1)} bases, OR you hit a nontrivial sqrt(1)"
          "\n     = gcd gives a factor (density dichotomy). Both routes = factoring.")

    # ---- strongest test: best LINEAR COMBINATION of ALL factor-free features ----
    # If even a cross-validated classifier over the whole cheap feature vector is
    # ~0.5, there is no exploitable signal hiding in any combination.
    import numpy as np
    combo_names = [n for n in FACTOR_FREE if n != 'S0 log2(N) [size ctrl]']
    def build_XY(cA, cB):
        X, y = [], []
        for lab, c in ((1, cA), (0, cB)):
            for i in range(len(data[c])):
                X.append([scores[n][c][i] for n in combo_names])
                y.append(lab)
        X = np.array(X, float); y = np.array(y, float)
        X = np.nan_to_num(X)
        # standardize columns
        mu = X.mean(0); sd = X.std(0); sd[sd == 0] = 1
        return (X - mu) / sd, y
    def cv_auc_logreg(X, y, folds=5, seed=0):
        rs = np.random.RandomState(seed)
        idx = rs.permutation(len(y))
        aucs = []
        for f in range(folds):
            te = idx[f::folds]; tr = np.setdiff1d(idx, te)
            Xtr, ytr, Xte, yte = X[tr], y[tr], X[te], y[te]
            w = np.zeros(X.shape[1]); b = 0.0; lr = 0.1
            for _ in range(300):  # simple logistic GD + L2
                z = Xtr @ w + b; p = 1 / (1 + np.exp(-z)); g = p - ytr
                w -= lr * (Xtr.T @ g / len(ytr) + 0.01 * w); b -= lr * g.mean()
            s = Xte @ w + b
            pos = s[yte == 1]; neg = s[yte == 0]
            aucs.append(auc(list(pos), list(neg)))
        return float(np.mean(aucs))
    print("\nSTRONGEST TEST - best cross-validated LINEAR classifier over ALL "
          "\nfactor-free features (5-fold CV, logistic regression):")
    for (a, b) in ((2, 3), (2, 4), (3, 4)):
        X, y = build_XY(a, b)
        print(f"  omega {a} vs {b}: CV-AUC = {cv_auc_logreg(X, y):.3f}")
    print("  (0.5 = no learnable signal in any linear combination of cheap features)")

if __name__ == '__main__':
    main()
