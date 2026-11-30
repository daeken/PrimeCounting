# Round 7 — candidate "hatch-4" primitives: operations beyond the three escape hatches

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The "three escape hatches" premise is withdrawn (jacobi-escape Thms 2.2 and 4.1). The candidate list remains a useful idea list; the collapses are empirical or heuristic.

**Thread role:** idea generator, round 7 — the **constructive** side.
**Mandate (coordinator).** The barrier program has converged on a sharp picture
(`unified-barrier.md`, `jacobi-escape.md`, `semiprime-aks.md`, `consistency-gate.md`): every known
poly-time technique that beats the generic lower bound uses one of exactly **three escape hatches**, and
none of the three grades ω ≥ 2. A poly-time ω-algorithm therefore needs a **fourth, unknown primitive
("hatch 4")**. My job: propose concrete candidate hatch-4 primitives — operations a P-machine can perform
on `N` that are none of the three hatches — and for each say *why* it is outside, *what* it computes in
poly time, and give a **decisive test** of whether it grades ω. Be ruthless about which collapse.

**The specification to beat.** Fix notation as in the barrier docs: `n = log₂N`; "cheap" `= poly(n)`; odd
`N`; **hard core** `= N` a product of `k ≥ 2` distinct primes each `> N^{Ω(1)}`. The object is
`V(N) = {χ : χ²=1} ⊆ \widehat{(ℤ/N)^×}`, an 𝔽₂-space of dimension ω(N) whose canonical basis is the list of
primes (`hardness.md` §0). A **hatch-4 primitive** is any operation `P(N)` computable in poly time that is
**all six** of:

| # | must NOT be … | because that is hatch / slice |
|---|---|---|
| (i) | pure ring arithmetic in `ℤ/N` | generic core → Theorem G (factorization-independent) |
| (ii) | a split `gcd(e,N) ∈ (1,N)` | **hatch 1** (a found factor) |
| (iii) | a function of `{N mod m_i}` (congruence data) | **hatch 2 / RED** (Dirichlet-blind) |
| (iv) | a global `[N∣v]` / CRT-conjunction predicate | **hatch 3 / IDZ** (prime-symmetric, ω=1 shell) |
| (v) | a function of `log N` (magnitude) | the `(A)` slice (`real-arith.md`) |
| (vi) | an additive character sum over `ℤ/N` | CRT-blind (`reciprocity.md` Thm 2 divisor wall) |

and that, net, **reads information about a single large-prime coordinate `e_p` of `V(N)` without naming
`p`** (equivalently: grades ω ≥ 2 beyond `1/poly` advantage on matched-size, congruence-matched pairs).
The barrier docs explicitly pre-empted (v) and (vi). They did **not** examine the two primitives the
coordinator flagged as most promising — **lattice reduction** and **continued-fraction / Diophantine
approximation** — nor the **quantized topological-defect** family (`ideas/round3.md` A2). Those are the
three live leads below; the rest are dispatched with reasons so no worker chases them twice.

> **Addendum (PI pushback, round 7, settled numerically — see §C-settle at the end).** The PI challenged C3
> and C2 at once. Both are now **downgraded to collapsed**: C3's poly-computable handle (Dedekind sums / the
> η-defect) is **hatch 2 + magnitude** by Dedekind reciprocity (verified), and C2's poly-accessible pieces are
> **magnitude** (verified). **C1 is the sole strong survivor.** The ranking below is kept as originally written
> for provenance; read it through §C-settle.

**Bottom line (ranked).** Of nine candidates, **one survives** as a strong probe (C1) and the rest collapse to
a named hatch — C3 and C2 after the §C-settle checks below, the other six on sight. The original ranking:

1. **C1 — Coppersmith/LLL lattice-shape invariants.** The *one* textbook poly-time primitive that is
   provably **non-generic** (defeats the generic-ring model) and that the barrier program has never
   analyzed. Almost certainly collapses (its *success* is a found factor = hatch 1, its *shape* is
   magnitude = slice (v)), **but the collapse is unproven and the decisive test is cheap.** Highest-value
   probe. **[Assigned to a worker, round 7.]**
2. **C3 — quantized topological/spectral defects (Dedekind sums, η/signature defect of the lens space
   `L(N,a)`, Alexander/Iwasawa order-of-vanishing).** ~~The best-shaped candidate.~~ **COLLAPSED (§C-settle):
   Dedekind reciprocity makes `s(a,N)` = magnitude + `f(N mod a)` = hatch 2 + slice (v).** The concrete,
   **poly-computable, non-multiplicative, quantized** realization of `semiprime-aks.md` §6's open crack and
   `round3.md`'s "fourth invariant shape" — but the quantization is laundered congruence data.
3. **C2 — the real-quadratic regulator / Pell period of `ℚ(√N)`.** A genuinely different field object from
   the **imaginary** `Cl(−4N)` that `classgroup.md` closed. **COLLAPSED (§C-settle): the poly-accessible
   pieces are magnitude** (the first `poly(n)` partial quotients are a function of the real `√N`; period length
   tracks nearness-to-square, not ω); the ω-relevant regulator/`h` is not poly-computable (exp period,
   subexp/GRH), and the one poly genus condition (negative-Pell solvability) is `classgroup` 2-rank, closed.

The six that collapse: **C4** elliptic/Frobenius point-count mod `N` (= hatch 1, the ECM split);
**C5** binary-carry / digit-automaton statistics (= hatch 2 congruence, or slice (v) magnitude);
**C6** iterated/composed reciprocity with growing conductor (hatch 2 is **closed under composition**);
**C7** NFS / smoothness components (subexponential, and each relation is a split);
**C8** LLL subset-sum on prime-logarithms (= slice (v) / factoring, the `real-arith` wall);
**C9** Igusa / local-zeta Poincaré series (multiplicative ⇒ the `semiprime-aks` pass-rate dichotomy).

---

## 0. Why the three hatches force the specification (recap, so the target is unambiguous)

`unified-barrier.md` Theorem G: a split-free generic (`𝒪_gen`) program is factorization-independent, so it
cannot grade ω. `jacobi-escape.md`: the only representation-aware primitives in every known P-algorithm are
**RED** (`N ↦ N mod a`, hatch 2) and **IDZ** (`N ∣ v`, hatch 3), and
- RED yields only **congruence functions** `f(N mod m)`, and ω is not one (Dirichlet: every residue class
  mod a fixed `D` contains both primes and products of several primes);
- IDZ yields only **prime-symmetric predicates** (the ω=1 / perfect-power / smooth-free shell), because
  `[N∣v]` is, by CRT, a conjunction over the prime powers of `N` that "flips as a whole."

`semiprime-aks.md` closes the obvious escape — reading a **pass-rate** over a *family* of tests — by the
density dichotomy: a poly-computable **multiplicative** test has per-prime density `≡ 1` (blind) or
`2^{−Ω(n)}` (unsamplable); the one constant-density test (true residuosity) is factoring-hard. Its Theorem
5.1 therefore leaves exactly one crack in the whole divisibility/congruence class (its §6):

> a **non-multiplicative** poly predicate over `ℤ/N` whose pass set is **not** a product of per-prime
> conditions, with a density that grades ω.

So the sharp hatch-4 target, in symmetric-function language, is a **poly-computable statistic that is
additive over the primes of `N` with a bounded, nonzero per-prime increment** — i.e. `≈ c·ω(N)` with
`c = Θ(1)`, *not* `c^{ω}` (exponential, the pass-rate/`2^ω` trap) and *not* rank-1 (Jacobi/magnitude). ω
itself is a symmetric function of the primes, so a hatch-4 primitive need **not** break prime symmetry —
it must only be a *count-scaled* symmetric functional that is neither rank-1, nor magnitude, nor a product.
Each candidate below is graded against exactly this target.

---

## C1 — Coppersmith / LLL small-root lattice reduction  ·  **SURVIVES (rank 1, highest value)**

### The primitive
LLL lattice-basis reduction, and the Coppersmith small-root method built on it: given a polynomial
`f ∈ ℤ[x]` and bounds, build an integer lattice `L` whose rows are the coefficient vectors of
`N`-dependent polynomials (e.g. `{N·x^j, x^i·f(x)}` scaled by a bound `X`), LLL-reduce `L`, and read short
vectors / the Gram–Schmidt profile `(‖b_1^*‖,…,‖b_d^*‖)`.

### Why it is claimed outside hatches 1–3 and slices (v),(vi)
This is the crucial point and the reason C1 is the headline. **LLL is the canonical example of a
poly-time primitive that provably escapes the generic-ring model.** It does not treat `N` as an opaque
modulus (not (i)); it reads `N`'s **bits and size jointly and nonlinearly**, mixing `log N` with explicit
residues across *many* coordinates at once. It is emphatically not a single congruence function (not (iii))
— the reduced basis depends on the full-precision integer `N`, not on `N mod m` for any one `m`. It is not a
divisibility bit (not (iv)) and not a single additive-character sum (not (vi)). And it is genuinely **in
P**. The barrier docs dismissed `log N` and Fourier-over-`ℤ/N` as hatch-4 candidates but **never examined
lattice reduction**, which is exactly the non-generic, bit-and-magnitude-entangling operation their own §4
"representation boundary" leaves unaccounted. If any known primitive is hatch 4, this is the prior.

### What it computes in poly time, and the honest worry
Coppersmith finds a root `x_0` of `f` modulo a divisor `p ≥ N^β` of `N` **when given a close enough
approximation** (`|x_0| ≤ N^{β²/deg}`). On the bare hard core with no side information it finds nothing —
and when it *does* succeed, its output is the factor `p` itself: **a split (hatch 1).** So Coppersmith-the-
root-finder is a factor-completion method, not a from-scratch ω reader; used that way it is hatch 1 and
`ω∈P⇒FACTOR∈P` for it (the barrier's option 1). The *open* question — the reason it survives — is whether
the **shape of the reduced basis of a canonical `N`-derived lattice, short of finding any root**, grades ω.
The GS profile and successive minima `λ_i(L)` are poly-computable without any split; they are **not** a
congruence function and **not** pure magnitude *a priori*. The barrier's prediction is that
`det L = N^{(…)}` makes the profile a function of `log N` (slice (v)) plus the explicit moduli used to build
`L` (hatch 2), hence blind — but this is a *conjecture*, not a theorem, and it is the single most important
thing the program has not checked.

### Decisive test
Build the standard degree-1 Coppersmith lattice for `N` (rows `N·e_0` and `(Xx − a_0)`-type relations) at a
sweep of bound parameters `X`, with **no** planted side information, for matched barrier pairs
`N ≡ N' (mod L)`, `L = lcm(1..16)`, equal bit length, ω(N)=2 vs ω(N')=3. LLL-reduce each; record
(a) the GS log-norm profile `(log‖b_i^*‖)_i`, (b) `λ_1(L)` and the shortest-vector direction, (c) the
"orthogonality defect." Train the thinnest possible separator (logistic / threshold) on these features and
report **AUC(ω=3 vs ω=2)** after regressing out `log N` and the `N mod m` used to build the lattice.
- **Collapse (predicted):** AUC → 0.5 once magnitude and the build-moduli are controlled; the profile is
  `det`-determined. This would **prove** LLL-shape is slices (v)+(ii) — a real closure, since it is the one
  non-generic P-primitive, and would let the barrier claim it covers *every* known classical technique.
- **Breach (the prize):** AUC bounded above 0.5 **without any run producing a factor.** That is a
  hatch-4 primitive — publish immediately.

Second, sharper probe: vary the lattice so its determinant is **held fixed** across the pair (absorb the
magnitude into the scaling), isolating whether any residual ω-signal survives pure size control.

### Verdict
**SURVIVES.** Most likely collapses to magnitude + build-moduli, but it is unproven, the test is a few
hours of LLL, and it is the unique non-generic poly primitive the program has not touched. Worth one worker.

---

## C2 — Real-quadratic regulator / continued-fraction period of `ℚ(√N)`  ·  **→ COLLAPSED (§C-settle)**

### The primitive
The continued-fraction expansion of `√N`: partial quotients `[a_0; a_1, a_2, …]`, convergents `p_i/q_i`
with `p_i² − N q_i²` small, and the **period length** `ℓ(√N)` — which is `Θ(R_N / log ε)` where `R_N` is the
**regulator** of the real quadratic order `ℤ[√N]` (fundamental solution of the Pell equation
`x² − N y² = 1`).

### Why it is claimed outside hatches 1–3
`classgroup.md` closed the **imaginary** class group `Cl(−4N)` (2-rank = genus theory = Rédei, and 2-torsion
= an ambiguous form = SQUFOF = a split). The **real** field `ℚ(√N)` is a *different arithmetic object*: its
invariants are the **regulator** `R_N` (continuous/Archimedean, the log of the fundamental unit) and the
narrow class number `h⁺`, tied by the analytic class number formula to `L(1,χ_N)`. The CF expansion is
poly-time per step, non-congruence (it depends on the full real `√N`, not `N mod m`), and non-multiplicative.
This is the coordinator's "continued fractions / Diophantine approximation of `N`-derived reals," folded with
`round3.md` A2a's "rotation number of an `N`-seeded Gauss/Stern–Brocot map" (the CF map **is** that dynamical
system; its rotation number is the Lagrange/Lévy constant of `√N`).

### What it computes in poly time, and the honest worry
Only the **first poly-many partial quotients** are poly-accessible; the full period `ℓ(√N)` — hence the
regulator — is **exponentially long** (`R_N` can be `Θ(√N)`), so it is *not* classically poly-computable
(it is the hard part of real-quadratic arithmetic; subexponential under GRH, poly under Shor). CFRAC
factoring uses the convergents to build smooth squares → a congruence of squares → **a split** (hatch 1).
So the poly-accessible CF data is a function of the Archimedean expansion of `√N` = slice (v), and the
ω-relevant depth is unreachable.

### Decisive test
For matched pairs, compute (a) the first `T = poly(n)` partial quotients of `√N` and their statistics
(mean, Gauss–Kuzmin deviation, running `max`); (b) the regulator `R_N` and narrow class number `h⁺(N)`
*exactly* via `sympy`/PARI (NOT poly — used only as an upper oracle to see if the signal is even present);
(c) the smoothness profile of `p_i² − N q_i²`. Test AUC(ω) of each, size-controlled.
- If even the **exact** `R_N`/`h⁺` fails to separate matched-ω pairs → the real-field invariants are
  ω-blind; close `ℚ(√N)` as `classgroup.md` closed `Cl(−4N)`, a clean companion result.
- If `R_N`/`h⁺` **does** carry ω-signal but only the exact (non-poly) version does → it is the
  `2^ω`/regulator analogue of the pass-rate trap: real signal, unsamplable. Document as such.
- If a **poly-accessible** CF statistic separates ω → investigate hard (would be a breach).

### Verdict
**→ COLLAPSED (§C-settle).** The PI check confirms the poly-accessible pieces are magnitude; the ω-relevant
regulator/class number is not poly-computable. The section body above is kept as the rationale for why it was
worth checking.

---

## C3 — Quantized topological / spectral defects: Dedekind sums & the η/signature index  ·  **→ COLLAPSED (§C-settle)**

### The primitive
The **Dedekind sum** `s(a,N) = Σ_{k=1}^{N−1} ((k/N))((ak/N))` (double sawtooth), poly-computable via the
reciprocity law `s(a,N)+s(N,a) = −¼ + (a/N + N/a + 1/(aN))/12` unwound along the **continued fraction** of
`a/N` (so `O(n)` steps). It is the signature defect / **η-invariant of the lens space `L(N,a)`**, and the
Rademacher `Φ`-function `Φ(γ)` for `γ ∈ SL₂(ℤ)` is its modular avatar. Relatives: the
**order of vanishing at `T=0`** of the arithmetic Alexander / Iwasawa polynomial of `N`
(`round3.md` A2b; "#link components of `Spec(ℤ/N)` = ω" in arithmetic topology).

### Why it is claimed outside hatches 1–4-so-far
This is the concrete, **poly-computable** instance of `semiprime-aks.md` §6's open crack. The Dedekind sum
is:
- **non-multiplicative** — `s(a,N)` is *not* a product of per-prime factors (it is a rational with
  denominator dividing `6N`, assembled by the CF of `a/N`, which does not respect `N = pq`); so it escapes
  the `∏_p dens_p` pass-rate identity that killed every multiplicative test;
- **non-congruence** — it depends on the CF of `a/N`, a global object of the full integer `N`, not `N mod m`
  (though it IS controlled by `N mod (denominator)` in a subtle way — see the test);
- **quantized** — it is an index/defect (a rational of bounded denominator), the "fourth invariant shape"
  (`round3.md`): computed by *continuation* (CF descent), it never divides a ring element (hatch-1
  "stall=factor" can't fire) and is discrete (slice (v) "`S=F(log N)`" doesn't obviously apply).

The hope: a quantized defect could equal ω as a **genuine index** — a count that emerges from continuation
without ever isolating or naming a single prime coordinate (the way a winding number counts zeros without
locating them).

### What it computes, and the honest worry
The worry is real: Dedekind-sum **reciprocity** expresses `s(a,N)` through the CF of `a/N`, and the CF of
`a/N` is governed by the residues `N mod a, a mod (N mod a), …` — i.e. it may reduce to **hatch 2
congruence data** after all, just laundered through a quadratic defect. And the Alexander/Iwasawa route's
*mod-2* content is exactly the **Rédei matrix = `classgroup.md`** (closed); only its **integral / higher
Massey-product** content (triple linking, `round3.md` C7) is unclosed, and computing that needs the symbols
`(p_i | p_j)` — which need the primes (a split).

### Decisive test
1. **Dedekind-sum sweep.** For matched pairs, compute `{s(a_j, N)}` for a poly family of `a_j` (fixed small
   `a_j`, and `a_j = ⌊N^{θ}⌋` for several `θ`), plus the Rademacher `Φ(N)` and the signature defect of
   `L(N,a)`. Test whether any poly statistic (individual values, their spread, the defect) grades ω,
   size- and congruence-controlled. **Prediction:** `s(a,N)` for fixed `a` is a function of `N mod a`
   (hatch 2) → blind; the open question is whether the *joint* family over growing `a_j` escapes. This is
   the exact §6 crack — resolve it either way.
2. **Integral Alexander/linking probe.** Build the arithmetic linking matrix (Rédei over 𝔽₂, then its
   integral lift) *for small semiprimes where the primes are known* (oracle, to detect presence of signal),
   and separately test whether its `T=0` vanishing order or a Massey triple-product is (a) = ω and (b)
   poly-computable from `N` alone (no primes). **Prediction:** mod-2 = `classgroup` (closed); integral needs
   symbols = split. Confirm the collapse or find the crack.

### Verdict
**→ COLLAPSED (§C-settle).** Dedekind reciprocity makes the poly handle `s(a,N)` = magnitude + `f(N mod a)`,
so the "quantization" is laundered hatch-2 congruence data; the Alexander/linking route is `classgroup`
(mod 2) or needs symbols (a split). The section body is kept as the rationale. It was the best-*shaped*
candidate, which is exactly why it was worth settling rather than asserting.

---

## C4 — Elliptic / Frobenius point-count mod `N` (a Schoof analogue over `ℤ/N`)  ·  **COLLAPSES → hatch 1 (split)**

Schoof counts `#E(𝔽_p) = p+1−a_p` in poly time **over a field**. Over `ℤ/N`, `#E(ℤ/N) = ∏_{p|N} #E(𝔽_p)`
(CRT) — multiplicative, a product over the ω primes, the pass-rate shape. But computing it via Schoof needs
the trace `a_p mod ℓ` from the characteristic polynomial of Frobenius on the `ℓ`-torsion `E[ℓ]`, and over
`ℤ/N` the division-polynomial / torsion computation **inverts non-invertible elements = a split** — this is
precisely how Schoof-over-composite and ECM factor. So the primitive *is* hatch 1 (the feature map's "ECM =
the splitting witness"). The one sub-question not trivially a split — the **symmetric** Frobenius data
`Σ_p a_p` or `∏_p #E(𝔽_p) mod ℓ` for fixed auxiliary `ℓ∤N`, computed generically — reduces to a generic-ring
trace (Theorem G, factorization-independent) or to the multiplicative order (pass-rate, `semiprime-aks`).
**Verdict: collapses.** Do not re-propose point-counting mod `N`; it factors or is blind.

## C5 — Binary-carry / digit-automaton statistics of `N`  ·  **COLLAPSES → hatch 2 / slice (v)**

The coordinator's "operations exploiting `N`'s binary/digit expansion jointly with arithmetic (carry
structure)." Any poly statistic of the base-`b` digits of `N` is one of: (a) the low digits `= N mod b^k`
(**hatch 2 / RED**); (b) a digit sum `s_b(N) ≡ N mod (b−1)` (**congruence**); (c) an automatic/Thue–Morse
functional, which is eventually periodic in `N` or itself a congruence (Cobham); (d) the bit length
`= ⌊log₂ N⌋` (**slice (v)**). The additive (digit) representation is **multiplicatively inert**: by Gelfond's
equidistribution, digit statistics are asymptotically independent of the multiplicative structure (a digit
functional correlating with ω would refute Gelfond-type equidistribution). Carry structure of `N·a` for a
single `a` is `a·N`'s digits = magnitude + congruence. **Verdict: collapses.** Decisive check only if a
worker insists: AUC of digit-entropy / carry-count on matched pairs → 0.5 (predicted); run it once to retire
the family.

## C6 — Iterated / composed reciprocity with a growing conductor  ·  **COLLAPSES → hatch 2 (closed under composition)**

`higher-reciprocity.md`: every reciprocity symbol `(a|N)_m = f(N mod D)` for a fixed conductor `D`. The
coordinator's "composition of reciprocity steps with growing moduli" does not escape, because **the class of
congruence functions is closed under composition and products**: composing/multiplying symbols with
conductors `D_1, D_2, …` gives a function of `N mod lcm(D_i)` — still **hatch 2**, Dirichlet-blind. Growing
the conductor to `poly(n)` size only enlarges the modulus; `ω` is non-constant on every residue class of
every fixed/poly modulus. **Verdict: collapses.** This is worth one sentence in `known.md`: *hatch 2 is a
composition-closed class, so no finite scheme of reciprocity steps leaves it.*

## C7 — Number-field-sieve components in poly time  ·  **COLLAPSES → subexponential / hatch 1**

NFS and its relatives (QS, CFRAC) are **subexponential, not poly.** Their poly-time components (polynomial
selection, one lattice-sieve step) produce **relations** — congruences of squares `x² ≡ y² (mod N)` — whose
combination yields `gcd(x−y,N)` = **a split (hatch 1).** There is no poly-time ω-extraction in the sieve; its
whole content is "collect enough relations (subexp many) to split." **Verdict: collapses.** The smoothness-
of-`N`-derived-values idea lives here and is subexponential.

## C8 — LLL subset-sum on prime-logarithms ("count the support of `log N = Σ a_p log p`")  ·  **COLLAPSES → slice (v) / factoring**

`log N = Σ_{p|N} a_p log p`. Recovering `(a_p)` by LLL/subset-sum on the dictionary of prime-logs is exactly
the `real-arith.md` / `compressed-sensing.md` wall: the dictionary of primes up to `N` is **exponentially
large** (not poly), and solving the subset-sum **is** factoring. The sharpened form — *count the number of
nonzero terms ω without recovering the support* — is a clean restatement of the conjecture, **not** a
primitive: there is no known handle on "cardinality of the support" of a subset-sum that avoids the support
itself, and if there were it would already be hatch 4. **Verdict: collapses** (and the "count without
support" phrasing is the conjecture, flagged so it is not mistaken for progress).

## C9 — Igusa / local-zeta Poincaré series of an `N`-derived variety  ·  **COLLAPSES → pass-rate dichotomy**

The Poincaré series `P(t) = Σ_k #{x : f(x) ≡ 0 (mod N^k)} t^k` (Igusa local zeta over `ℤ/N`) is
**multiplicative** by CRT: `#{x : f(x)≡0 mod N} = ∏_{p|N} #{x : f(x)≡0 mod p^{e}}`. So any samplable statistic
of it is a **pass-rate** `∏_p dens_p` and falls under `semiprime-aks.md` Theorem 2.1's density dichotomy:
`≡1` (blind) or `2^{−Ω(n)}` (unsamplable). Root-counting mod `N` of `x²−1` gives `2^ω` — the `2^ω` wall; and
*finding* any nontrivial root is a split. **Verdict: collapses.** Root-/point-counting mod `N` is the
`semiprime-aks` pass-rate in disguise.

---

## §C-settle — PI pushback on C3 and C2, settled numerically

The PI (coordinator) challenged the two "survivors" that lean on continued-fraction / real-quadratic
structure. Both challenges are correct; **C3 and C2 are downgraded to collapsed**, leaving **C1 as the sole
strong survivor.** Checks in `ideas/round7-hatch4-settle.py` (`sympy`; ground truth used only to label).

### C3 — Dedekind sums are hatch 2 + magnitude (confirmed)

The PI's argument: Dedekind **reciprocity** `s(a,N) + s(N,a) = −¼ + (a/N + N/a + 1/(aN))/12` rearranges to
> `s(a,N) = [−¼ + (a/N + N/a + 1/(aN))/12]  −  s(N,a)`,

where the bracket is an **explicit rational in `a` and `N`** (pure magnitude / known-`a` arithmetic, slice
(v)) and `s(N,a)` is a Dedekind sum of **modulus `a`**, hence a **function of `N mod a`** (hatch 2). So the
one poly-computable handle of C3 is magnitude + congruence — the "quantization" is laundered hatch-2 data.
Verified:

```
 reciprocity exact (gcd(a,N)=1):  N=10403 True,  N=47053 True   (N=1155, a|N, is the non-coprime case)
 s(N,a) with a=12 for N, N+a, N+2a (same N mod a):  all equal = True   => s(N,a) = f(N mod a)
```

The `η`-invariant of the lens space `L(N,a)` **is** this Dedekind sum (up to normalization), so it dies with
it; the Alexander/Iwasawa route's mod-2 content is the Rédei matrix = `classgroup.md` (closed) and its
integral/Massey content needs the symbols `(p_i|p_j)` = a split. **C3 is dead across all three realizations.**

### C2 — the poly-accessible pieces of `ℚ(√N)` are magnitude (confirmed)

The PI's point: the CF **period of `√N` is `Θ(√N)` — exponential in `n`** — and the regulator `R_N` is known
only subexponentially (or under GRH / quantum), so the ω-relevant depth is unreachable in poly time. The
poly-computable pieces are (i) `⌊√N⌋` and the first `poly(n)` partial quotients — a function of the real
`√N` to `O(poly(n))` bits = **magnitude (slice (v))**; (ii) the negative-Pell / genus solvability condition =
the `classgroup` 2-rank (closed, prime-symmetric-or-split). There is **no poly-time piece that is neither
magnitude nor congruence nor classgroup.** Verified (full period, small `N`):

```
 N=10403    ω=2  period=2        (near a square: magnitude artifact, not ω)
 N=99141593 ω=2  period=715      (generic: ~√N scale)
 N=30030    ω=6  period=4
 N=9998000099 ω=2 period=2
```

Period length tracks **nearness-to-a-square (magnitude)**, not ω: ω=2 gives both period 2 and period 715. The
deep invariant `R_N`/`h` is not poly-computable, so even if it carried ω-signal it would be the regulator
analogue of the pass-rate trap (real but unsamplable). **C2 is dead in poly time.**

### Net

C1 stands; C3 and C2 fall. The round's honest constructive residue is **one** untested primitive — LLL
lattice-shape — plus the sharpened negative map: *every* CF/Diophantine/real-quadratic/topological-defect
handle the coordinator's brief named reduces to magnitude, congruence, `classgroup`, or a split, **except**
lattice reduction, whose non-generic power is the one thing still unpriced.

---

## Summary table

| id | candidate | claimed-outside via | verdict | decisive test |
|---|---|---|---|---|
| **C1** | **Coppersmith / LLL lattice shape** | non-generic; bit⊕magnitude entangled | **SURVIVES — rank 1 (assigned)** | GS profile / `λ_i` AUC on matched pairs, det-controlled; breach = AUC>½ with no factor |
| ~~C3~~ | ~~Dedekind sums / η-defect / Alexander~~ | — | **COLLAPSED (§C-settle) → hatch 2 + (v)** | reciprocity: `s(a,N)` = magnitude + `f(N mod a)` |
| ~~C2~~ | ~~real-quadratic regulator / Pell CF period~~ | — | **COLLAPSED (§C-settle) → (v) / classgroup** | poly pieces = magnitude; `R`/`h` not poly; neg-Pell = 2-rank |
| C4 | point-count mod `N` (Schoof analogue) | — | collapses → hatch 1 (split) | ℓ-torsion over `ℤ/N` splits |
| C5 | binary-carry / digit automata | — | collapses → hatch 2 / (v) | digit-entropy AUC → ½ |
| C6 | iterated reciprocity, growing conductor | — | collapses → hatch 2 (comp-closed) | `f(N mod lcm D_i)` |
| C7 | NFS poly components | — | collapses → subexp / split | relations = congruence of squares |
| C8 | LLL subset-sum on prime-logs | — | collapses → (v) / factoring | dictionary exp; = subset-sum |
| C9 | Igusa / local-zeta Poincaré series | — | collapses → pass-rate dichotomy | multiplicative ⇒ `∏_p dens_p` |

**The one-sentence state of play (post-§C-settle).** Every candidate that treats `N` as a *modulus* (C4, C9)
is split-or-pass-rate; every candidate that treats `N` as a *number via its digits or size* (C5, C8, and the
magnitude parts of C1/C2) is congruence-or-magnitude; the **continuation-defect** route (C3) is laundered
hatch-2 by Dedekind reciprocity and the **real-quadratic** route (C2) is magnitude-or-`classgroup`; so the
**only** genuinely new place to stand is where `N` is treated as a **geometric object through lattice
reduction (C1)** — the one operation the barrier's "representation boundary" never priced. That is the round-7
constructive output, now narrowed to a single primitive.

## Recommended next workers (constructive)

1. **LLL-shape probe (C1) — the one live probe.** Highest value; cheapest to run; the one non-generic
   P-primitive left unexamined. One worker, one PR: `work/lattice-shape/`. **[Assigned, round 7.]**
2. ~~Dedekind/η-defect probe (C3)~~ — **not needed**: settled dead in §C-settle (reciprocity ⇒ hatch 2 +
   magnitude). Record the negative in `known.md` rather than spending a worker.
3. ~~Real-quadratic invariant probe (C2)~~ — **not needed**: settled dead in §C-settle (poly pieces =
   magnitude; `R`/`h` not poly; neg-Pell = `classgroup`). Record the negative.

A clean **negative** on **C1** (together with the §C-settle negatives on C2/C3) would let `unified-barrier.md`
upgrade its guard-rail from "no hatch-4 primitive is *known*" to "the candidate families the brief named —
lattice reduction, Diophantine/CF approximation, quantized topological defects — are *also* accounted for,"
i.e. the representation boundary covers every known poly-time integer primitive, not just the
generic/congruence/magnitude ones. A **positive** on C1 is the project's first breach.

---

## Novelty note (for the literature thread)

- **Not novel (cited):** Coppersmith (small roots via LLL), LLL non-genericity (the standard counterpoint to
  generic-ring bounds), Dedekind sums & reciprocity (Rademacher), η-invariant of lens spaces
  (Atiyah–Patodi–Singer / Hirzebruch), arithmetic topology (Mazur, Morishita; primes-as-knots), real-quadratic
  regulator / Pell / CFRAC (Lagarias, Buchmann–Williams), Schoof, NFS, Igusa local zeta. All prior art.
- **New as stated:** (i) the explicit **six-part hatch-4 specification** and the observation that the barrier
  pre-empted slices (v),(vi) but **not lattice reduction or Diophantine/CF approximation**; (ii) the reframing
  of the hatch-4 target as a **count-scaled symmetric functional** (`≈ c·ω`, not `c^ω`, not rank-1) — the exact
  `semiprime-aks` §6 crack; (iii) **C1**'s separation of Coppersmith-the-root-finder (hatch 1) from the
  untested **lattice-shape invariant**, with a det-controlled decisive test; (iv) **C3**'s identification of
  the **Dedekind sum / η-defect** as the concrete poly-computable, non-multiplicative, quantized realization of
  that crack; (v) **C2**'s pointing at the **real** field `ℚ(√N)` (regulator/Pell) as distinct from the closed
  **imaginary** `Cl(−4N)`; (vi) the **composition-closure** disposal of growing-conductor reciprocity (C6).
- **Classification request:** `triage.md`/`known.md` — *"round 7 proposes three untested hatch-4 candidates
  (LLL lattice-shape, Dedekind/η quantized defect, real-quadratic regulator) and disposes of six (point-count,
  digits, iterated reciprocity, NFS, log-subset-sum, Igusa zeta) as known hatches; the live three are the
  lattice/Diophantine/topological-defect operations the representation boundary never priced
  (ideas/round7-hatch4.md)."*

*Cross-refs:* `work/unified-barrier.md` (model `𝒪`, Thm G, §4 representation boundary),
`work/jacobi-escape.md` (three hatches, `𝒪⁺`), `work/semiprime-aks.md` (§6 non-multiplicative crack, Thm 2.1
dichotomy), `work/real-arith.md` (magnitude), `work/classgroup.md` (imaginary `Cl(−4N)` closed),
`work/reciprocity.md` / `work/higher-reciprocity.md` (congruence class, Thm 2 divisor wall),
`ideas/round3.md` (A2 fourth invariant shape, C7 higher linking); `literature/known.md` §§2,3.3,6.
