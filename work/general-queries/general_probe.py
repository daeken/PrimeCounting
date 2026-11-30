#!/usr/bin/env python3
"""
Empirical probe for work/general-queries.md.

Extends work/oracle-separation/leak.py from POLYNOMIAL queries f(N) to the
GENERAL-INTEGER query families an omega-oracle adversary could issue: queries
built from N by poly-size circuits using floor-division, N mod a, integer sqrt,
digit / bit operations (XOR, truncation), and irrational scaling.

Question (same as leak.py, wider query class): does the TRANSCRIPT
  [ omega(Q_i(N)) ],  Q_i a non-polynomial circuit of N,
leak the factorisation of a semiprime N = p*q?

If a poly-time factoring reduction using an omega-oracle existed via these
non-polynomial queries (the case left OPEN by SYNTHESIS.md 6.1 / the
referee addendum, which proved blindness only for polynomial queries), the
feature vector would carry recoverable information about the hidden prime.

Methodology mirrors leak.py EXACTLY (frobenius.md size-leak control is
mandatory): fixed N-size band, single-feature AUC + 5-fold CV logistic combo,
|AUC-.5| read against E[max|AUC-.5|] over #features nulls.
Controls:
  NEGATIVE: omega of a fresh, N-independent random integer of same size -> ~0.5.
  POSITIVE (Mode A): a synthetic feature cheating on (p mod 97)+noise, to prove
    the detector fires on a genuine signal.
Mode B is decisive: two planted primes P0,P1; N=P_b*q; predict b (which | N).

Usage:  python3 general_probe.py A 3000 23
        python3 general_probe.py B 3000 22
"""
import sys, random, math
import numpy as np
from sympy import factorint, nextprime

def omega(n):
    n = abs(int(n))
    return len(factorint(n)) if n > 1 else 0

def isqrt(n):
    return math.isqrt(int(n))

def random_prime_in(lo, hi, rng):
    p = nextprime(rng.randrange(lo, hi))
    while p > hi:
        p = nextprime(lo + rng.randrange(0, hi-lo)//2)
    return p

def auc(scores, labels):
    scores = np.asarray(scores, float); labels = np.asarray(labels, int)
    order = np.argsort(scores, kind="mergesort")
    ranks = np.empty(len(scores)); ranks[order] = np.arange(1, len(scores)+1)
    s = scores[order]; i = 0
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
    return max(a, 1-a)

def cv_logit_auc(X, y, folds=5, seed=0):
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

# ---------- the general (non-polynomial) query features ----------
def feats(N, rng):
    N = int(N)
    f = []
    # (1) FLOOR-QUOTIENT family: omega( floor(N/a) + k )
    for a in [2,3,5,7,11,13,17,19,23]:
        f.append(omega(N//a))
    for a in [2,3,5]:
        for k in [1,2,3]:
            f.append(omega(N//a + k))
    # (2) INTEGER-SQRT / Fermat-shadow family
    m = isqrt(N)
    for k in range(-3, 4):
        f.append(omega(m + k))
    c = m + 1
    f.append(omega(c*c - N))            # Fermat residue a^2 - N (>0)
    f.append(omega((c+1)*(c+1) - N))
    f.append(omega(isqrt(2*N)))
    f.append(omega(isqrt(3*N)))
    f.append(omega(isqrt(2*N) + 1))
    # (3) DIGIT / BIT family
    nb = N.bit_length()
    f.append(omega(N ^ 1))              # flip low bit
    f.append(omega(N ^ 0b1010))         # flip some low bits
    f.append(omega(N ^ (1 << (nb//2)))) # flip a mid bit
    f.append(omega(N - (N % 256)))      # clear low 8 bits = 256*floor(N/256)
    f.append(omega(N - (N % 1024)))
    # decimal digit reversal (a genuinely non-arithmetic scramble)
    f.append(omega(int(str(N)[::-1])))
    # (4) IRRATIONAL-SCALE (Beatty) family: floor(alpha * N)
    PHI = (1 + 5 ** 0.5) / 2
    f.append(omega(int((N * 7071067811865475) // 10000000000000000)))  # ~ floor(N/sqrt2)
    f.append(omega((N * 2236067977499790) // 1000000000000000))        # ~ floor(sqrt5 * N)
    f.append(omega((N * 16180339887498949) // 10000000000000000))      # ~ floor(phi * N)
    # NEGATIVE control: omega of an N-independent fresh random number of same size
    f.append(omega(rng.randrange(N, 2*N)))
    return f

def feat_names():
    names = []
    for a in [2,3,5,7,11,13,17,19,23]:
        names.append(f"w(floor(N/{a}))")
    for a in [2,3,5]:
        for k in [1,2,3]:
            names.append(f"w(floor(N/{a})+{k})")
    for k in range(-3, 4):
        names.append(f"w(isqrt(N){k:+d})")
    names += ["w(ceil^2-N)","w((ceil+1)^2-N)","w(isqrt(2N))","w(isqrt(3N))","w(isqrt(2N)+1)"]
    names += ["w(N^1)","w(N^0b1010)","w(N^midbit)","w(N&~255)","w(N&~1023)","w(revdigits)"]
    names += ["w(floor(N/sqrt2))","w(floor(sqrt5 N))","w(floor(phi N))"]
    names += ["NEG_rand"]
    return names

def rng_normal(n, scale, seed):
    return np.random.default_rng(seed).normal(0, scale, n)

def build_random_p(nsamp, pbits, seed):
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
    cheat = (ps % 97) + rng_normal(len(ps), 12.0, seed+1)
    names = feat_names() + ["POS_cheat(p%97+noise)"]
    X = np.column_stack([X, cheat])
    return names, X, np.array(N_list), ps

def build_two_planted(nsamp, pbits, seed):
    # SIZE CONTROL (frobenius.md doctrine applied to the planted primes themselves):
    # P0, P1 must be size-matched or magnitude-sensitive features (floor/isqrt) separate b
    # via log N alone -- the Archimedean coordinate, NOT a factorisation signal. We take two
    # NEAR-ADJACENT primes (|log P0 - log P1| ~ 1e-5), so N = P_b*q has (essentially) the
    # same magnitude for b=0,1 and only a genuine factor signal can survive.
    rng = random.Random(seed)
    lo, hi = 1 << (pbits-1), 1 << pbits
    base = random_prime_in(lo, hi, rng)
    P0 = base
    P1 = int(nextprime(base))
    while P1 >= hi:
        base = random_prime_in(lo, (lo+hi)//2, rng); P0 = base; P1 = int(nextprime(base))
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

def report(names, X, y, tname, pos_idx=None, neg_name="NEG_rand"):
    base = y.mean()
    leak = [j for j in range(len(names)) if j != pos_idx]
    singles = sorted(((auc(X[:,j], y), names[j]) for j in leak), reverse=True)
    combo = cv_logit_auc(X[:, leak], y)
    negauc = auc(X[:, names.index(neg_name)], y)
    nmin = min(int(y.sum()), len(y)-int(y.sum()))
    sd = math.sqrt(1.0/(12*max(nmin,1)))
    print(f"\n[{tname}]  prevalence={base:.3f}  (null AUC sd~{sd:.4f}, "
          f"E[max|AUC-.5|] over {len(leak)} feats ~{sd*2.7:.4f})")
    print(f"   best single leak-feature AUC = {singles[0][0]:.4f}  ({singles[0][1]})")
    print(f"   2nd / 3rd best               = {singles[1][0]:.4f} ({singles[1][1]}),"
          f" {singles[2][0]:.4f} ({singles[2][1]})")
    print(f"   combined (CV logit, {len(leak)} feats) AUC = {combo:.4f}")
    print(f"   NEG control (fresh rand)     AUC = {negauc:.4f}")
    if pos_idx is not None:
        print(f"   POS control (synthetic leak) AUC = {auc(X[:,pos_idx], y):.4f}  "
              f"<- detector fires when signal truly present")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "B"
    nsamp = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    pbits = int(sys.argv[3]) if len(sys.argv) > 3 else 22
    if mode == "A":
        names, X, Ns, ps = build_random_p(nsamp, pbits, seed=12345)
        print(f"# MODE A: predict structural bits of hidden p from GENERAL-query transcript")
        print(f"# samples={len(Ns)}  p,q ~ {pbits} bits  N ~ {2*pbits} bits  feats={len(names)}")
        pos_idx = names.index("POS_cheat(p%97+noise)")
        report(names, X, ((ps % 3) == 1).astype(int), "p mod 3 == 1", pos_idx)
        report(names, X, ((ps % 4) == 1).astype(int), "p mod 4 == 1", pos_idx)
        report(names, X, ((ps >> 1) & 1).astype(int), "bit1(p)", pos_idx)
        report(names, X, (ps > np.median(ps)).astype(int), "p upper half of band", pos_idx)
    elif mode == "B":
        names, X, Ns, b, (P0, P1) = build_two_planted(nsamp, pbits, seed=777)
        print(f"# MODE B (decisive): which planted prime divides N? P0={P0} P1={P1}")
        print(f"# samples={len(Ns)}  primes ~ {pbits} bits  N ~ {2*pbits} bits  feats={len(names)}")
        report(names, X, b, "general-query transcript predicts b (which prime | N)")

if __name__ == "__main__":
    main()
