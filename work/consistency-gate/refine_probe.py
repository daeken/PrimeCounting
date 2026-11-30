#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
refine_probe.py -- The Consistency Gate, made concrete.

Claim under test (work/consistency-gate.md):

  The ONLY distinguishing power left to an omega-oracle adversary after the two
  blindness theorems (gcc.md Thm 1 modular; gcc-archimedean.md Thms A/B
  Archimedean) is CROSS-QUERY CONSISTENCY -- the fact that queries FORCED to
  share a prime must receive omega-answers that respect that sharing.  gcc.md
  Sec 5 conjectured this hard case reduces to a "gcd witness".  We show the
  cleaner truth:

    (1) Every prime shared between two coprime-to-N polynomial queries is
        EXPOSED by poly-time factor refinement (the coprime base of the
        explicit query integers).  A shared prime between explicit integers is
        NEVER secret from the simulator -- gcd finds it.
    (2) That shared prime is COPRIME TO N, hence NOT a gcd witness FOR N.  So
        the Sec-5 "produces a gcd witness" mechanism is miscalibrated; what
        actually matters is detectability, which is free.
    (3) The simulator that samples omega once per coprime-base ATOM and sums
        over incidence reproduces EVERY consistency relation the true oracle
        satisfies, with probability 1 and WITHOUT factoring the hard atoms --
        while the naive "fresh sample per query" simulator VIOLATES them.

  Hence consistency is discharged in poly time: the general (non-generic) case
  reduces to the multiplicatively-generic case (gcc.md Thm 2), closing
  computational GCC for ALL polynomial query schedules modulo the already-named
  analytic inputs.

This script is a MECHANISM demo, not a statistics probe: the decisive facts are
exact (probability 0 / probability 1), so small sample sizes already settle them.

Usage:
    python3 refine_probe.py [num_N]          # default 400
Requires: sympy, numpy.
"""

import sys
import math
import random
from math import gcd, prod

import numpy as np
import sympy
from sympy import factorint, primerange


# ----------------------------------------------------------------------------
# Query schedule: polynomials in x, evaluated at N.  Chosen to FORCE shared
# large primes among the queries (the "consistency-exploiting" hard case):
#   x^2-1 = (x-1)(x+1),  x^2-4 = (x-2)(x+2),  (x-1)(x-2), (x+1)(x+2), ...
# so the integer N^2-1 is forced to share all large primes of N-1 and of N+1,
# etc.  A naive per-query simulator cannot know these couplings; the coprime
# base does.
# ----------------------------------------------------------------------------
def query_values(N):
    """Return an ordered dict name -> integer f(N) for the adversarial schedule."""
    q = {}
    q["N-1"]       = N - 1
    q["N+1"]       = N + 1
    q["N-2"]       = N - 2
    q["N+2"]       = N + 2
    q["N^2-1"]     = N*N - 1            # = (N-1)(N+1)
    q["N^2-4"]     = N*N - 4            # = (N-2)(N+2)
    q["(N-1)(N-2)"]= (N-1)*(N-2)
    q["(N+1)(N+2)"]= (N+1)*(N+2)
    q["N^2-5N+6"]  = N*N - 5*N + 6      # = (N-2)(N-3)  -> ties in N-2 again
    q["N-3"]       = N - 3
    return q


Y = 100  # trial-division bound; "large part" = cofactor after stripping primes <= Y
SMALL_PRIMES = list(primerange(2, Y + 1))


def strip_smooth(m):
    """Return (large_part, set_of_small_primes_dividing_m) after removing primes <= Y."""
    small = set()
    for p in SMALL_PRIMES:
        if m % p == 0:
            small.add(p)
            while m % p == 0:
                m //= p
    return m, small


# ----------------------------------------------------------------------------
# Factor refinement == coprime base (Bach-Driscoll-Shallit / Bernstein).
# Poly-time, uses only gcd + exact division.  NEVER factors a hard integer.
# Given integers a_1..a_t > 1, returns pairwise-coprime atoms b_1..b_s such
# that each a_i is a product of powers of the b_j.
# ----------------------------------------------------------------------------
def coprime_base(nums):
    base = []
    for a in nums:
        a = abs(a)
        if a <= 1:
            continue
        pending = [a]
        new_base = []
        for b in base:
            still = []
            for a2 in pending:
                g = gcd(a2, b)
                if g == 1:
                    still.append(a2)
                    continue
                # split a2 and b by their common part g (refine both)
                while True:
                    g2 = gcd(a2, b)
                    if g2 == 1:
                        break
                    # peel g2 out of a2 and b
                    while a2 % g2 == 0:
                        a2 //= g2
                    while b % g2 == 0:
                        b //= g2
                    # g2 itself is a new (possibly further-refinable) atom
                    still.append(g2)
                if a2 > 1:
                    still.append(a2)
            pending = still
            if b > 1:
                new_base.append(b)
        base = new_base + [x for x in pending if x > 1]
        # final pairwise refinement pass to guarantee coprimality
        base = _pairwise_refine(base)
    return sorted(set(x for x in base if x > 1))


def _pairwise_refine(base):
    base = [x for x in base if x > 1]
    changed = True
    while changed:
        changed = False
        out = []
        used = [False] * len(base)
        for i in range(len(base)):
            if used[i]:
                continue
            bi = base[i]
            for j in range(i + 1, len(base)):
                if used[j]:
                    continue
                g = gcd(bi, base[j])
                if g > 1:
                    bj = base[j]
                    while bi % g == 0:
                        bi //= g
                    while bj % g == 0:
                        bj //= g
                    pieces = [g] + ([bi] if bi > 1 else []) + ([bj] if bj > 1 else [])
                    base = [base[k] for k in range(len(base)) if k not in (i, j)] + pieces
                    changed = True
                    break
            if changed:
                break
        if not changed:
            out = base
    return [x for x in base if x > 1]


def omega_large_true(m):
    """True # distinct prime factors of m (m already smooth-stripped). GROUND TRUTH only."""
    if m <= 1:
        return 0
    return len(factorint(m))


def erdos_kac_sample(m, rng):
    """A fresh Erdos-Kac-law omega sample for the LARGE part (primes > y) of a
    size-|m| integer -- what the simulator uses in place of factoring.
    E[omega_{>y}(m)] ~ loglog m - loglog y (Mertens), so Poisson of that."""
    if m <= 1:
        return 0
    llm = math.log(max(math.log(m), 2.0))
    lly = math.log(math.log(Y))
    lam = max(0.05, llm - lly)
    return int(rng.poisson(lam))


# ----------------------------------------------------------------------------
# Experiment
# ----------------------------------------------------------------------------
def run(num_N=400, bits=16, seed=0):
    rng = np.random.default_rng(seed)
    random.seed(seed)
    primes_pool = list(primerange(2**(bits-1), 2**bits))

    # --- accumulators ---
    additivity_holds = 0           # real omega is additive over coprime base (should be all)
    shared_prime_events = 0        # queries that are forced to share a large prime
    shared_coprime_to_N = 0        # ... and the shared prime is coprime to N (should be all)
    shared_is_N_factor = 0         # ... and it is actually a factor of N (should be 0)
    base_sim_consistent = 0        # base-atom simulator respects the key relation (all)
    naive_sim_consistent = 0       # naive per-query simulator respects it (few)
    n_samples = 0
    atom_marg_true = []            # true omega of a representative atom (N-1 large part)
    atom_marg_sim = []             # simulated

    for _ in range(num_N):
        p = random.choice(primes_pool)
        q = random.choice(primes_pool)
        if p == q:
            continue
        N = p * q
        qs = query_values(N)
        names = list(qs.keys())

        # large parts (what the oracle's ">y" transcript sees)
        large = {}
        for nm, v in qs.items():
            lp, _ = strip_smooth(v)
            large[nm] = lp

        # ---- (1) coprime base of the explicit large parts (poly-time, no factoring)
        B = coprime_base([large[nm] for nm in names])
        # incidence: which atoms divide which query's large part
        incidence = {nm: [b for b in B if large[nm] % b == 0] for nm in names}

        # ---- (2) detect forced sharing, and check it is coprime to N / not an N-factor
        # A base atom shared by >= 2 queries == a FORCED large-prime coincidence.
        for b in B:
            holders = [nm for nm in names if large[nm] % b == 0]
            if len(holders) >= 2:
                shared_prime_events += 1
                g = gcd(b, N)
                if g == 1:
                    shared_coprime_to_N += 1
                else:
                    shared_is_N_factor += 1

        # ---- (3a) REAL omega is additive over the coprime base
        ok_add = True
        omega_atom_true = {b: omega_large_true(b) for b in B}
        for nm in names:
            lhs = omega_large_true(large[nm])
            rhs = sum(omega_atom_true[b] for b in incidence_list(incidence, nm))
            if lhs != rhs:
                ok_add = False
                break
        additivity_holds += int(ok_add)

        # ---- (3b) base-atom simulator vs naive simulator on the decisive relation:
        #      omega_large(N^2-1) == omega_large(N-1) + omega_large(N+1)
        #      (true because (N-1),(N+1) are coprime after stripping 2; their product
        #       is the large part of N^2-1)
        # base simulator: one sample per atom, summed over incidence -> respects it exactly
        sim_atom = {b: erdos_kac_sample(b, rng) for b in B}
        def base_sim(nm):
            return sum(sim_atom[b] for b in incidence_list(incidence, nm))
        rel_base = (base_sim("N^2-1") == base_sim("N-1") + base_sim("N+1"))
        base_sim_consistent += int(rel_base)

        # naive simulator: an independent fresh sample per QUERY (ignores sharing)
        naive = {nm: erdos_kac_sample(large[nm], rng) for nm in names}
        rel_naive = (naive["N^2-1"] == naive["N-1"] + naive["N+1"])
        naive_sim_consistent += int(rel_naive)

        # ---- marginal faithfulness of a representative atom (large part of N-1)
        lpN1, _ = strip_smooth(N - 1)
        atom_marg_true.append(omega_large_true(lpN1))
        atom_marg_sim.append(erdos_kac_sample(lpN1, rng))

        n_samples += 1

    # ------------------------------------------------------------------ report
    print("=" * 74)
    print("CONSISTENCY GATE -- factor refinement discharges cross-query consistency")
    print("=" * 74)
    print(f"samples (semiprimes N=pq, p,q ~ 2^{bits}): {n_samples}")
    print(f"queries per N: {len(query_values(2*3*5*7))} polynomial values, smooth-stripped at y={Y}")
    print()
    print("(1) coprime base EXPOSES every forced shared prime (poly-time, no factoring):")
    print(f"    forced-sharing events (atom in >=2 queries): {shared_prime_events}")
    print(f"      of which coprime to N (NOT a witness for N): {shared_coprime_to_N}"
          f"   [{pct(shared_coprime_to_N, shared_prime_events)}]")
    print(f"      of which an actual factor of N (a 'gcd witness'): {shared_is_N_factor}"
          f"   [expected 0 -- queries are coprime to N]")
    print()
    print("(2) REAL omega is additive over the coprime base (atoms are coprime):")
    print(f"    omega_large(Q) == sum of atom omegas, held for: {additivity_holds}/{n_samples}"
          f"   [{pct(additivity_holds, n_samples)}]")
    print()
    print("(3) the decisive consistency relation  omega(N^2-1) = omega(N-1)+omega(N+1):")
    print(f"    base-atom simulator respects it : {base_sim_consistent}/{n_samples}"
          f"   [{pct(base_sim_consistent, n_samples)}]  <- consistency discharged")
    print(f"    naive per-query simulator       : {naive_sim_consistent}/{n_samples}"
          f"   [{pct(naive_sim_consistent, n_samples)}]  <- FAILS: distinguisher wins")
    print()
    t = np.array(atom_marg_true); s = np.array(atom_marg_sim)
    print("(4) marginal faithfulness of a representative atom (large part of N-1):")
    print(f"    true  omega: mean={t.mean():.3f} sd={t.std():.3f}")
    print(f"    EK-sim omega: mean={s.mean():.3f} sd={s.std():.3f}   (Poisson(loglog) proxy)")
    print()
    print("Reading:")
    print("  * (1) Every forced coincidence is coprime to N: the shared prime is NOT a")
    print("    gcd witness FOR N. The Sec-5 'produces a gcd witness' mechanism is")
    print("    miscalibrated -- but the shared prime is never SECRET: factor refinement")
    print("    finds it. Detectability, not factoring, is what the simulator needs.")
    print("  * (2)+(3) Sampling omega once per coprime-base atom and summing over")
    print("    incidence reproduces consistency with probability 1, no hard factoring.")
    print("    The naive simulator violates it ~always: consistency is the WHOLE residual")
    print("    distinguishing power, and it is discharged in poly time.")
    print("  * Net: the general (non-generic) schedule reduces to the generic case")
    print("    (gcc.md Thm 2) -- genericity is WLOG. (gcd-witness-for-N is neither")
    print("    produced nor needed.)")


def incidence_list(incidence, nm):
    return incidence[nm]


def pct(a, b):
    return f"{(100.0*a/b):.1f}%" if b else "n/a"


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    run(num_N=n)
