# Does lattice reduction grade ω? — Coppersmith/LLL as a candidate "hatch 4"

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The empirical results stand within their scope (magnitude-matched, 192 and 240 bits, 250 per class, with controls). The "hatch 4" framing rests on withdrawn theorems (jacobi-escape Thms 2.2 and 4.1), and the "shape deviation ⟺ divisor" chain is a heuristic, not a theorem.

**Thread role:** worker, round 7.
**Mandate (coordinator).** `jacobi-escape.md` showed every known poly-time technique that beats the
generic lower bound uses one of exactly **three escape hatches** (split / RED-congruence /
IDZ-prime-symmetric), none of which grades ω ≥ 2, so ω ∈ P would need an unknown **hatch 4**. Round-7 idea
generation (`ideas/round7-hatch4.md`) ranked **C1 — Coppersmith / LLL lattice-shape invariants** as the
highest-value candidate: LLL is *the* textbook poly-time primitive that **provably escapes the generic-ring
model**, and the barrier program had never examined it. Test whether invariants of a reduced basis of a
canonical N-derived lattice (Gram–Schmidt profile, λ₁, orthogonality defect) grade ω **without producing a
factor**; use magnitude-matched samples and strict size control (the `real-arith.md` leak lesson); give a
theoretical argument for whether the reduced basis is a function only of magnitude + congruence data unless
a small root (= a factor) exists.

**One-line result.** **C1 collapses — lattice reduction is not hatch 4.** On magnitude-matched hard-core
samples (ω = 2, 3, 4; 192- and 240-bit; 250/class; **zero** factor-producing runs), the honest
out-of-sample AUC of every reduced-basis shape feature — across Coppersmith and Schnorr lattices — is
**0.50–0.54**, at or below the `real-arith` null band, and the cross-size transfer is **≤ 0.52**. The only
route by which any of these lattices yields ω-information is the one the idea doc predicted: planting an
approximation to a factor, which LLL completes into **the factor itself** (a split — hatch 1; verified
60/60 under the positive control). Theoretically, a reduced basis of an N-derived lattice with no planted
root is a function of **det L (= magnitude, slice (v))** and the **explicit build-moduli (= hatch 2)**; a
shape deviation from the GSA baseline exists iff the lattice holds a dense sublattice aligned with a divisor
p ≤ N^β, and extracting that short vector *is* p (hatch 1). So **shape-deviation ⟺ short vector ⟺ small
root ⟺ factor.** LLL's non-genericity is real but is spent entirely on hatch 1 (finding roots = factors) +
slice (v) (the det-determined profile); it does not open a fourth door.

---

## 0. The claim to beat, and why C1 looked dangerous

The idea doc's argument for C1 (`ideas/round7-hatch4.md` §C1) is worth stating because it is correct as far
as it goes: LLL does **not** treat N as an opaque modulus (so it is not primitive (i), the generic-ring
core); it reads N's bits and size *jointly and nonlinearly*; the reduced basis depends on the full-precision
integer N, not on `N mod m` for a single m; it is in P. It is the canonical counterexample to the
generic-ring model (`jacobi-escape.md`: the generic model over-states hardness exactly on non-generic
primitives). **If any known classical primitive is hatch 4, lattice reduction is the prior.** The barrier
docs pre-empted `log N` (slice (v), `real-arith`) and Fourier-over-ℤ/N (`reciprocity` Thm 2) but never
LLL. So the collapse here is a genuine new closure, not a restatement.

The honest worry the doc itself flagged: the reduced-basis **shape** might be nothing but `det L` (a power
of N = magnitude) plus the moduli used to build L (congruence). The experiment and the theory below
confirm that worry.

## 1. What was built (no construction uses the factorization of N)

Three canonical N-derived lattice families, reduced with **exact/extended-precision LLL** (see §4 — the
Gram entries exceed double's exponent range, a trap that silently corrupts the profile):

- **L1a — Coppersmith/Howgrave-Graham univariate lattice**, collection `{N^{m-i}(x+a₀)^i : i = 0..m}`,
  column j scaled by Xʲ (lower-triangular, diag `N^{m-i}Xⁱ`), with **a₀ = ⌊√N⌋** — a full-precision,
  N-derived, factor-free root guess (not a single residue, not pure magnitude *a priori*). This is the
  most generous-to-hatch-4 setup: LLL gets full-precision N-entangled input. `m = 6` (dim 7), `X ≈ N^{1/4}`.
- **L1b — the same lattice with a₀ a fixed constant** (N-independent). This is a **pure-magnitude NEGATIVE
  control**: with a₀, X fixed, row i is `N^{m-i}·vᵢ` for a fixed integer vector `vᵢ`, so `B(N) =
  diag(N^{m-i})·V` with V fixed — a fixed lattice row-scaled by powers of N. Its shape is a deterministic
  function of log N; an honest method **must** read it ≈ 0.5. (It does not, in-sample — which is how we
  catch the overfitting; see §3.)
- **L2 — Schnorr-style prime-log lattice**: diag = first 10 primes, extra column `round(C·ln pₜ)`, last row
  `round(C·ln N)`. N enters **only** through `round(C ln N)` — magnitude (`real-arith` Lemma 0). A short
  vector is a smooth relation `∏ pₜ^{eₜ} ≈ N`, which exists only if N has small factors (= trial division /
  a split). (This is round-7's C8, re-confirmed constructively.)

Features per lattice: the GS log-profile `(½ log‖bᵢ*‖²)ᵢ`, its slope and curvature (GSA line + deviation),
`λ₁` (shortest reduced-vector log-norm), max profile gap, spread, and the orthogonality defect.

**Controls.** (a) **S0 = log₂N**, the size control, must read ≈ 0.5. (b) An **ω-oracle** (the true ω),
must read 1.0 (proves the harness can see a real signal). (c) Every feature is **residualized against a
cubic (and deg-5) polynomial in log₂N** before scoring. (d) Samples are magnitude-matched: exact bit length,
`frac(log₂N) ∈ [0, 0.05)` for all ω-classes, equal-size primes, all primes ≫ any trial-division bound
(192-bit: ω=2 → two 96-bit, ω=3 → three 64-bit, ω=4 → four 48-bit).

## 2. The dichotomy, measured: no factor ⇒ no signal

Headline result, `real-arith`-style benchmark, folded AUC, 250/class:

| pairing | S0 log₂N (ctrl ≈ .5) | ω-oracle (ctrl = 1) | **held-out AUC**, all shape features | factors produced |
|---|---|---|---|---|
| ω 2v3 | 0.50 | 1.00 | **0.51–0.54** | 0 |
| ω 2v4 | 0.53 | 1.00 | **0.51–0.54** | 0 |
| ω 3v4 | 0.51 | 1.00 | **0.50–0.52** | 0 |

(192 + 240 bit; `real-arith` null band for the best linear combo was 0.536–0.555 and was declared null.)

**The honest metric is out-of-sample transfer, not in-sample CV.** In-sample 5-fold CV over the ~60
correlated profile coordinates inflates to 0.56–0.63 — but that is overfitting, proven decisively by the
**L1b negative control**, which *cannot* carry ω-information (a fixed lattice row-scaled by powers of N,
§1) yet reads **identically to L1a in-sample** (e.g. 192-bit, deg-3 control: L1a 0.596 / L1b 0.596; 0.606 /
0.606; 0.591 / 0.591). Two lattices, one provably ω-blind, reading the same inflated number ⇒ the number is
sampling noise fitted by the classifier, not structure.

The correct test — **fit the separator on one sample, score an independent seed / size** — collapses every
pairing to the null band or below (mean ± SE over ordered pairs):

| pairing | within-192 | within-240 | **192 → 240 (cross-size)** |
|---|---|---|---|
| ω 2v3 | 0.514 ± .005 | 0.537 ± .003 | **0.524 ± .002** |
| ω 2v4 | 0.540 ± .014 | 0.516 ± .009 | **0.509 ± .004** |
| ω 3v4 | 0.503 ± .001 | 0.518 ± .016 | **0.517 ± .003** |

Nothing exceeds 0.54; every cross-size transfer is ≤ 0.524. **The reduced-basis shape does not grade ω
out-of-sample, and no run ever produced a factor.**

### Positive control — the *only* working route is hatch 1
Plant the true high bits of a factor into a₀ (side information) and run the **same** Coppersmith lattice on
an unbalanced semiprime (p ≈ N^{0.62}, so β > ½ and the collection can reach it). Result:

| unknown low bits of p | factor recovered |
|---|---|
| 20% | 20/20 |
| 30% | 20/20 |
| 34% | 20/20 |

Every recovery outputs **p itself** — a split. The lattice *can* read factorization structure, but only
when handed an approximation to a factor, and then its output is the factor (hatch 1), not a bare ω-count.

## 3. Why it collapses — the theoretical argument (signal ⟺ factor)

**Setup.** Let `L(N)` be a lattice whose basis matrix `B(N)` has entries that are fixed arithmetic functions
of N and chosen parameters, with **no planted approximation to a divisor**. Reduced-basis shape =
GS profile `(‖bᵢ*‖)`, `λ₁`, orthogonality defect.

**(a) Fixed-parameter Coppersmith = magnitude (slice (v)).** With a₀, X fixed, `B(N) = diag(N^{m-i})·V`,
V fixed (§1, L1b). Row-scaling by `N^{m-i}` changes the lattice only through the ratios `N^{i'-i}`, i.e.
through `log N`. Hence the GS profile, successive minima and orthogonality defect are **functions of log N
alone** (plus the fixed geometry of V). Shape ∈ slice (v). *[Confirmed: L1b is null out-of-sample.]*

**(b) N-derived a₀ = ⌊√N⌋ adds magnitude + congruence, nothing else — absent a small root.** `⌊√N⌋` is a
deterministic function of the real number N (magnitude). It perturbs the off-diagonals, but the Howgrave-
Graham success condition is unchanged: a short vector `h` with `h(r)=0` exists iff there is a root r (= a
divisor p = a₀+r with |r| ≤ X) — i.e. iff a factor sits inside the Coppersmith window around `⌊√N⌋`
(balanced-Fermat, β > ½ territory). For the hard core this window is empty (our collection cannot even
reach β = ½; **0 factors produced**), so LLL finds no vector below the GSA baseline and the profile tracks
`det L = (NX)^{m(m+1)/2}` = magnitude. *[Confirmed: L1a ≡ L1b out-of-sample.]*

**(c) Schnorr prime-log = magnitude in one coordinate (round-7 C8).** N enters only via `round(C ln N)`;
`ln N` is magnitude (`real-arith` Lemma 0). A short vector is a smooth relation over the small-prime
dictionary, which exists iff N is smooth — recovering the smooth part is trial division (a split). For
primes ≫ N^{Ω(1)} none exists; the profile is the fixed prime diagonal's GSA line, N-independent but for
magnitude.

**(d) The general principle.** LLL's output profile is governed by `det L` and the **densest-sublattice**
structure. For any N-derived lattice, `det L = N^a·(params)^b` = magnitude. An ω-dependent deviation of the
profile from its GSA baseline requires an anomalously dense sublattice; for a lattice built from N with no
side information, such a sublattice exists **iff** a divisor of N lies in a size window the lattice is tuned
to, and the short vector exhibiting it **is** that divisor. Therefore

> **shape-deviation ⟺ short vector below GSA ⟺ small root ⟺ a divisor p (a split).**

No factor ⇒ GSA baseline ⇒ magnitude. This is the formal content of the measured dichotomy, and it places
lattice reduction inside **hatch 1 ∪ slice (v) ∪ hatch 2**, never hatch 4.

> **[Referee note, round-7 audit].** The "⟺" chain (shape-deviation ⟺ short vector ⟺ small root ⟺ divisor)
> is a **heuristic/structural argument, not a theorem**: the reverse direction — that *any* ω-dependent
> shape deviation must come from a divisor in the tuned window — is asserted, not proved. It is honestly
> placed under "the theoretical argument" and not tagged `[proved]`, and it is well-supported by the
> held-out-null experiment (§2) and the exemplary L1b negative control. Read "The general principle" and
> §5's "closed … with a mechanism" as *empirically-backed heuristic*, not a proof. (The verdict itself —
> C1 is not hatch 4 — stands on the experiment; the "barrier tight at ω" top-line it feeds carries the
> round-5 caveat: "tight" is relative to the *named* hatches.)

**(e) The other families degenerate.** The `(N, N², …, N^{d-1})` integer-relation lattice has minimal
polynomial `x − N` as its short vector (trivial, magnitude-scaled); the approximate-gcd lattice needs a
*second* near-multiple of a secret divisor to be non-degenerate — i.e. side information encoding a factor
(hatch 1). Neither is a factor-free ω reader. The Coppersmith/HG family tested above is the non-trivial
representative of the whole class.

**Reconciliation with non-genericity.** `jacobi-escape.md` is right that LLL escapes the generic-ring model
— but escaping genericity is necessary, not sufficient, for grading ω. LLL's non-generic power is precisely
**small-root finding = factoring (hatch 1)**, plus reading magnitude (slice (v)). Both are already priced by
the barrier. The generic model over-states hardness on LLL exactly the way it does on Jacobi (hatch 2) and
AKS (hatch 3): on a primitive that is easy *but still does not grade ω*.

## 4. One methodological trap (for future lattice work)

The Gram matrix entries here reach `~N^{2m} > 2000 bits`, far beyond IEEE double's exponent range
(~±10^308 ≈ 1024 bits). fpylll's default double-precision GSO silently returns `r₀ = inf`, `r_last = 0`
for these lattices, so **every profile feature is garbage** — and, because a corrupted feature matrix makes
the classifier output NaN → AUC 0.5, the corruption masquerades as a clean null. The reductions here use
`float_type='mpfr'` at 400-bit precision (`FPLLL.set_precision(400)`), which is mandatory above ~500-bit
determinants. This is the lattice analogue of `real-arith`'s theta-leak: a silent artifact that must be
controlled or it fakes the answer (here, fakes the *right* answer for the wrong reason).

## 5. Verdict and consequence for the barrier

**C1 SURVIVES → C1 COLLAPSES.** Lattice reduction is **not** hatch 4. It is hatch 1 (its small-root
success = a found factor), slice (v) (the det-determined GSA profile = magnitude), and hatch 2 (the explicit
build-moduli) — all already inside the representation boundary. The single non-generic poly-time primitive
the program had not examined is now closed, with both an experiment (held-out AUC ≤ 0.54, 0 factors) and a
mechanism (signal ⟺ factor).

This licenses the `unified-barrier.md` upgrade flagged in round 7: the representation boundary now covers
**every known classical poly-time integer primitive** — generic ring arithmetic, congruence functions,
prime-symmetric predicates, magnitude/real-analytic functionals, Fourier-over-ℤ/N, **and lattice
reduction**. Of the three round-7 survivors, C1 is the one most likely to have been a breach (it was ranked
#1); its clean collapse strengthens, rather than weakens, the "barrier tight at ω" top-line. Remaining live
hatch-4 candidates: **C3** (quantized Dedekind/η-defect) and **C2** (real-quadratic regulator).

## 6. Reproducibility

```
work/lattice-hatch4/
  ntlib.py            # Miller-Rabin + magnitude-matched omega-class sampling (no sympy)
  lattice_probe.py    # L1a/L1b/L2 lattices, mpfr-LLL, features, AUC, CV, size/oracle controls
                      #   python3 lattice_probe.py --bits 192 --per-class 250 --m 6 --seed 12345
                      #   python3 lattice_probe.py --hatch1 --bits 192 --m 14   # positive control
  diag.py             # localize-by-lattice (incl. L1b negative control) + out-of-sample transfer
  run192.out run240.out hatch1.out   # saved runs
```
Deps: `fpylll` (+ `cysignals`), `numpy`. `pip install fpylll cysignals`.

**Checks that must hold:** S0 (log₂N) reads ≈ 0.5; ω-oracle reads 1.0; factor-producing runs = 0 in the
main probe; hatch-1 positive control recovers the factor; L1b (negative control) matches L1a in-sample and
both go null out-of-sample.
