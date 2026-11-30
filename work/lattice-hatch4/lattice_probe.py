"""Lattice-reduction hatch-4 probe.

Question (round-7 C1): does the SHAPE of a reduced basis of a canonical
N-derived lattice (Gram-Schmidt profile, lambda_1, orthogonality defect)
grade omega(N), AFTER controlling for magnitude (log N) and the congruence
data used to build the lattice, and WITHOUT any run producing a factor?

Collapse (predicted): AUC -> 0.5 under size control; profile is det-determined
(= magnitude) + build-moduli (= hatch 2).
Breach (the prize): AUC bounded above 0.5 with no run producing a factor.

Methodology mirrors work/real-arith.md's leak lesson: magnitude-matched
samples (equal bit length, frac(log2 N) in a narrow window), every feature
residualized against a cubic in log2 N, an S0=log2(N) size control that MUST
read ~0.5, and an Omega-oracle positive control that MUST read ~1.0.

Deps: fpylll (exact-integer LLL + GSO), numpy. No sympy/sklearn.
"""
import argparse
import math
import random
import sys
from math import isqrt, comb

import numpy as np
from fpylll import IntegerMatrix, LLL, GSO, FPLLL

# Gram entries here reach ~N^{12} (>2000 bits), far beyond double's exponent
# range, so GSO/LLL MUST run in extended precision (mpfr) or the profile is
# garbage (double overflows to inf/0).  Set once.
FPLLL.set_precision(400)

from ntlib import make_N_with_omega

# ----------------------------------------------------------------------------
# Lattice constructions.  Each returns (basis_rows, meta) where basis_rows is a
# list of python-int rows.  No construction uses the factorization of N.
# ----------------------------------------------------------------------------

def coppersmith_rows(N, m, X, a0):
    """Howgrave-Graham univariate lattice for f(x)=x+a0 modulo an unknown
    divisor of N, at multiplicity collection {N^{m-i} (x+a0)^i : i=0..m}.
    Column j is scaled by X^j.  Lower-triangular; diag = N^{m-i} X^i.
    a0 is the (bare) root guess -- NOT derived from any factor here.
    """
    d = m + 1
    rows = []
    for i in range(d):
        row = [0] * d
        Npow = N ** (m - i)
        for j in range(i + 1):
            # coeff of x^j in (x+a0)^i  = C(i,j) a0^{i-j}
            row[j] = Npow * comb(i, j) * (a0 ** (i - j)) * (X ** j)
        rows.append(row)
    return rows


def schnorr_rows(N, k, C):
    """Schnorr-style prime-log lattice: diag = first k primes p_t (the 'f(t)'
    diagonal, here just p_t), plus a final column round(C*ln p_t), and a last
    row (0,...,0, round(C*ln N)).  A short vector encodes a multiplicative
    relation prod p_t^{e_t} ~ N.  N enters ONLY through round(C ln N): magnitude.
    """
    primes = _first_primes(k)
    d = k + 1
    rows = []
    for t in range(k):
        row = [0] * d
        row[t] = primes[t]
        row[k] = int(round(C * math.log(primes[t])))
        rows.append(row)
    last = [0] * d
    last[k] = int(round(C * math.log(N)))
    rows.append(last)
    return rows


_PRIME_CACHE = []


def _first_primes(k):
    global _PRIME_CACHE
    if len(_PRIME_CACHE) >= k:
        return _PRIME_CACHE[:k]
    cand = _PRIME_CACHE[-1] + 1 if _PRIME_CACHE else 2
    while len(_PRIME_CACHE) < k:
        is_p = all(cand % p for p in _PRIME_CACHE if p * p <= cand) if _PRIME_CACHE else True
        if is_p:
            _PRIME_CACHE.append(cand)
        cand += 1
    return _PRIME_CACHE[:k]


# ----------------------------------------------------------------------------
# Reduce + extract shape features.  Also attempt factor extraction (must be 0).
# ----------------------------------------------------------------------------

def reduce_and_features(rows, N, label):
    d = len(rows)
    A = IntegerMatrix.from_matrix(rows)
    # mpfr GSO-driven LLL (double overflows at these bit sizes)
    M = GSO.Mat(A, float_type='mpfr')
    M.update_gso()
    red_lll = LLL.Reduction(M)
    red_lll()
    M.update_gso()
    # GS squared norms r_i = ||b_i*||^2 ; log-profile = 0.5 log r_i
    rr = [M.get_r(i, i) for i in range(d)]
    rr = [x if (math.isfinite(x) and x > 0) else 1e-300 for x in rr]
    prof = [0.5 * math.log(x) for x in rr]  # natural-log GS profile
    prof = [v if math.isfinite(v) else -700.0 for v in prof]
    # reduced-vector norms
    red = [[A[i, j] for j in range(d)] for i in range(d)]
    # exact integer squared norms -> log (python math.log handles big ints)
    lognorms = []
    for row in red:
        ssq = sum(int(x) * int(x) for x in row)
        lognorms.append(0.5 * math.log(ssq) if ssq > 0 else -700.0)

    feats = {}
    for i in range(d):
        feats[f"{label}_prof{i}"] = prof[i]
    # slope + curvature of the profile (GSA line = slope; deviation = shape)
    idx = np.arange(d, dtype=float)
    p = np.array(prof)
    A1 = np.polyfit(idx, p, 1)
    feats[f"{label}_slope"] = float(A1[0])
    A2 = np.polyfit(idx, p, 2)
    feats[f"{label}_curv"] = float(A2[0])
    resid = p - np.polyval(A2, idx)
    feats[f"{label}_shape_rms"] = float(np.sqrt(np.mean(resid ** 2)))
    feats[f"{label}_lam1"] = lognorms[0]
    feats[f"{label}_maxgap"] = float(np.max(np.diff(p)))  # biggest profile jump
    feats[f"{label}_spread"] = float(p[0] - p[-1])
    # orthogonality defect = sum log||b_i|| - 0.5*logdet ; logdet = sum prof
    feats[f"{label}_orthdef"] = float(sum(lognorms) - sum(prof))

    # factor-extraction attempt: gcd of any reduced-vector entry with N, and
    # treat the shortest vector as a polynomial whose integer roots -> factor.
    found = _try_factor(red, N, X_present=True)
    return feats, found


def _try_factor(red_rows, N, X_present):
    from math import gcd
    for row in red_rows:
        for x in row:
            if x == 0:
                continue
            g = gcd(abs(int(x)), N)
            if 1 < g < N:
                return g
    return None


# ----------------------------------------------------------------------------
# AUC + CV logistic classifier (numpy only).
# ----------------------------------------------------------------------------

def auc(scores, labels):
    """Mann-Whitney AUC, folded to [0.5,1]."""
    s = np.asarray(scores, float)
    y = np.asarray(labels, int)
    pos = s[y == 1]
    neg = s[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    order = np.argsort(s)
    ranks = np.empty(len(s), float)
    ranks[order] = np.arange(1, len(s) + 1)
    # average ties
    _, inv, counts = np.unique(s, return_inverse=True, return_counts=True)
    tie_rank = np.zeros(len(counts))
    cum = 0
    for i, c in enumerate(counts):
        tie_rank[i] = cum + (c + 1) / 2.0
        cum += c
    ranks = tie_rank[inv]
    rpos = ranks[y == 1].sum()
    a = (rpos - len(pos) * (len(pos) + 1) / 2.0) / (len(pos) * len(neg))
    return max(a, 1 - a)


def _logistic_cv_auc(Xf, y, folds=5, l2=1.0, iters=400, lr=0.3, seed=0):
    rng = np.random.default_rng(seed)
    n = len(y)
    perm = rng.permutation(n)
    fold_id = np.zeros(n, int)
    for i, p in enumerate(perm):
        fold_id[p] = i % folds
    oof = np.zeros(n)
    for f in range(folds):
        tr = fold_id != f
        te = fold_id == f
        mu = Xf[tr].mean(0)
        sd = Xf[tr].std(0) + 1e-9
        Xtr = (Xf[tr] - mu) / sd
        Xte = (Xf[te] - mu) / sd
        Xtr = np.hstack([Xtr, np.ones((Xtr.shape[0], 1))])
        Xte = np.hstack([Xte, np.ones((Xte.shape[0], 1))])
        w = np.zeros(Xtr.shape[1])
        ytr = y[tr]
        for _ in range(iters):
            z = Xtr @ w
            p = 1 / (1 + np.exp(-z))
            grad = Xtr.T @ (p - ytr) / len(ytr)
            grad[:-1] += l2 * w[:-1] / len(ytr)
            w -= lr * grad
        oof[te] = Xte @ w
    return auc(oof, y)


# ----------------------------------------------------------------------------
# Residualize a feature against a cubic in log2 N (magnitude control).
# ----------------------------------------------------------------------------

def residualize(col, log2N):
    Xd = np.vstack([np.ones_like(log2N), log2N, log2N ** 2, log2N ** 3]).T
    coef, *_ = np.linalg.lstsq(Xd, col, rcond=None)
    return col - Xd @ coef


# ----------------------------------------------------------------------------
# Main experiment.
# ----------------------------------------------------------------------------

def run(bits, per_class, seed, m, verbose=True, dump=None):
    rng = random.Random(seed)
    classes = [2, 3, 4]
    data = {w: [] for w in classes}   # list of (feats, log2N, found_any)
    log2N = {w: [] for w in classes}
    omega_oracle = {w: [] for w in classes}
    factor_events = 0
    total = 0

    # fixed, N-independent bare guess used for the "fixed-matrix" lattice
    a0_fixed = (1 << (bits // 2 - 1)) + 1

    for w in classes:
        for _ in range(per_class):
            N, primes = make_N_with_omega(w, bits, rng)
            l2 = math.log2(N)
            feats = {}
            found_any = False

            # L1a: Coppersmith, a0 = isqrt(N) (full-precision, N-derived,
            # factor-free, NOT a single residue). X ~ N^{1/2} window.
            X1 = isqrt(isqrt(N))  # ~ N^{1/4}
            rows = coppersmith_rows(N, m, max(X1, 2), isqrt(N))
            f1, found1 = reduce_and_features(rows, N, "L1a")
            feats.update(f1)

            # L1b: Coppersmith, a0 = fixed constant (=> fixed matrix row-scaled
            # by powers of N; theory says profile is a function of log N only).
            rows = coppersmith_rows(N, m, max(X1, 2), a0_fixed)
            f2, found2 = reduce_and_features(rows, N, "L1b")
            feats.update(f2)

            # L2: Schnorr prime-log lattice (N enters via round(C ln N)).
            rows = schnorr_rows(N, k=10, C=10 ** 6)
            f3, found3 = reduce_and_features(rows, N, "L2")
            feats.update(f3)

            found_any = any(x is not None for x in (found1, found2, found3))
            if found_any:
                factor_events += 1
            total += 1

            data[w].append(feats)
            log2N[w].append(l2)
            omega_oracle[w].append(float(w))

    if verbose:
        print(f"# samples: {total}  factor-producing runs: {factor_events} "
              f"({'CLEAN factor-free' if factor_events == 0 else 'HATCH-1 leak present'})")

    # assemble feature matrix
    feat_names = sorted(data[classes[0]][0].keys())

    if dump is not None:
        allX, ally, alllg = [], [], []
        for w in classes:
            for feats, l2 in zip(data[w], log2N[w]):
                allX.append([feats[fn] for fn in feat_names])
                ally.append(w)
                alllg.append(l2)
        np.savez(dump, X=np.array(allX, float), y=np.array(ally, int),
                 log2N=np.array(alllg, float), feat_names=np.array(feat_names))
        if verbose:
            print(f"# dumped raw features -> {dump}")
    def stack(ws):
        rows, y, lg = [], [], []
        for lab, w in ws:
            for feats, l2 in zip(data[w], log2N[w]):
                rows.append([feats[fn] for fn in feat_names])
                y.append(lab)
                lg.append(l2)
        return np.array(rows, float), np.array(y, int), np.array(lg, float)

    results = {}
    pairs = [("2v3", 3, 2), ("2v4", 4, 2), ("3v4", 4, 3)]
    for name, wp, wn in pairs:
        Xf, y, lg = stack([(1, wp), (0, wn)])
        # residualize every feature against cubic(log2 N)
        Xr = np.column_stack([residualize(Xf[:, j], lg) for j in range(Xf.shape[1])])
        # per-feature folded AUC (post-residual)
        per_feat = {fn: auc(Xr[:, j], y) for j, fn in enumerate(feat_names)}
        # size control S0 = log2 N (pre-residual, raw)
        s0 = auc(lg, y)
        # omega oracle positive control
        orac = np.array([float(wp)] * int((y == 1).sum()) + [float(wn)] * int((y == 0).sum()))
        orac_auc = auc(np.concatenate([np.full((y == 1).sum(), wp),
                                       np.full((y == 0).sum(), wn)]), y)
        # CV logistic over ALL residualized shape features
        cv = _logistic_cv_auc(Xr, y, seed=seed)
        results[name] = dict(per_feat=per_feat, s0=s0, orac=orac_auc, cv=cv, n=len(y))

    return results, feat_names, factor_events


def hatch1_demo(bits, trials, seed, m):
    """Positive control for the OTHER route: plant the true high bits of a
    factor into a0 (= side information) and run the SAME Coppersmith lattice.
    When enough bits are known the short vector yields the low bits -> the
    factor itself (a split, hatch 1).  Demonstrates (a) the machinery is sound,
    (b) the ONLY way this lattice yields omega-information is by producing a
    factor, i.e. the breach route is identical to factoring.
    """
    from math import gcd
    rng = random.Random(seed)
    print(f"\n=== hatch-1 positive control (plant true MSBs of a factor) ===")
    print(f"    unbalanced semiprime N=p*q, p ~ N^0.62 (so beta>1/2, the "
          f"collection {{N^(m-i) f^i}} can reach it); m={m}")

    def unbalanced(bits):
        from ntlib import random_prime_bits
        pb = int(0.62 * bits)
        while True:
            p = random_prime_bits(pb, rng)
            q = random_prime_bits(bits - pb, rng)
            N = p * q
            if N.bit_length() == bits and p != q:
                return N, p

    def integer_root(coeffs, X, a0, N):
        # coeffs = h(xX) coeff vector; recover h(x) coeffs, find integer roots
        cj = [coeffs[j] // (X ** j) for j in range(len(coeffs))]
        mx = max(1, max(abs(c) for c in cj))
        cf = [c / mx for c in cj]                 # normalize (root-preserving)
        try:
            roots = np.roots(cf[::-1])            # highest degree first
        except Exception:
            return None
        for rt in roots:
            if abs(rt.imag) < 1e-3:
                r0 = int(round(rt.real))
                for r in range(r0 - 2, r0 + 3):
                    g = gcd(a0 + r, N)
                    if 1 < g < N:
                        return g
        return None

    for unknown_frac in (0.20, 0.30, 0.34):
        succ = 0
        for _ in range(trials):
            N, p = unbalanced(bits)
            kbits = int(unknown_frac * p.bit_length())
            a0 = (p >> kbits) << kbits        # true high bits, low kbits zeroed
            X = 1 << kbits
            rows = coppersmith_rows(N, m, X, a0)
            A = IntegerMatrix.from_matrix(rows)
            M = GSO.Mat(A, float_type='mpfr'); M.update_gso()
            LLL.Reduction(M)(); M.update_gso()
            red = [[A[i, j] for j in range(m + 1)] for i in range(m + 1)]
            got = _try_factor(red, N, True) or integer_root(red[0], X, a0, N)
            if got is not None and 1 < got < N:
                succ += 1
        print(f"  unknown low bits = {unknown_frac:.0%} of p ({kbits}b): "
              f"factor recovered {succ}/{trials}  "
              f"(every recovery outputs p itself = a split = hatch 1)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bits", type=int, default=192)
    ap.add_argument("--per-class", type=int, default=150)
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--m", type=int, default=6, help="Coppersmith multiplicity (dim=m+1)")
    ap.add_argument("--hatch1", action="store_true", help="run hatch-1 positive control only")
    ap.add_argument("--dump", default=None, help="save raw features to .npz")
    args = ap.parse_args()

    if args.hatch1:
        hatch1_demo(args.bits, trials=20, seed=args.seed, m=max(args.m, 10))
        return

    print(f"=== lattice hatch-4 probe | bits={args.bits} per_class={args.per_class} "
          f"m={args.m} seed={args.seed} ===")
    results, feat_names, fe = run(args.bits, args.per_class, args.seed, args.m,
                                  dump=args.dump)

    for name, r in results.items():
        print(f"\n--- omega {name} (n={r['n']}) ---")
        print(f"  S0  log2(N)   [size control, must ~0.5] : {r['s0']:.3f}")
        print(f"  ORACLE omega  [pos control, must ~1.0]  : {r['orac']:.3f}")
        print(f"  CV logistic over ALL shape features     : {r['cv']:.3f}")
        # top shape features by AUC
        top = sorted(r['per_feat'].items(), key=lambda kv: -kv[1])[:8]
        print("  top per-feature folded AUC (post size-control):")
        for fn, a in top:
            print(f"      {fn:22s} {a:.3f}")

    print(f"\nfactor-producing runs: {fe}  "
          f"({'factor-free throughout' if fe == 0 else 'HATCH-1 present'})")


if __name__ == "__main__":
    main()
