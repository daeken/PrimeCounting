#!/usr/bin/env python3
"""
Verification probe for work/gcc.md.

Central claim (Modular-Blindness Theorem, gcc.md Thm 1):
    For a fixed polynomial query f coprime to N, the LARGE-prime part of the
    omega-transcript,  w_f(N) := #{ prime r > y : r | f(N) },  carries NO
    information about  p mod m  (for small m) beyond what N itself reveals.
    Equivalently  E[ w_f(N) | p = a mod m ]  is independent of a, and the whole
    conditional law of the transcript given p mod m equals the unconditional law.

Why: each event {r | f(N)} = {N = rho mod r} depends only on N mod r = pq mod r.
For r coprime to m, conditioning on p mod m leaves (p mod r, q mod r) unchanged
in law (CRT / Siegel-Walfisz), so the divisibility event -- and any function of
the family of them, including w_f -- is independent of p mod m.  The primes r<=y
are the EXACT part the simulator computes from N and are excluded from w_f.

This script measures, on directly-factorable N:
  (1) conditional means of w_f by (p mod m) and an ANOVA/permutation p-value
      -> expect NULL (no dependence);
  (2) a decisive "which planted prime divides N" AUC (doc Mode B), when the two
      planted primes are matched on small residues -> expect 0.5;
  (3) the single-giant-factor term (#factors > sqrt(f(N))) -> expect <= 1, the
      one part of w_f outside unconditional Bombieri-Vinogradov control;
  (4) honest NON-modular probes: Archimedean band feature (p in upper/lower half)
      and an adaptive 2-step feature -> reported, not predicted by the theorem.

Positive control (pipeline sanity): a synthetic feature = (p mod 3) + noise,
which MUST separate, confirming the detectors fire on a real signal.

Requires: sympy, numpy.  Runtime ~1-2 min at defaults.
Reproduce:  python3 work/gcc/blindness.py
"""
import sys, random
import numpy as np
from sympy import factorint, nextprime, isprime

random.seed(1234)
np.random.seed(1234)

Y = 100  # "small prime" trial-division bound: r <= Y is the exact simulable part


def rand_prime(lo, hi):
    while True:
        c = random.randint(lo, hi) | 1
        p = nextprime(c)
        if p <= hi:
            return p


def large_omega(M):
    """#distinct prime factors of M that exceed Y (the part a simulator cannot
    get by trial division)."""
    if M == 0:
        return 0, False
    f = factorint(abs(M))
    big = [r for r in f if r > Y]
    sq = abs(M) ** 0.5
    has_giant = any(r > sq for r in big)
    return len(big), has_giant


def anova_pvalue(groups):
    """Permutation test for 'conditional means all equal' (robust, no normality
    assumption). Statistic = between-group variance of the means."""
    labels = np.concatenate([np.full(len(g), i) for i, g in enumerate(groups)])
    vals = np.concatenate(groups).astype(float)

    def stat(lab):
        ms = [vals[lab == i].mean() for i in range(len(groups))]
        return np.var(ms)
    obs = stat(labels)
    cnt = 0
    B = 2000
    for _ in range(B):
        np.random.shuffle(labels)
        if stat(labels) >= obs - 1e-15:
            cnt += 1
    return (cnt + 1) / (B + 1), obs


def auc(scores, y):
    scores = np.asarray(scores, float)
    y = np.asarray(y, int)
    order = np.argsort(scores)
    ranks = np.empty_like(order, float)
    ranks[order] = np.arange(1, len(scores) + 1)
    n1 = y.sum()
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return 0.5
    return (ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


# The fixed polynomial query set (all coprime to N for generic N; degree 1 keeps
# f(N) ~ N directly factorable). f_i(N):
QUERIES = [lambda N: N + 2, lambda N: N - 2, lambda N: 2 * N + 1,
           lambda N: 3 * N + 2, lambda N: N + 8]
QNAMES = ["N+2", "N-2", "2N+1", "3N+2", "N+8"]


def experiment_blindness(n_samples=8000, bits=13):
    lo, hi = 1 << bits, 1 << (bits + 1)
    rows = []  # (p, q, N, [w_f...], giant_count, synth)
    tries = 0
    while len(rows) < n_samples and tries < 40 * n_samples:
        tries += 1
        p = rand_prime(lo, hi)
        q = rand_prime(lo, hi)
        if p == q:
            continue
        N = p * q
        ws, giants = [], 0
        ok = True
        for f in QUERIES:
            M = f(N)
            from math import gcd
            if gcd(M, N) != 1:  # keep queries coprime to N (the GCC regime)
                ok = False
                break
            w, g = large_omega(M)
            ws.append(w)
            giants += int(g)
        if not ok:
            continue
        synth = (p % 3) + np.random.normal(0, 0.3)  # positive control signal
        rows.append((p, q, N, ws, giants, synth))
    ps = np.array([r[0] for r in rows])
    W = np.array([r[3] for r in rows])  # (n, 5)
    giants = np.array([r[4] for r in rows])
    synth = np.array([r[5] for r in rows])

    print(f"\n=== Modular-blindness probe: {len(rows)} semiprimes, p,q ~ 2^{bits} ===")
    print(f"(Y={Y}; w_f = # distinct prime factors of f(N) exceeding Y)\n")

    print("  mean large-omega w_f per query (unconditional):")
    for j, name in enumerate(QNAMES):
        print(f"    {name:6s}  E[w] = {W[:, j].mean():.3f}  (var {W[:, j].var():.3f})")

    # (1) conditional means by p mod m + permutation p-value
    print("\n  (1) conditional means of w_f by (p mod m) -- theorem predicts NO dependence:")
    for m in (3, 4, 5, 7, 12):
        classes = sorted(set(int(x) for x in (ps % m) if np.gcd(int(x), m) == 1))
        print(f"     m={m}: p-values (permutation test for equal conditional means):")
        for j, name in enumerate(QNAMES):
            groups = [W[(ps % m) == c, j] for c in classes]
            groups = [g for g in groups if len(g) > 20]
            pv, _ = anova_pvalue(groups)
            flag = "  <-- LEAK?" if pv < 0.01 else ""
            print(f"        {name:6s}  p={pv:.3f}{flag}")

    # positive control: synth must separate on p mod 3 (primes>3 are 1 or 2 mod 3)
    print("\n  positive control (synth = (p mod 3)+noise), p==1 vs p==2 mod 3:")
    y = (ps % 3 == 1).astype(int)
    print(f"     AUC(synth) = {auc(synth, y):.3f}   (must be far from 0.5 -- pipeline fires)")
    print(f"     AUC(w_[N+2]) = {auc(W[:, 0], y):.3f}   (theorem: ~ 0.5)")

    # (3) giant-factor term
    print(f"\n  (3) single-giant-factor term: among 5 queries x {len(rows)} samples,")
    print(f"      mean #queries with a factor > sqrt(f(N)): {giants.mean():.3f} per sample")
    print(f"      (<=1 per query always: this is the one term outside unconditional BV)")

    # (4) honest non-modular probes
    print("\n  (4) non-modular probes (NOT covered by the modular theorem):")
    band = (ps > np.median(ps)).astype(int)  # p in upper half of band
    aucs = [auc(W[:, j], band) for j in range(len(QUERIES))]
    print(f"      Archimedean band feature (p upper/lower half):")
    for j, name in enumerate(QNAMES):
        print(f"        AUC(w_{name}) = {aucs[j]:.3f}")
    # combined (naive sum) AUC for band
    print(f"        AUC(sum w_f)   = {auc(W.sum(1), band):.3f}   (null ~ 0.5 +/- {0.5/np.sqrt(len(rows)):.3f})")


def experiment_modeB(n_samples=6000, bits=17):
    """Doc Mode B, made decisive for the theorem: two planted primes matched on
    all small residues (mod lcm-ish); only the Archimedean coordinate differs.
    Theorem predicts the modular part cannot tell which divides N."""
    lo, hi = 1 << bits, 1 << (bits + 1)
    Qmod = 2 * 3 * 5 * 7 * 11  # match residues mod every small prime up to 11
    # find two in-band primes congruent mod Qmod (so small-residue-identical)
    P0 = rand_prime(lo, hi)
    P1 = None
    cand = P0
    while cand + Qmod <= hi:
        cand += Qmod
        if isprime(cand):
            P1 = cand
            break
    if P1 is None:  # search downward too
        cand = P0
        while cand - Qmod >= lo:
            cand -= Qmod
            if isprime(cand):
                P1 = cand
                break
    if P1 is None:
        print("\n=== Mode B: could not find a matched prime pair; skipping ===")
        return
    print(f"\n=== Mode B (decisive): planted primes matched mod {Qmod} ===")
    print(f"    P0={P0}, P1={P1}  (P1-P0 = {P1-P0} = multiple of {Qmod})")
    rows = []
    from math import gcd
    while len(rows) < n_samples:
        b = random.randint(0, 1)
        P = P0 if b == 0 else P1
        q = rand_prime(lo, hi)
        if q in (P0, P1):
            continue
        N = P * q
        ws = []
        ok = True
        for f in QUERIES:
            M = f(N)
            if gcd(M, N) != 1:
                ok = False
                break
            w, _ = large_omega(M)
            ws.append(w)
        if ok:
            rows.append((b, ws))
    y = np.array([r[0] for r in rows])
    W = np.array([r[1] for r in rows])
    print(f"    {len(rows)} samples. Can the transcript say which planted prime divides N?")
    for j, name in enumerate(QNAMES):
        print(f"      AUC(w_{name}) = {auc(W[:, j], y):.3f}")
    print(f"      AUC(sum w_f)  = {auc(W.sum(1), y):.3f}   "
          f"(null 0.5 +/- {0.5/np.sqrt(len(rows)):.3f}) -- theorem: 0.5")


if __name__ == "__main__":
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    experiment_blindness(n_samples=ns)
    experiment_modeB(n_samples=min(ns, 6000))
    print("\nDone.")
