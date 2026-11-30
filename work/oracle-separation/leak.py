#!/usr/bin/env python3
"""
Empirical probe for work/oracle-separation.md (Open Question 1, hardness.md).

Question: does the TRANSCRIPT of a bare omega-oracle on integers *derived from N*
(N +- k, small algebraic combinations) leak the hidden prime p of a semiprime N = p*q?

If a poly-time factoring reduction using an omega-oracle existed by these natural
queries, the vector [ omega(Q_i(N)) ] would have to carry recoverable information
about p. We measure, over a fixed-size window of random semiprimes, how well these
features predict structural bits of p (p mod 3, p mod 4, low bit), via single-feature
AUC and a cross-validated logistic combination. Controls:
  NEGATIVE: omega of a fresh, N-independent random integer of the same size -> AUC ~ 0.5.
  POSITIVE (Mode A): a synthetic feature (p mod 97 + noise) that *cheats* by peeking at p,
    included only to confirm the AUC pipeline fires when a real signal is present.
Mode B is the decisive test: fix two planted primes P0, P1 and ask whether the transcript
can tell which one divides N (= the factoring-relevant discrimination).
frobenius.md caveat: N-size must be held fixed or it leaks; we fix a narrow band (pbits).
Usage:  python3 leak.py A 3500 23     python3 leak.py B 3000 22
"""
import sys, random
import numpy as np
from sympy import factorint, nextprime

def omega(n):
    return len(factorint(n)) if n > 1 else 0

def Omega(n):
    return sum(factorint(n).values()) if n > 1 else 0

def random_prime_in(lo, hi, rng):
    # uniform-ish prime in [lo,hi]
    p = nextprime(rng.randrange(lo, hi))
    while p > hi:
        p = nextprime(lo + rng.randrange(0, hi-lo)//2)
    return p

def auc(scores, labels):
    # labels in {0,1}; AUC via rank statistic (Mann-Whitney)
    scores = np.asarray(scores, float); labels = np.asarray(labels, int)
    order = np.argsort(scores, kind="mergesort")
    ranks = np.empty(len(scores)); ranks[order] = np.arange(1, len(scores)+1)
    # average ties
    s = scores[order]
    i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and s[j+1] == s[i]:
            j += 1
        if j > i:
            ranks[order[i:j+1]] = (i+1 + j+1)/2.0
        i = j+1
    n1 = labels.sum(); n0 = len(labels)-n1
    if n1 == 0 or n0 == 0:
        return 0.5
    r1 = ranks[labels == 1].sum()
    a = (r1 - n1*(n1+1)/2.0) / (n1*n0)
    return max(a, 1-a)  # symmetric: feature predictive either direction

def cv_logit_auc(X, y, folds=5, seed=0):
    # tiny ridge-logistic via numpy, cross-validated AUC. Standardize.
    X = np.asarray(X, float); y = np.asarray(y, int)
    n, d = X.shape
    mu = X.mean(0); sd = X.std(0); sd[sd == 0] = 1
    Xs = (X-mu)/sd
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    aucs = []
    for f in range(folds):
        te = idx[f::folds]; tr = np.setdiff1d(idx, te)
        w = np.zeros(d); b = 0.0; lr = 0.1; lam = 1.0
        for _ in range(400):
            z = Xs[tr]@w + b; pr = 1/(1+np.exp(-z)); g = pr - y[tr]
            w -= lr*(Xs[tr].T@g/len(tr) + lam*w/len(tr)); b -= lr*g.mean()
        s = Xs[te]@w + b
        if len(np.unique(y[te])) == 2:
            aucs.append(auc(s, y[te]))
    return float(np.mean(aucs)) if aucs else 0.5

def feats(N, rng):
    ks = list(range(1, 13))
    f = []
    for k in ks:
        f.append(omega(N+k)); f.append(omega(abs(N-k)))
    f.append(omega(2*N+1)); f.append(omega(2*N-1))
    f.append(Omega(N+1)); f.append(Omega(N-1))
    f.append(omega(N*N-1))   # = omega((N-1)(N+1))
    # NEGATIVE control: omega of an N-independent fresh random number of same size
    f.append(omega(rng.randrange(N, 2*N)))
    return f

def feat_names():
    ks = list(range(1, 13)); names = []
    for k in ks: names += [f"w(N+{k})", f"w(N-{k})"]
    names += ["w(2N+1)","w(2N-1)","O(N+1)","O(N-1)","w(N^2-1)","NEG_rand"]
    return names

def build_random_p(nsamp, pbits, seed):
    """Mode A: N = p*q, p,q random primes of pbits bits (p = smaller)."""
    rng = random.Random(seed)
    lo, hi = 1 << (pbits-1), 1 << pbits
    N_list, p_list, seen = [], [], set()
    while len(N_list) < nsamp:
        p = random_prime_in(lo, hi, rng); q = random_prime_in(lo, hi, rng)
        if p == q: continue
        if p > q: p, q = q, p
        N = p*q
        if N in seen: continue
        seen.add(N); N_list.append(N); p_list.append(p)
    X = np.array([feats(N, rng) for N in N_list], float)
    ps = np.array(p_list)
    # synthetic POSITIVE control proving the detector fires on real signal:
    # a feature that *cheats* by peeking at (p mod 97) + heavy noise.
    cheat = (ps % 97) + rng_normal(len(ps), 12.0, seed+1)
    X = np.column_stack([X, cheat])
    return feat_names()+["POS_cheat(p%97+noise)"], X, np.array(N_list), ps

def build_two_planted(nsamp, pbits, seed):
    """Mode B (decisive): fix two equal-size primes P0,P1; N = P_b * q, q random.
    Target = b. Can the omega-transcript tell WHICH planted prime divides N?"""
    rng = random.Random(seed)
    lo, hi = 1 << (pbits-1), 1 << pbits
    P0 = random_prime_in(lo, hi, rng); P1 = random_prime_in(lo, hi, rng)
    while P1 == P0: P1 = random_prime_in(lo, hi, rng)
    N_list, b_list, seen = [], [], set()
    while len(N_list) < nsamp:
        b = rng.randrange(2); P = P0 if b == 0 else P1
        q = random_prime_in(lo, hi, rng)
        if q == P: continue
        N = P*q
        if N in seen: continue
        seen.add(N); N_list.append(N); b_list.append(b)
    X = np.array([feats(N, rng) for N in N_list], float)
    return feat_names(), X, np.array(N_list), np.array(b_list), (P0, P1)

def rng_normal(n, scale, seed):
    return np.random.default_rng(seed).normal(0, scale, n)

def report(names, X, y, tname, pos_idx=None, neg_name="NEG_rand"):
    import math
    base = y.mean()
    leak = [j for j in range(len(names)) if j != pos_idx]
    singles = sorted(((auc(X[:,j], y), names[j]) for j in leak), reverse=True)
    combo = cv_logit_auc(X[:, leak], y)
    negauc = auc(X[:, names.index(neg_name)], y)
    nmin = min(int(y.sum()), len(y)-int(y.sum()))
    sd = math.sqrt(1.0/(12*max(nmin,1)))
    print(f"\n[{tname}]  prevalence={base:.3f}  (null AUC sd~{sd:.4f}, "
          f"E[max|AUC-.5|] over {len(leak)} feats ~{sd*2.5:.4f})")
    print(f"   best single leak-feature AUC = {singles[0][0]:.4f}  ({singles[0][1]})")
    print(f"   combined (CV logit)          AUC = {combo:.4f}")
    print(f"   NEG control (fresh rand)     AUC = {negauc:.4f}")
    if pos_idx is not None:
        print(f"   POS control (synthetic leak) AUC = {auc(X[:,pos_idx], y):.4f}  "
              f"<- detector fires when signal is truly present")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "A"
    nsamp = int(sys.argv[2]) if len(sys.argv) > 2 else 3500
    pbits = int(sys.argv[3]) if len(sys.argv) > 3 else 23
    if mode == "A":
        names, X, Ns, ps = build_random_p(nsamp, pbits, seed=12345)
        print(f"# MODE A: predict structural bits of hidden p from omega-transcript")
        print(f"# samples={len(Ns)}  p,q ~ {pbits} bits  N ~ {2*pbits} bits  feats={len(names)}")
        pos_idx = names.index("POS_cheat(p%97+noise)")
        report(names, X, ((ps % 3) == 1).astype(int), "p mod 3 == 1", pos_idx)
        report(names, X, ((ps % 4) == 1).astype(int), "p mod 4 == 1", pos_idx)
        report(names, X, ((ps >> 1) & 1).astype(int), "bit1(p)", pos_idx)
        report(names, X, (ps > np.median(ps)).astype(int), "p in upper half of band", pos_idx)
    elif mode == "B":
        names, X, Ns, b, (P0, P1) = build_two_planted(nsamp, pbits, seed=777)
        print(f"# MODE B (decisive): which planted prime divides N? P0={P0} P1={P1}")
        print(f"# samples={len(Ns)}  primes ~ {pbits} bits  N ~ {2*pbits} bits  feats={len(names)}")
        report(names, X, b, "transcript predicts b (which prime | N)")

if __name__ == "__main__":
    main()
