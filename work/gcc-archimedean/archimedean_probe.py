#!/usr/bin/env python3
"""
Verification probe for work/gcc-archimedean.md.

Target: the LAST open coordinate of the Generic Coprimality Conjecture
(gcc.md §7 open #1, unified-barrier.md OCC): the ARCHIMEDEAN coordinate.
Does the large-prime omega-transcript  w_f(N) = #{ r > Y prime : r | f(N) }
leak the BALANCE of the split N = pq -- i.e. b(N) = |log p - log q|, how far the
smaller factor sits below sqrt(N) -- once the modular coordinate and the SIZE of
N (log N, the frobenius size-leak control) are both held fixed?

b(N) is the honest Archimedean coordinate: it is a symmetric function of the
unordered pair {p,q}, hence a genuine function of the integer N (unlike sign(p-q),
which leaves N unchanged and is trivially invisible). It is the one coordinate of
the factorization NOT recoverable from the residues {N mod r}.

Theory (gcc-archimedean.md). By gcc.md Lemma 1.2, w_f(N) is a function of the
residues {N mod r}. Split at the Bombieri-Vinogradov cutoff z = N^{1/4} (= sqrt
of the prime size T=sqrt(N), the BV modulus boundary for primes in [T/2,T]):
    w_f = w_mid + w_big,  w_mid=#{Y<r<=z:r|f(N)},  w_big=#{r>z:r|f(N)}.
  * w_mid (~loglog N mass): each {r|f(N)}={pq=rho mod r} factors through the
    marginals p mod r, q mod r, equidistributed over any LONG sub-band by BV on
    average over r<=N^{1/4-eps}. => E[w_mid | b(N)] constant up to o(1):
    MEAN-blind, UNCONDITIONAL (modulo BV for primes).
  * w_big is DETERMINISTICALLY bounded: any integer <= C N^d has <=
    log(C N^d)/log(N^{1/4}) -> 4d distinct prime factors above N^{1/4}; for the
    degree-1 queries here (d=1) that is w_big <= 4 ALWAYS. These are the only
    factors that could see the Archimedean coordinate; each is a single modular
    event {N = rho mod r} rendered balance-blind by GRH.

CONFOUND CONTROL. b(N) is weakly entangled with log N over a raw sample, and
log N drives the Erdős–Kac mean of w via loglog f(N). We therefore (i) pin log N
to a thin window and/or (ii) residualize w and b on [1, logN, logN^2] (partial
correlation). The pure Archimedean signal is what survives.

Predictions:
  (A) DETERMINISTIC  w_big <= 4 for every sample.
  (B) partial corr(w_f, b(N) | log N) ~ 0, for w_full, w_mid, w_big;
      the raw correlation is explained by log N.
  (C) Mode C (decisive): balanced vs unbalanced N of the SAME size whose special
      prime has IDENTICAL small residues. AUC("balanced or not") ~ 0.5 at every
      size gap.
Positive control: synthetic = b(N)+noise must separate (pipeline fires).

Requires: sympy, numpy.  Runtime ~1-3 min.
Reproduce:  python3 work/gcc-archimedean/archimedean_probe.py [n_samples]
"""
import sys, random
from math import gcd, log
import numpy as np
from sympy import factorint, nextprime, isprime

random.seed(2024)
np.random.seed(2024)

Y = 100


def rand_prime(lo, hi):
    lo = max(lo, 3)
    while True:
        c = random.randint(int(lo), int(hi)) | 1
        p = nextprime(c)
        if p <= hi:
            return p


def split_omega(M, N):
    """(w_mid, w_big) split at z = N**0.25 (BV modulus boundary)."""
    if M == 0:
        return 0, 0
    z = N ** 0.25
    f = factorint(abs(M))
    mid = sum(1 for r in f if Y < r <= z)
    big = sum(1 for r in f if r > z)
    return mid, big


QUERIES = [lambda N: N + 2, lambda N: N - 2, lambda N: 2 * N + 1,
           lambda N: 3 * N + 2, lambda N: N + 8]
QNAMES = ["N+2", "N-2", "2N+1", "3N+2", "N+8"]


def auc(scores, y):
    scores = np.asarray(scores, float); y = np.asarray(y, int)
    order = np.argsort(scores)
    ranks = np.empty(len(order), float); ranks[order] = np.arange(1, len(scores) + 1)
    n1 = int(y.sum()); n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return 0.5
    return (ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def residualize(v, X):
    """Return residual of v after least-squares regression on columns of X."""
    v = np.asarray(v, float)
    beta, *_ = np.linalg.lstsq(X, v, rcond=None)
    return v - X @ beta


def experiment_band(n_samples=6000, bits=16):
    lo, hi = 1 << bits, 1 << (bits + 1)
    rows = []
    tries = 0
    while len(rows) < n_samples and tries < 60 * n_samples:
        tries += 1
        p = rand_prime(lo, hi); q = rand_prime(lo, hi)
        if p == q:
            continue
        N = p * q
        mids, bigs = [], []; ok = True
        for f in QUERIES:
            Mv = f(N)
            if gcd(Mv, N) != 1:
                ok = False; break
            m, b = split_omega(Mv, N); mids.append(m); bigs.append(b)
        if ok:
            rows.append((p, q, N, mids, bigs))
    ps = np.array([r[0] for r in rows], float)
    qs = np.array([r[1] for r in rows], float)
    Ns = [r[2] for r in rows]
    MID = np.array([r[3] for r in rows]); BIG = np.array([r[4] for r in rows])
    FULL = MID + BIG
    n = len(rows)
    logN = np.array([log(x) for x in Ns])
    b = np.abs(np.log(ps) - np.log(qs))   # Archimedean balance coordinate

    print(f"\n=== Archimedean-blindness probe: {n} semiprimes, p,q ~ 2^{bits} ===")
    print(f"    cut z=N^(1/4)~{int(Ns[0]**0.25)};  Y={Y};  b(N)=|log p-log q|\n")

    print(f"  (A) deterministic bound  w_big <= 4 (=4d, d=1):")
    print(f"      max w_big over {n}x5 queries = {BIG.max()}  "
          f"({'PASS' if BIG.max() <= 4 else 'FAIL'})")
    print(f"      mean w_mid={MID.mean():.3f} (holds loglog mass)  "
          f"mean w_big={BIG.mean():.3f}")

    # design matrix for residualizing against log N (size-of-N control)
    X = np.column_stack([np.ones(n), logN, logN ** 2])
    b_res = residualize(b, X)

    def report(part, name):
        s = part.sum(1).astype(float)
        raw = np.corrcoef(s, b)[0, 1]
        s_res = residualize(s, X)
        par = np.corrcoef(s_res, b_res)[0, 1]
        # AUC on residualized score vs residualized-balance median split
        lab = (b_res > np.median(b_res)).astype(int)
        return raw, par, auc(s_res, lab)

    print("\n  (B) correlation of sum w_f with balance b(N):   (n={})".format(n))
    print(f"      {'part':7s} {'raw r':>8s} {'partial r|logN':>15s} {'AUC(resid)':>11s}")
    for part, nm in [(FULL, "w_full"), (MID, "w_mid"), (BIG, "w_big")]:
        raw, par, a = report(part, nm)
        print(f"      {nm:7s} {raw:+8.4f} {par:+15.4f} {a:11.3f}")
    print(f"      (partial r ~ 0 and AUC ~ 0.5 = Archimedean-blind;"
          f" SE(r)~{1/np.sqrt(n):.3f})")

    # positive control
    synth = (b - b.mean()) / b.std() + np.random.normal(0, 0.3, n)
    synth_res = residualize(synth, X)
    lab = (b_res > np.median(b_res)).astype(int)
    print(f"\n  positive control: AUC(resid synthetic b) = {auc(synth_res, lab):.3f}"
          f"  (>> 0.5 -- detector fires)")

    # thin-window check: log N pinned, regress sum w on b
    lo_q, hi_q = np.quantile(logN, 0.45), np.quantile(logN, 0.55)
    win = (logN >= lo_q) & (logN <= hi_q)
    bw = b[win]; wf = FULL.sum(1)[win].astype(float)
    bw = (bw - bw.mean()) / bw.std()
    slope = np.polyfit(bw, wf, 1)[0]; rr = np.corrcoef(bw, wf)[0, 1]
    print(f"\n  thin log N window (n={win.sum()}): regress sum w_f on standardized b:")
    print(f"      slope={slope:+.4f}/SD   r={rr:+.4f}  (blind ~0; SE~{1/np.sqrt(win.sum()):.3f})")


def experiment_modeC(n_per=2500, bits=16, gaps=(4, 16, 64)):
    """Balanced vs unbalanced N of the SAME size, special prime residue-matched.
    Pb ~ T balanced; Pu ~ T/G unbalanced, Pb == Pu (mod Msmooth). Each partner is
    centered at N_target/P (N_target = T^2 fixed) so BOTH classes have E[log N] =
    log N_target exactly. Only the Archimedean coordinate (balance) differs."""
    Msm = 2 * 3 * 5 * 7 * 11   # match residues mod every prime up to 11 (2310)
    T = 1 << bits
    N_target = T * T
    print(f"\n=== Mode C (decisive): balanced vs unbalanced, residue-matched mod {Msm} ===")
    for G in gaps:
        Pu = rand_prime(T / G / 1.25, T / G * 1.25)  # small (unbalanced) prime
        r0 = Pu % Msm
        # balanced prime Pb ~ T with Pb == Pu (mod Msm)
        Pb = None
        cands = list(range(int(T / 1.25), int(T * 1.25)))
        random.shuffle(cands)
        for cand in cands:
            if cand % Msm == r0 and cand != Pu and isprime(cand):
                Pb = cand; break
        if Pb is None:
            print(f"    G={G}: no matched balanced prime; skip"); continue
        c_bal = N_target // Pb       # partner center for balanced class
        c_unbal = N_target // Pu     # partner center for unbalanced class
        rows = []
        while len(rows) < 2 * n_per:
            bal = random.randint(0, 1)
            if bal:  # unbalanced
                P = Pu; q = rand_prime(c_unbal / 1.25, c_unbal * 1.25)
            else:    # balanced
                P = Pb; q = rand_prime(c_bal / 1.25, c_bal * 1.25)
            if q in (Pu, Pb):
                continue
            N = P * q
            ws = []; ok = True
            for f in QUERIES:
                Mv = f(N)
                if gcd(Mv, N) != 1:
                    ok = False; break
                m, bg = split_omega(Mv, N); ws.append(m + bg)
            if ok:
                rows.append((bal, ws, log(N)))
        y = np.array([r[0] for r in rows]); W = np.array([r[1] for r in rows])
        logN = np.array([r[2] for r in rows])
        X = np.column_stack([np.ones(len(rows)), logN])
        s_res = residualize(W.sum(1).astype(float), X)
        bbal = abs(log(Pb) - log(c_bal)); bunb = abs(log(Pu) - log(c_unbal))
        print(f"    G={G}: Pu={Pu}(~T/{G}) Pb={Pb}(~T) matched mod {Msm}; "
              f"<logN> bal={logN[y==0].mean():.3f} unbal={logN[y==1].mean():.3f} "
              f"(b: {bbal:.2f} vs {bunb:.2f})")
        print(f"      AUC(sum w_f) raw={auc(W.sum(1), y):.3f} resid={auc(s_res, y):.3f}"
              f"   (null 0.5 +/- {0.5/np.sqrt(len(rows)):.3f})")


if __name__ == "__main__":
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    experiment_band(n_samples=ns)
    experiment_modeC(n_per=min(ns // 2, 2500))
    print("\nDone.")
