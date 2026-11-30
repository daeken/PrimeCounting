# Fourier & Spectral Approaches to Counting Prime Factors

**Target.** Compute ω(N) = number of *distinct* prime factors of N (and where noted,
Ω(N) = number counted with multiplicity) in time poly(log N), given only N.

**Lens.** Characters of Z/NZ and (Z/NZ)\*, Gauss/Ramanujan sums, idempotents, the
DFT over Z/NZ, exponential sums, classical period/spectral structure, and Boolean
Fourier analysis of the bits of N.

**The central anchor.** The following quantities are all *exactly* `2^ω(N)` (for odd N):
the number of idempotents of Z/NZ, the number of solutions of `x² ≡ x (mod N)`, the
number of square roots of 1 mod N, and the size of the 2-torsion of (Z/NZ)\*. So "find
ω(N)" ≈ "count a `2^ω(N)`-sized spectral object." Every idea below is, at root, an
attempt to read that count *without* materializing the objects (which = factoring) and
*without* sampling a set of density `2^ω(N)/N` (which = exponential samples). Keep that
dichotomy in mind — it is the gravity well every approach falls into.

**Legend for obstruction type.**
- **[F]** secretly reduces to factoring (computing it efficiently would factor N).
- **[S]** needs exponentially many samples / exponential precision.
- **[C]** collapses to something factorization-*independent* (cheap but uninformative, e.g. a value depending only on N mod 4).
- **[?]** genuinely open / not obviously in F, S, or C — the ones worth real effort.

---

## 1. Quadratic Gauss-sum expansion of the sqrt-of-1 count

**Mechanism.** `#{x : x² ≡ 1 (mod N)} = 2^ω(N)` (odd N). Write it as a character sum:
`2^ω(N) = (1/N) Σ_{a=0}^{N-1} e_N(−a) · g(a;N)`, where `g(a;N) = Σ_x e_N(a x²)` is a
generalized quadratic Gauss sum and `e_N(t)=exp(2πi t/N)`. Each `g(a;N)` has a classical
closed form. The question is whether the *outer* sum over a has enough multiplicative /
reciprocity structure to be evaluated in closed form rather than term-by-term.

**Why it might be poly(log N).** Individual Gauss sums are computable in closed form in
poly(log N); if the sum over a telescopes or factors through a short reciprocity identity,
the whole thing could too. We are summing a *highly structured* sequence, not an arbitrary one.

**Most likely obstruction. [F]** The naive sum has N terms, and the clean closed form for
`Σ_a e_N(−a) g(a;N)` is exactly `2^ω(N)` — so any genuine shortcut *is* a factor-counting
algorithm. Expect the structure to resist closed form precisely because it would be too strong.

**Cheap first experiment.** For N up to ~10^5, compute the partial sums `S_M = (1/N) Σ_{a<M}`
and plot convergence toward `2^ω(N)`. Look for a divisor-indexed block structure in the
summand `e_N(−a)g(a;N)` (is it constant on residue classes mod each divisor?). If the summand
is constant on cosets of a subgroup whose index we can detect, that index leaks ω.

---

## 2. Ramanujan–Fourier series for ω (or Ω)

**Mechanism.** Many arithmetic functions have Ramanujan expansions `f(n) = Σ_q a_q c_q(n)`,
where `c_q(n) = Σ_{d | gcd(q,n)} d·μ(q/d)` is the Ramanujan sum. Crucially `c_q(N)` is
computable in poly(log N) *for each q* because it only needs `gcd(q,N)` (cheap!) and the
divisors of that gcd. Seek a Ramanujan–Fourier expansion of ω(N) or Ω(N) with explicitly
computable coefficients `a_q`.

**Why it might be poly(log N).** If a *finite* or rapidly-truncating exact identity
`ω(N) = Σ_{q≤Q} a_q c_q(N)` exists with Q = poly(log N), each term is cheap and we are done.
ω is additive and "simple," which is mild encouragement.

**Most likely obstruction. [?]/[S]** Known Ramanujan expansions (for σ/n, d(n), etc.) are
*infinite* with slowly decaying coefficients; truncation error for an integer-valued target
like ω may not shrink fast enough, and the coefficients `a_q` for ω may themselves encode
prime-indicator data that is expensive. But I do not see an immediate reduction to factoring
— **this is one of the more interesting open directions.**

**Cheap first experiment.** Numerically fit `a_q` by least squares from (N, ω(N)) data for
N ≤ 10^4 using the basis {c_q}. Inspect whether `a_q` decays and whether it is supported on
prime q (strongly suggestive) or primes powers. If `a_q ≈ 1/q·(prime indicator)`, that is a
red flag that we smuggled primality in; if `a_q` is smooth, keep going.

---

## 3. Spectrum of the unitary Cayley (gcd) graph of Z/NZ

**Mechanism.** The unitary Cayley graph `X_N` (vertices Z/NZ, edges when difference is a unit)
has eigenvalues exactly the Ramanujan sums `c_N(j)`, j = 0..N−1. Its number of *distinct*
eigenvalues equals d(N) (number of divisors), and eigenvalue multiplicities are divisor-indexed.
Spectral invariants of `X_N` thus encode the full divisor lattice — from which ω is read off
(ω = number of atoms of the divisor lattice).

**Why it might be poly(log N).** We never build the N-vertex graph; we manipulate its spectrum
symbolically. Moments `Tr(A^m) = Σ_j c_N(j)^m` might have closed forms. If a *small* number of
spectral moments pins down the multiplicity pattern, we win.

**Most likely obstruction. [F]** Low moments collapse: e.g. `Σ_j c_N(j)^2 = N·φ(N)`, so moment-2
hands us φ(N) — and computing φ(N) is *equivalent to factoring*. Higher moments likewise appear
to require the factorization to evaluate. Reading "number of atoms" from the spectrum is the hard step.

**Cheap first experiment.** Tabulate `Tr(A^m)` for small m and many N; check (via OEIS / symbolic
regression) whether any `Tr(A^m)` or combination has a closed form in N *alone* (independent of
factorization) — if so it is useless [C]; if every closed form needs φ or the factorization, that
is evidence of an [F] barrier. Specifically test whether any eigenvalue-*counting* functional
(not moment) is cheap.

---

## 4. Sparse-FFT recovery of the units-indicator power spectrum

**Mechanism.** Let `u(x) = 1` iff `gcd(x,N)=1`. Its DFT is `û(k) = c_N(k)` (Ramanujan sum), and
the power spectrum `|û(k)|²` has peaks located at multiples of the divisors of N. We can *sample*
u(x) at any x in poly(log N) (just a gcd). Sparse-FFT / compressed-sensing algorithms recover the
locations of large Fourier coefficients of a sampled signal in time ~ poly(sparsity, log N) —
*if* the spectrum is sparse. The peak locations are the divisors; their count/structure gives ω.

**Why it might be poly(log N).** Sparse FFT is a mature algorithmic toolkit with genuine
poly(log) runtimes when the signal is k-sparse. The divisor-structured spectrum is far from random.

**Most likely obstruction. [F]** The peak *locations* are precisely the divisors of N, so a
sparse-FFT that returns them has factored N. Also, `|û(k)|²` is generally *not* sparse (it is spread
over all multiples of every divisor), defeating the sparsity premise. The honest hope is that only
the *number* of peaks (not positions) comes out cheaply — but no sparse-FFT variant returns a count
without positions.

**Cheap first experiment.** Build `|c_N(k)|²` for N ≤ 10^4 and measure actual sparsity (count of
coefficients above ε·max). If effective sparsity grows like d(N) or 2^ω, sparse-FFT is in principle
applicable; if it grows polynomially in N, the premise fails. Separately: is there a transform under
which the divisor-peak pattern becomes a *count-readable* single feature (e.g., autocorrelation at lag 0)?

---

## 5. Jacobi-symbol / quadratic-character spectral rank

**Mechanism.** The 2-torsion of the character group of (Z/NZ)\* has rank ω(N) (odd N). We can
*evaluate* the Jacobi symbol `(a/N)` in poly(log N) via quadratic reciprocity — but that is only
**one** specific order-2 character. The full 2-torsion has `2^ω(N)` elements; the Jacobi symbol is
a single nonprincipal one (times products). Idea: generate "enough" cheaply-evaluable order-2
characters to estimate the rank of the span.

**Why it might be poly(log N).** Jacobi symbols are cheap; if we could cheaply name a *spanning set*
of the quadratic-character group and test linear (in)dependence over F_2, the dimension = ω.

**Most likely obstruction. [F]** The other `2^ω−1` quadratic characters are the symbols `(·/d)` for
divisors d|N — naming even one nontrivial independent one requires knowing a divisor. Reciprocity only
gives `(·/N)` and its "global" relatives, which span a rank-1 (or O(1)) subspace, not the full ω-rank.

**Cheap first experiment.** For N = p·q, verify that every order-2 character you can *write down
without knowing p,q* lies in the O(1)-dimensional span generated by `(·/N)` and the characters mod
small conductors — i.e. confirm the barrier concretely, and quantify exactly which quadratic characters
*are* cheap (map the "cheap quadratic character subgroup"). If that subgroup ever has rank > O(1), ω leaks.

---

## 6. Gauss-sum magnitude of the Jacobi-symbol character (squarefree detector)

**Mechanism.** For a Dirichlet character χ mod N, the Gauss sum `G(χ)=Σ_x χ(x)e_N(x)` has
`|G(χ)| = √(conductor of χ)` when χ is primitive, and a known degenerate value otherwise. Apply to
the Jacobi-symbol character `χ(·)=(·/N)`: `|G(χ)|²` reveals the *conductor*, which is the squarefree
kernel's size — i.e. it detects the squarefree part of N. Squarefree-ness and the radical rad(N) relate
directly to ω (ω(N)=ω(rad(N))).

**Why it might be poly(log N).** `G(χ)` is a single length-N exponential sum; if the Jacobi-symbol
character's Gauss sum has a reciprocity-style closed form (as the pure quadratic Gauss sum does),
`|G|²` and hence the conductor could be read cheaply.

**Most likely obstruction. [C]/[F]** The pure quadratic Gauss sum `Σ e_N(x²)` has value depending only
on `N mod 4` — totally factorization-blind [C]. The Jacobi-symbol Gauss sum is more informative but
its clean evaluation again tends to require knowing whether N is squarefree, which is itself a believed-hard
problem tightly coupled to factoring [F]. Still, the *squarefree-kernel* angle is a slightly different
target than factoring outright.

**Cheap first experiment.** Compute `G((·/N))` directly for N ≤ 10^4; check empirically whether `|G|²`
equals rad(N), the squarefree part, or something factorization-blind. If it tracks rad(N), investigate
whether `G` admits a reciprocity recursion (à la quadratic Gauss sums) that avoids the N-term sum.

---

## 7. Classical period-structure of a^x mod N (Shor, declassicalized)

**Mechanism.** Shor finds `ord_N(a)` via the QFT peak structure of the sequence `s(x)=a^x mod N`.
The *multiplicative* structure `(Z/NZ)\* ≅ ∏ C_{p_i^{e_i}−...}` has a number of primary cyclic factors
tied to ω. Rather than factor, extract *only* a spectral summary of `s(x)` that correlates with ω —
e.g. the number of dominant frequency clusters, or the rank of the period lattice of several
`a_i^x mod N`.

**Why it might be poly(log N).** We can evaluate `s(x)` cheaply. If a *coarse* spectral statistic
(not the exact period) suffices for ω, we avoid the quantum advantage requirement.

**Most likely obstruction. [S]** The QFT peak of `s(x)` is sharp only over a superposition of all x;
classically, estimating it from samples of a sequence with period ~ λ(N) (Carmichael, possibly ~N)
needs ~period-many samples to resolve. The spectral peaks sit at `k/period` with period unknown and large → [S], exactly the wall Shor's quantumness vaults.

**Cheap first experiment.** For N ≤ 10^4, compute the *empirical* periodogram of `a^x mod N` from T
samples; measure how T must scale with N to make the "number of resolved peaks" stabilize. If T must
grow ~ linearly in N, the sampling barrier is confirmed; if poly(log N) samples already expose a
ω-correlated feature, that is a breakthrough signal.

---

## 8. Spectral moments of the multiplication operator / idempotent trace

**Mechanism.** Idempotents of Z/NZ number `2^ω(N)`. The map `T: x ↦ x² (mod N)` on the N-point space
has the idempotents (and fixed points of `x↦x²`) as part of its fixed set; more precisely the number
of fixed points of `x↦x²` is `∏(1+gcd(2,...))`-type multiplicative count. Consider the permutation/
functional-graph operator for `x↦x²` and its spectral trace `Tr(T^m)` = number of x with `x^{2^m} ≡ x`.
These counts are multiplicative and encode prime-power data.

**Why it might be poly(log N).** `Tr(T^m)` is a solution-count of `x^{2^m}−x ≡ 0`; if some combination
of these counts is cheaply computable (via a character-sum closed form) and isolates ω, we win.

**Most likely obstruction. [F]** Counting roots of `x^k − x mod N` is multiplicative with per-prime
factors depending on `gcd(k, p−1)` etc.; assembling ω from them needs the factorization. The solution
counts themselves are the hard objects (root-counting mod composite ≈ factoring).

**Cheap first experiment.** Tabulate `#{x : x^{2^m} ≡ x mod N}` for small m, many N; regress against ω,
Ω, d(N). Check whether the *generating function* `Σ_m (count) z^m` has a closed form avoiding factorization.
Any closed form that is factorization-blind is [C]; any that needs it confirms [F].

---

## 9. Mellin / contour extraction from a local Euler factor

**Mechanism.** `ω(N) = Σ_{p|N} 1`. Encode via `F(s) = Σ_{p|N} p^{-s}` with `ω(N)=lim_{s→0}F(s)`, or via
the "radical zeta" `ζ_N(s)=∏_{p|N}(1−p^{-s})^{-1}`. A Fourier/Mellin inversion against the von Mangoldt
data `Σ_{d|N} Λ(d) = log N` and `Σ_{p^k || N} = Ω` aims to isolate the *distinct-prime* count by a contour
integral that suppresses multiplicities.

**Why it might be poly(log N).** `log N` and various `Σ_{d|N}`-type sums *look* global; if a Perron-style
integral picks out ω from an N-indexed generating series evaluated by a short exponential sum, cheap in principle.

**Most likely obstruction. [F]** Every Dirichlet series here must be *evaluated at N's own primes* to yield
ω(N); that evaluation is the factorization. `Σ_{d|N}Λ(d)=log N` is cheap but gives only log N, not ω — the
multiplicity-stripping step is exactly where the factorization re-enters.

**Cheap first experiment.** Confirm the "collapse": verify numerically that the cheap global sums (`log N`,
`Σ_{d|N} μ(d)`, etc.) depend only on data you can compute without factoring (and hence can't separate, say,
`N=p²` from `N=pq` with the same log) — mapping precisely *which* arithmetic functionals are cheap vs. factoring-hard clarifies the frontier for the whole team.

---

## 10. Boolean/Walsh–Fourier analysis of ω as a function of the bits of N

**Mechanism.** View ω(N) as a function `f: {0,1}^n → ℤ` of the n = log₂N bits of N. Study its
Walsh–Fourier spectrum: degree, noise sensitivity, Fourier concentration. A *low-degree* or
*junta-like* f would be poly-time computable; measuring the spectrum tests how far from that ω is.

**Why it might be poly(log N).** This is primarily a **hardness-evidence** tool: if ω's Boolean
spectrum is provably spread (high noise sensitivity, no low-degree approximation), that is concrete
evidence *against* P-membership — valuable for the "is it NOT in P" branch of the project.

**Most likely obstruction. [?]** Not an algorithm but a diagnostic; the risk is that spectral spread
is hard to prove rigorously (only empirical over sampled N). Still genuinely informative either way.

**Cheap first experiment.** Sample N in a dyadic window `[2^n, 2^{n+1})`, compute empirical
noise-sensitivity `NS_δ(ω mod 2)` and the low-degree (Walsh) approximation error vs degree. Compare to a
known-hard function (e.g. the factoring-parity) and to an easy one (e.g. N mod 3). Flat high sensitivity = hardness evidence.

---

## 11. Theta / modular-form coefficient probes

**Mechanism.** Coefficients of modular forms are multiplicative and encode arithmetic of N:
e.g. `r_k(N)` (representations as k squares) has closed forms in divisor sums; `θ(z)^k` has Fourier
coefficients `r_k(N)`. Seek a modular/theta quantity computable at N via a *short* exponential sum
whose value exposes ω rather than the full divisor sum.

**Why it might be poly(log N).** Theta values and some form coefficients admit rapidly converging
series / functional equations; if a form's N-th coefficient were cheaply computable *and* a function of ω, done.

**Most likely obstruction. [F]/[C]** Multiplicative form coefficients give divisor-sum data (σ-type),
from which extracting ω needs the factorization [F]; the cheaply-computable theta *values* (via the
functional equation) tend to depend on N mod small moduli only [C]. The N-th Fourier coefficient is not
generally cheap without the q-expansion up to N.

**Cheap first experiment.** For a weight-2 Eisenstein/CM form with multiplicative `a_N`, test whether
`a_N` (or a ratio stripping σ) correlates with ω; and whether any theta *value* at a CM point computed via
the functional equation carries factorization data or only congruence data.

---

## 12. Autocorrelation / Parseval route to a 2^ω-valued statistic

**Mechanism.** By Parseval, `Σ_k |û(k)|² = N·Σ_x u(x)² = N·φ(N)`. More refined: build a function g whose
*self-correlation at a structured lag set* equals a `2^ω`-valued count (e.g. correlate the sqrt-of-1
indicator with shifts). If a single autocorrelation value equals `2^ω(N)` and is cheaply samplable, win.

**Why it might be poly(log N).** Autocorrelations are averages; averages are estimable by sampling —
*if* the target is not exponentially small relative to the noise.

**Most likely obstruction. [S]/[F]** The clean `2^ω`-valued statistics are averages over density-`2^ω/N`
sets (sqrt-of-1 solutions) → exponential samples [S]; the cheap Parseval statistic gives `φ(N)` → factoring [F].
Need a statistic that is both `2^ω`-sensitive *and* heavy-weight — the crux of the whole problem.

**Cheap first experiment.** Enumerate candidate "heavy" functions g (indicators of unions of
cosets we can describe cheaply) and compute, over N ≤ 10^4, which autocorrelation values track `2^ω`
while having density bounded below by 1/poly. Finding *any* such g would be a real advance; cataloguing
the failures sharpens the [S]/[F] boundary.

---

## 13. "Cheap-character subgroup" mapping (meta-lemma, supports #5/#6)

**Mechanism.** Precisely characterize the subgroup `H ≤ \widehat{(Z/NZ)^*}` of Dirichlet characters
mod N that are *evaluable in poly(log N) without factoring* (Jacobi symbols, characters of small
conductor, their products). The 2-torsion rank *of H* is cheaply computable; compare to ω = rank of full
2-torsion. The gap = what factoring buys.

**Why it might be poly(log N).** It is a clean structural question with a definite answer; if ever
`rank₂(H) = ω(N)` for a nontrivial family of N, those N get a poly-time ω.

**Most likely obstruction. [F]** Expected answer: `rank₂(H) = O(1)`, independent of ω. But *proving*
this characterizes exactly why spectral/character routes stall — a publishable negative lemma and a
guardrail for the team.

**Cheap first experiment.** Enumerate all poly(log N)-evaluable quadratic characters for small N
(Jacobi symbol, symbols mod small primes, products) and compute the F_2-rank of their span vs ω. If the
rank is always O(1), formalize; if it ever exceeds O(1), chase hard.

---

## 14. Spectral-gap / expander test on the gcd graph for an ω-threshold

**Mechanism.** The algebraic connectivity and higher spectral gaps of `X_N` (idea #3's graph) depend on
N's divisor structure. Rather than full spectrum, test a single *threshold* invariant (e.g. second-largest
|eigenvalue|, or the number of eigenvalues above a cutoff) that is monotone in ω. Estimate it via a few
matrix-vector products with the (implicitly defined, circulant) adjacency — circulant mat-vec is one FFT,
but here we want to avoid the full-length FFT and use the Ramanujan-sum closed form.

**Why it might be poly(log N).** Circulant eigenvalues are given in closed form by `c_N(k)`; a cleverly
chosen *spectral projector* might count eigenvalues in a band without enumerating k.

**Most likely obstruction. [F]** Counting eigenvalues of `X_N` in a band = counting divisors with a given
`c_N`-value = divisor-structure = factoring. Eigenvalue *band-counting* is as hard as the divisor lattice.

**Cheap first experiment.** For N ≤ 10^4, compute the exact eigenvalue multiset `{c_N(k)}`, pick several
band thresholds, and check whether any band-count is a clean monotone function of ω with a closed form in
N alone (→ would be cheap and useful!) vs. requiring factorization. This directly tests whether *any*
single spectral threshold escapes the [F] trap.

---

## Recurring obstructions (the gravity well)

Three walls recur; classifying each idea against them is itself a project deliverable:

1. **The 2^ω objects are low-density.** Everything that *equals* `2^ω(N)` (idempotents, sqrt-of-1,
   2-torsion) lives in a set of density `2^ω/N`. Reading it by sampling ⇒ exponential samples **[S]**.
2. **The cheap global statistics collapse to φ(N) or to congruence data.** Parseval/moment routes land on
   `φ(N)` (⇒ factoring **[F]**) or on values depending only on `N mod (small)` (**[C]**, useless).
3. **Locating structure = factoring.** Any method that returns *where* the spectral peaks / idempotents /
   quadratic characters sit has, by construction, found divisors **[F]**.

**The one escape hatch worth hunting:** a functional that is simultaneously (a) `2^ω`-sensitive,
(b) heavy-weight (density ≥ 1/poly, so samplable), and (c) factorization-*independent* to evaluate. Ideas
**#2 (Ramanujan–Fourier)** and **#12 (heavy autocorrelation)** are the only ones not yet provably trapped;
**#10 (Boolean spectrum)** and **#13 (cheap-character subgroup)** produce rigorous hardness evidence for the
"not in P" branch even if they do not yield an algorithm.

## Suggested triage for the solver agents

- **Highest upside, not yet trapped:** #2, #12.
- **Sharpest negative lemmas (publishable either way):** #13, #10, #3/#14 (the φ(N)-collapse made rigorous).
- **Good barrier-mapping / dead-end confirmation:** #1, #4, #5, #6, #8, #9, #11 — each pins a different
  spectral invariant to the [F]/[S]/[C] wall, which collectively *characterizes* why spectral methods stall
  (valuable for a conditional "ω ∉ P unless factoring ∈ P"-style argument).

*All density/collapse claims above are stated for odd N; the prime 2 contributes an O(1) correction
throughout and should be handled separately in any formalization.*
