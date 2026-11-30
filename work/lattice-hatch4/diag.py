"""Diagnose the in-sample CV-AUC inflation: real omega-signal (breach) or
aggregated magnitude/congruence leak + overfitting?

Tests:
 1. Localize by lattice (L1a Coppersmith-isqrt, L1b Coppersmith-fixed =
    pure-magnitude NEGATIVE control, L2 Schnorr), at magnitude-control degree 1/3/5.
 2. Out-of-sample TRANSFER: fit separator on one sample, test on an independent
    seed / size.  Real signal transfers; overfit/leak collapses to ~0.5.
"""
import glob
import numpy as np
from lattice_probe import auc, _logistic_cv_auc

PAIRS = [("2v3", 3, 2), ("2v4", 4, 2), ("3v4", 4, 3)]


def load(path):
    d = np.load(path, allow_pickle=True)
    return d["X"], d["y"], d["log2N"], [str(s) for s in d["feat_names"]]


def resid_poly(col, lg, deg):
    V = np.vander(lg, deg + 1)
    coef, *_ = np.linalg.lstsq(V, col, rcond=None)
    return col - V @ coef


def residualize_block(X, lg, deg):
    return np.column_stack([resid_poly(X[:, j], lg, deg) for j in range(X.shape[1])])


def subset(feat_names, prefix):
    return [j for j, fn in enumerate(feat_names) if fn.startswith(prefix)]


def pair_mask(y, wp, wn):
    m = (y == wp) | (y == wn)
    return m, (y[m] == wp).astype(int)


def train_test_transfer(Xtr, ytr, Xte, yte, lgtr, lgte, deg=3, l2=1.0):
    def coef_fit(col, lg):
        V = np.vander(lg, deg + 1)
        c, *_ = np.linalg.lstsq(V, col, rcond=None)
        return c
    coefs = [coef_fit(Xtr[:, j], lgtr) for j in range(Xtr.shape[1])]

    def apply_resid(X, lg):
        V = np.vander(lg, deg + 1)
        return np.column_stack([X[:, j] - V @ coefs[j] for j in range(X.shape[1])])
    Rtr = apply_resid(Xtr, lgtr)
    Rte = apply_resid(Xte, lgte)
    mu = Rtr.mean(0)
    sd = Rtr.std(0) + 1e-9
    Rtr = (Rtr - mu) / sd
    Rte = (Rte - mu) / sd
    Rtr = np.hstack([Rtr, np.ones((len(Rtr), 1))])
    Rte = np.hstack([Rte, np.ones((len(Rte), 1))])
    w = np.zeros(Rtr.shape[1])
    for _ in range(600):
        p = 1 / (1 + np.exp(-(Rtr @ w)))
        g = Rtr.T @ (p - ytr) / len(ytr)
        g[:-1] += l2 * w[:-1] / len(ytr)
        w -= 0.3 * g
    return auc(Rte @ w, yte)


def _main():
    src = sorted(glob.glob("d192*.npz"))[0]
    print("=" * 78)
    print(f"DIAGNOSTIC 1 - localize in-sample CV-AUC by lattice & control degree ({src})")
    print("  L1b(Coppersmith fixed-a0) is a pure-magnitude NEGATIVE control: an")
    print("  honest method must read it ~0.5.  real-arith null band = 0.536-0.555.")
    print("=" * 78)
    X, y, lg, fn = load(src)
    blocks = {"ALL": list(range(len(fn))),
              "L1a(Coppersmith isqrt)": subset(fn, "L1a"),
              "L1b(Coppersmith fixed*)": subset(fn, "L1b"),
              "L2(Schnorr prime-log)": subset(fn, "L2")}
    for name, wp, wn in PAIRS:
        m, yy = pair_mask(y, wp, wn)
        print(f"\n  omega {name}:")
        for bname, cols in blocks.items():
            Xb = X[np.ix_(m, cols)]
            lgb = lg[m]
            row = [_logistic_cv_auc(residualize_block(Xb, lgb, d), yy, seed=1)
                   for d in (1, 3, 5)]
            print(f"    {bname:26s}  CV-AUC deg1={row[0]:.3f} deg3={row[1]:.3f} deg5={row[2]:.3f}")

    print("\n" + "=" * 78)
    print("DIAGNOSTIC 2 - out-of-sample TRANSFER (mean +/- SE over ordered pairs)")
    print("  fit on one independent sample, score another.  0.5 = no signal.")
    print("=" * 78)
    S192 = [load(p) for p in sorted(glob.glob("d192*.npz"))]
    S240 = [load(p) for p in sorted(glob.glob("d240*.npz"))]
    print(f"  (192-bit independent samples: {len(S192)}; 240-bit: {len(S240)})")

    def stats(train_sets, test_sets, wp, wn, same):
        vals = []
        for i, (Xa, ya, lga, _) in enumerate(train_sets):
            for j, (Xb, yb, lgb, _) in enumerate(test_sets):
                if same and i == j:
                    continue
                ma, yaa = pair_mask(ya, wp, wn)
                mb, ybb = pair_mask(yb, wp, wn)
                vals.append(train_test_transfer(Xa[ma], yaa, Xb[mb], ybb,
                                                lga[ma], lgb[mb]))
        v = np.array(vals)
        return v.mean(), (v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else 0.0), len(v)

    for name, wp, wn in PAIRS:
        m1 = stats(S192, S192, wp, wn, True)
        m2 = stats(S240, S240, wp, wn, True)
        m3 = stats(S192, S240, wp, wn, False)
        print(f"\n  omega {name}:")
        print(f"    within 192 (n={m1[2]}):  {m1[0]:.3f} +/- {m1[1]:.3f}")
        print(f"    within 240 (n={m2[2]}):  {m2[0]:.3f} +/- {m2[1]:.3f}")
        print(f"    192 -> 240 (n={m3[2]}):  {m3[0]:.3f} +/- {m3[1]:.3f}")


if __name__ == "__main__":
    _main()
