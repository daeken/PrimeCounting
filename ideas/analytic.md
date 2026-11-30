# Candidate approaches — analytic & logarithmic lens

**Target.** Compute, in time polynomial in `log N`, one of:

- **Ω(N)** — the number of prime factors of `N` *with multiplicity* (`Ω(12) = 3`, from `2·2·3`), or
- **ω(N)** — the number of *distinct* prime factors (`ω(12) = 2`).

Each idea below states which it attacks. These are **additive** functions: `Ω(N) = Σ_{p^a‖N} a` and `ω(N) = Σ_{p|N} 1`. That additivity is the whole temptation — `log N = Σ a_i log p_i` is the *same linear combination of the prime data* that `Ω` sums with unit weights, so `Ω` is a "flattened logarithm." Every analytic idea here is, at bottom, an attempt to read that exponent vector off some transform of `N` without enumerating the primes.

This document is **breadth, not depth**: 13 distinct candidate mechanisms, each with (a) the mechanism, (b) why it *might* run in `poly(log N)`, (c) the most likely obstruction, (d) a cheap first experiment or lemma. I have deliberately kept known-dead directions in (as calibration), clearly marked.

---

## Why there is any hope at all: the reciprocity precedent

The single best reason not to dismiss this project outright is that **several non-trivial multiplicative quantities about `N` are already computable in `poly(log N)` *without* knowing the factorization of `N`:**

- The **Jacobi symbol** `(a | N)` — via quadratic reciprocity, in `O(log²N)`, with no factoring.
- **Quadratic Gauss sums** `Σ_{x mod N} e(x²/N)` and the general `Σ_x e((ax²+bx)/N)` — via the Landsberg–Schaar reciprocity / Gauss's evaluation, in `poly(log N)`, no factoring.
- **Kronecker/Jacobi symbols as characters**, class-number *congruences*, etc.

So "any multiplicative-looking invariant of `N` must cost as much as factoring" is **false**. The open question this project really asks is: *is `Ω` (or `ω`, or `λ`, or `μ`) on the "reciprocity-reachable" side of the line with the Jacobi symbol, or on the "factoring-hard" side?* Most of the ideas below are structured attempts to find a reciprocity, a fast transform, or an analytic identity that lands `Ω`/`ω` on the reachable side.

## The recurring wall (read this before the ideas)

Nearly every naive analytic attack collapses into one of two shapes. Recognizing them early saves weeks.

- **Wall A — "summatory, not pointwise."** Dirichlet series, Perron's formula, explicit formulas, and the circle method all natively produce `Σ_{n ≤ x} f(n)`, an *average over many `n`*. Recovering a single value `f(N)` from the average requires differencing at `N`, which costs you the individual terms — i.e. the factorization. *[Correction 2026-11-30 (audit C1–C4; [`rerun-merged.md`](rerun-merged.md) §3.5): differencing an exact summatory count does give a pointwise value, e.g. d(N) = D(N) − D(N − 1) with D(x) = Σ_{k≤x} ⌊x/k⌋, and it does not need the factorization. The obstruction is the cost of computing D exactly (best known about x^{1/3}), not missing information.]*
- **Wall B — "collapses to a divisor sum / needs the prime basis."** Exact identities for `Ω(N)`, `ω(N)`, `μ(N)` as `Σ_{d|N} g(d)`, or as `Σ_t (character sum)`, when you push the evaluation through, re-express themselves as a sum over the **divisors of `N`** (which you don't have) or over **all primes up to `√N`** (exponentially many in `log N`).

An idea is only interesting insofar as it has a *specific, named reason* to dodge both walls. I flag which wall each idea must beat.

---

## 1. Dirichlet-series / Mellin pointwise extraction  *(baseline — expected to hit Wall A)*

**Mechanism.** `Ω` has Dirichlet series `Σ_n Ω(n) n^{-s} = ζ(s)·P̃(s)`, where `P̃(s) = Σ_{p,k≥1} p^{-ks}` is the prime-power zeta. For `ω`, replace `P̃` by `Σ_p p^{-s}`. Perron's formula inverts this to a contour integral.

**Poly-time hope.** `ζ(s)` and `P̃(s)` are individually evaluable to high precision cheaply; if the contour integral localized to a single `N`, each evaluation is `poly(log N)`.

**Most likely obstruction.** Pure **Wall A**: Perron gives `Σ_{n≤x} Ω(n) = x log log x + Bx + o(x)` (Hardy–Ramanujan / Mertens), an average whose smooth main term is `log log N` and whose *entire arithmetic content is the error term*. There is no contour that isolates `n = N` without reintroducing `Σ_{d|N}`.

**First experiment.** Numerically confirm that the best pointwise bound from the explicit formula for `Σ_{n≤x}Ω(n)` differenced at `N` is weaker than `±1` for `N ~ 10^6` — i.e. you literally cannot round to the integer `Ω(N)`. One afternoon in Python/mpmath. *Purpose: calibrate the team's intuition for Wall A before anyone sinks time into contour cleverness.*

---

## 2. `log N` as an integer relation among `{log p}`; LLL/PSLQ exponent recovery

**Mechanism.** `log N = Σ_i a_i log p_i` exactly, with `a_i = v_{p_i}(N) ≥ 0` and `Ω(N) = Σ a_i`. Integer-relation algorithms (PSLQ, LLL) find the integer vector `(a_i, -1)` annihilating the real vector `(log p_1, …, log p_m, log N)` in time polynomial in `m` and the working precision.

**Poly-time hope.** PSLQ's cost is polynomial in the **basis size `m`** and the **bit-precision**. Baker's theorem (idea 3) guarantees the needed precision is only `poly(log N, m)`. So *if a small `m` sufficed*, this would win.

**Most likely obstruction.** **Wall B (prime basis).** The prime factors can be anywhere up to `√N`, so an honest basis needs `m ≈ π(√N) ~ √N / log N` logarithms — exponential in `log N`. This is **trial division wearing an analytic costume**: the real number `log N` already "contains" the answer, but reading it out requires pre-committing to the candidate primes.

**First experiment.** Run PSLQ on `(log 2, log 3, …, log p_m, log N)` for `N` built from small primes. Verify it recovers `(a_i)` exactly, then plot **required precision vs. largest prime factor** and **wall-clock vs. `m`**. Confirms the cost is entirely in `m`, pinning the hardness to basis size, not precision. *This cleanly separates "where the hardness is NOT" (precision) from "where it is" (combinatorial choice of primes) and should guide every other idea.*

---

## 3. Linear forms in logarithms (Baker) as a *precision budget*, not an algorithm

**Mechanism.** Baker's theorem gives effective lower bounds `|Σ a_i log p_i − log N| > exp(−C · poly(log N, log max|a_i|, m))` whenever the form is nonzero. Here the true form is *exactly zero*; Baker tells you how many digits distinguish the true factorization from any near-miss.

**Poly-time hope.** Not an algorithm on its own — a **meta-result** that the *precision* needed anywhere in the log-relation program is polynomial. It removes "irrational-number precision blowup" from the list of worries.

**Most likely obstruction.** It says nothing about *search*; it certifies that if you had a candidate exponent vector you could verify it cheaply. Verification ≠ discovery.

**First experiment.** No experiment; it's a lemma to *state and cite* so the team stops worrying about precision and focuses on the combinatorial/transform core. (Write it into the shared assumptions.)

---

## 4. Ramanujan-sum / additive-character divisor detection, summed over primes analytically

**Mechanism.** For prime `p`, the Ramanujan sum `c_p(N) = Σ_{t=1}^{p-1} e(tN/p) = p−1` if `p | N`, else `−1`. Hence
`Σ_{p ≤ X} c_p(N)/p = (# prime factors of N that are ≤ X) − Σ_{p≤X} 1/p + O(1)`,
so `ω(N) = Σ_{p≤√N} c_p(N)/p + Σ_{p≤√N} 1/p (+ large-prime correction)`. The detector `c_p(N)/p` is a one-line exponential sum per prime.

**Poly-time hope.** `Σ_{p≤X} e(tN/p)`-type sums over primes are exactly the objects **Vinogradov's method** and modern bilinear/`L`-function techniques estimate with square-root cancellation. If the *full* weighted sum `Σ_p c_p(N)/p` had a closed analytic evaluation (via an `L`-function twisted by an additive character), you'd bypass prime enumeration.

**Most likely obstruction.** The analytic machinery delivers the sum only up to an error of size `~ (signal)`: the `p | N` terms contribute `O(ω(N))` total, while the cancellation error over `~√N/log N` primes is of comparable or larger order. **Signal drowns in the square-root noise** — the methods estimate the *average* behavior (Wall A in disguise) and cannot resolve the `O(log log N)` integer.

**First experiment.** Compute `S(X) = Σ_{p≤X} c_p(N)/p + Σ_{p≤X}1/p` for random `N` with known `ω`, and plot `S(X)` vs. `X`. Watch whether it converges to `ω(N)` faster than `X → √N` (it won't, but the *shape* of the convergence tells you exactly how much cancellation you'd need to manufacture). Cheap, and directly measures the signal-to-noise barrier any analytic speedup must beat.

---

## 5. Hunt for a factor-count-sensitive exponential sum with its *own* reciprocity  *(backbone bet)*

**Mechanism.** Generalize the Gauss-sum precedent. Quadratic Gauss sums `G_2(N) = Σ_x e(x²/N)` are poly-time by reciprocity but are *blind to `ω`* (`|G_2(N)| = √N` always; the phase depends only on `N mod 4`). Seek a sum `F(N) = Σ_{x mod N} e(φ(x)/N)` with a polynomial/rational `φ` such that (i) `F` satisfies a reciprocity/transformation trading modulus `N` for a smaller modulus, **and** (ii) `F(N)` genuinely depends on `ω(N)` or `Ω(N)` (e.g. via a multiplicative factorization `F(N) = ∏_{p^k‖N} F_local(p^k)` that does *not* collapse in magnitude).

**Poly-time hope.** This is the *direct generalization of the only known escape hatch*. Cubic/quartic Gauss sums, Salié sums, Kloosterman sums all have partial reciprocity/multiplicativity; one of them might retain factor-count information in a recoverable scalar (modulus of the sum, or its value mod a small prime).

**Most likely obstruction.** CRT multiplicativity `F(N) = ∏ F(p^k)` means `F(N)` is a *product*, and a single complex scalar cannot reveal how many factors a product has (the number of factors is not a continuous functional of the product). You need the product to leave a **rank-like fingerprint** (e.g. a determinant whose size grows with the number of factors), not just a magnitude.

**First experiment.** Tabulate `|F(N)|` and `arg F(N)` for `F ∈ {cubic Gauss, quartic Gauss, Salié, Kloosterman K(1,1;N)}` across `N` with controlled `ω`. Regress any observable scalar against `ω(N)`. If *any* scalar correlates with `ω` beyond the `N mod small` dependence, that is the single most important lead in the whole project. ~1 day of computation.

---

## 6. Count idempotents / square-roots of 1 via quadratic character sums  *(concrete, implementable; watch Wall B appear)*

**Mechanism.** The ring `ℤ/Nℤ` has **exactly `2^{ω(N)}` idempotents** (solutions of `x² ≡ x`), one `{0,1}` per local factor by CRT — so `ω(N) = log₂ #{x : x² ≡ x mod N}`. Write the count as a character sum:
`#{x : x²≡x} = (1/N) Σ_{t=0}^{N−1} Σ_{x=0}^{N−1} e(t(x²−x)/N) = (1/N) Σ_t G(t)`,
where each `G(t) = Σ_x e((tx² − tx)/N)` is a **generalized quadratic Gauss sum**, evaluable in `poly(log N)` per `t` by reciprocity.

**Poly-time hope.** Every *inner* object `G(t)` is cheap. If the *outer* sum over `t` could be compressed — e.g. because `G(t)` depends only on `gcd(t, N)` and a few residues — the whole count might be `poly(log N)`.

**Most likely obstruction.** **Wall B, in its purest form.** `G(t)` indeed depends essentially on `gcd(t, N) = d`, so `Σ_t G(t) = Σ_{d | N} (#t with gcd=d)·G_d` — an explicit **sum over the divisors of `N`**. Evaluating it *is* enumerating divisors. **This idea is valuable precisely because it makes the factoring-equivalence visible and exact**, giving the team a clean theorem of the form "this analytic route = factoring."

**First experiment.** Implement the Gauss-sum evaluation of `#idempotents`, and *instrument it* to print the `gcd(t,N)` histogram. You will literally watch the divisors of `N` materialize. Confirms the barrier and produces a quotable reduction. Also: this is a correct, fast **primality/prime-power detector** as a byproduct (`ω=1`), which may be independently useful.

---

## 7. Liouville `λ(N) = (−1)^{Ω(N)}` → `Ω(N) mod 2` via `ζ(2s)/ζ(s)`

**Mechanism.** `Σ_n λ(n) n^{-s} = ζ(2s)/ζ(s)`. A single bit of the target — `Ω(N) mod 2` — equals `[λ(N) = −1]`. Even one reliably-computable bit of `Ω` would be a landmark.

**Poly-time hope.** `ζ(2s)/ζ(s)` is cheap to evaluate; `λ` is completely multiplicative, so any sub-exponential handle on `λ(N)` recurses beautifully.

**Most likely obstruction.** **Wall A** for the direct route (explicit formula gives `Σ_{n≤x} λ(n) ≈` zeta-zero sum, an average). Worse, a pointwise poly-time `λ(N)` is **widely believed as hard as factoring**: `λ` combined with multiplicativity and the ability to test squares would unravel factor parity, and no method short of factoring is known. **Flag: this idea, if it worked, would almost certainly yield factoring.** Keep it as a *bit-extraction* target to stress-test other mechanisms, not a standalone bet.

**First experiment.** Check whether any of the *other* ideas (5, 8, 11) that produce a scalar can at least reproduce the single bit `λ(N)` correctly across a test set. `λ`-agreement is a cheap, discriminating unit test: an approach that can't even get `Ω mod 2` is not secretly computing `Ω`.

---

## 8. Theta / modular reciprocity: an "AGM for factoring"  *(structural moonshot)*

**Mechanism.** Jacobi theta functions satisfy `θ(−1/z) = √(z/i)·θ(z)` — a reciprocity trading a "hard" argument for an "easy" one, exactly the structure that makes the arithmetic–geometric mean compute elliptic integrals in `O(log(1/ε))`, and that makes Gauss sums cheap. Seek a **theta-like generating object attached to the divisor/factor structure of `N`** whose modular transformation trades the direction "sum over divisors of `N`" (hard) for "sum over divisors of something smaller" (easy), iterating down like a continued-fraction / AGM descent.

**Poly-time hope.** Descents of AGM/Landen type are the *paradigm* of `poly(log)` analytic algorithms. If factor-counting admits any self-similar reciprocity, this is where a genuinely new poly-time algorithm would come from.

**Most likely obstruction.** The divisor structure of `N` has **no known modular/automorphic symmetry that lowers `N`**. Theta reciprocity lowers the *imaginary part of a period*, not the *arithmetic size of a modulus*. The bet requires discovering a symmetry that very likely does not exist — but the payoff is the entire conjecture.

**First experiment.** Literature/structure scan (not compute): catalog every known reciprocity law (quadratic/cubic/quartic residues, Gauss/Kloosterman sum reciprocity, Dedekind-eta transformation, Landsberg–Schaar) and tabulate *what each one lowers* (modulus? period? conductor?). The goal is a single table answering "does any known reciprocity reduce the arithmetic size of the modulus?" If the honest answer is "none," that is itself a strong structural obstruction worth writing down; if there's a gap, it's the lead. ~2 days of reading, high information value.

---

## 9. Smoothness-first recursion: an analytic `B`-smoothness oracle in log-scale

**Mechanism.** `Ω` is easy *if* `N` is `B`-smooth for small `B` (sieve out small primes, `Ω` is then additive over the found factors plus `Ω` of the cofactor). Idea: build an **analytic smoothness tester** — a statistic `T_B(N)` (e.g. a short character sum or an evaluation of `∏_{p≤B}(1 − χ_p)`-type object) that reports the `B`-smooth part's `Ω` without trial-dividing each prime — then recurse on the cofactor.

**Poly-time hope.** If `T_B` costs `poly(log N, B)` and each recursion strips a constant fraction of `log N`, the whole thing is poly. Smoothness is where analytic number theory (Dickman `ρ`, Selberg–Delange) is strongest.

**Most likely obstruction.** The cofactor after removing small primes can be a product of two large primes (an RSA number), where `Ω = 2` but *no* small-prime structure exists to recurse on — detecting `Ω` of a large semiprime **is** the factoring-hard core. Any `T_B` that resolved it would factor RSA. **Flag: reduces to factoring on the hard instances.**

**First experiment.** Quantify the win honestly: for `N` in a test set, compute how much of `Ω(N)` is captured by primes `≤ B` as a function of `B` (this is just Mertens/Dickman statistics), to see the *distribution* of residual difficulty. Tells you what fraction of inputs are "easy" and localizes the hardness to large-semiprime cofactors — useful for scoping, not a path to worst-case `P`.

---

## 10. Spectral / rank reading of `ℤ/Nℤ`: `ω` as a count of maximal ideals

**Mechanism.** `ℤ/Nℤ` has exactly `ω(N)` maximal ideals; `(ℤ/Nℤ)^*` has 2-rank `= ω(N)` (for odd `N`, `#{x: x²≡1} = 2^{ω}`). Both are **rank/dimension invariants**, which — unlike magnitudes (idea 5) — *can* in principle be read from a spectrum or a determinant that grows with the number of factors. Seek a matrix `M(N)` of size `poly(log N)` whose rank, nullity, or number of distinct eigenvalues equals `ω(N)`.

**Poly-time hope.** Ranks and characteristic polynomials of `poly(log N)`-sized matrices are poly-time. This is the one invariant-*type* (rank, not scalar magnitude) that could survive CRT without collapsing — the number of factors is genuinely a rank.

**Most likely obstruction.** Every natural `M(N)` built from `N` alone (circulant of the additive characters, the multiplication table, DFT matrix mod `N`) has size `N`, not `log N`; compressing it to `poly(log N)` while preserving the maximal-ideal count seems to require already knowing the local factors. **Wall B** returns as "the small matrix doesn't exist without the factorization."

**First experiment.** Take the `N×N` DFT matrix mod `N` (or the Cayley table of `ℤ/Nℤ`), compute the spectral quantity that equals `ω(N)` (e.g. number of distinct eigenvalue-blocks under CRT), and then **search for a low-dimensional invariant subspace** generated by `poly(log N)` cheaply-constructible vectors that exposes the same count. Even a *heuristic* `log`-sized construction that tracks `ω` on test data would be a breakthrough lead. Start at `N ≤ 10^4` where full spectra are computable.

---

## 11. Hurwitz-zeta / Dirichlet-`L` conductor reading

**Mechanism.** Encode `N` as a modulus: the Dirichlet characters mod `N` factor through `(ℤ/Nℤ)^*`, and the **number of primes ramifying / dividing the conductor is `ω(N)`**. The `L`-function `L(s, χ)` for the principal character mod `N` is `ζ(s)·∏_{p|N}(1 − p^{-s})` — the finite Euler product `∏_{p|N}(1−p^{-s})` has *exactly `ω(N)` factors*.

**Poly-time hope.** If `∏_{p|N}(1−p^{-s})` (equivalently `ζ(s)/L(s,χ₀ mod N)`, or `φ`-related ratios) could be evaluated at a chosen `s` **and then "un-multiplied" to count its factors**, you'd read `ω` off an `L`-value. `L(s,χ₀)` is cheap via `ζ` and the Euler factors *if you know the primes*…

**Most likely obstruction.** …which is the catch: evaluating `∏_{p|N}(1−p^{-s})` requires the primes `p|N` (Wall B). The *value* `φ(N)/N = ∏_{p|N}(1−1/p)` is a single real number from which you cannot count factors (idea 5's collapse). Computing `φ(N)` itself is **equivalent to factoring `N`** (classic). So this is circular unless a *different* evaluation of the same product exists.

**First experiment.** Test whether `φ(N)/N` or `L(2,χ₀)/ζ(2) = ∏_{p|N}(1−p^{-2})` carries *any* recoverable factor-count signal beyond its raw value — regress `ω(N)` on these reals. Confirms the collapse and documents the `φ(N) ≡ factoring` equivalence for the team's "known reductions" file.

---

## 12. Normal-order baseline: how much can *any* poly-time statistic capture?  *(obstruction-calibration)*

**Mechanism.** Hardy–Ramanujan: `ω(N)` and `Ω(N)` have normal order `log log N` with fluctuations of size `√(log log N)` (Erdős–Kac Gaussian). The *typical* value is free; **all difficulty is in the `O(√(log log N))` deviation.**

**Poly-time hope.** None directly — this is a **ruler**. It quantifies that an approximate algorithm getting within `o(√(log log N))` would already be beating the "guess `log log N`" baseline, and getting the *exact* integer means resolving the full fluctuation.

**Most likely obstruction.** N/A (it's a lower-bound-flavored sanity check).

**First experiment.** For any proposed statistic `S(N)` from ideas 4/5/10/11, always report `S(N) − log log N` against the true `ω(N) − log log N`. If the residuals don't correlate, the statistic is capturing only the trivial main term. **Make this the standard evaluation harness for the whole team.**

---

## 13. `Ω mod m` via roots of unity filters on a multiplicative transform  *(longer shot, but dodges Wall A by design)*

**Mechanism.** Instead of `Ω(N)` directly, target `Ω(N) mod m` for small `m` using a **roots-of-unity filter**: if `g` is completely multiplicative with `g(p) = ζ_m` (a primitive `m`-th root of unity) for *every* prime `p`, then `g(N) = ζ_m^{Ω(N)}`, so `Ω(N) mod m = log_{ζ_m} g(N)`. (`m=2` is Liouville `λ`, idea 7.) Recover `Ω` exactly by CRT over a few small `m` (since `Ω(N) ≤ log₂ N`, a handful of moduli pin it).

**Poly-time hope.** The target is reduced to **evaluating one completely-multiplicative function `g` at `N`**. Complete multiplicativity is a strong, recursion-friendly structure; if *any* such `g` with `g(p)=ζ_m` for all `p` were poly-time pointwise-evaluable, you'd get `Ω` by CRT. This reframes the entire problem as: *"is there a poly-time completely-multiplicative function that is `ζ_m` on every prime?"*

**Most likely obstruction.** Such a `g` is a "universal" prime-indicator-valued character; the only known constructions are via the factorization (define `g` on primes, extend) — evaluating `g(N)` without factoring is the original problem. For `m=2` it's `λ`, believed factoring-hard, strongly suggesting all `m` are too. **But the reframing is genuinely useful**: it converts "count factors" into "evaluate one specific completely-multiplicative function," which is a cleaner object to prove hardness about *or* to attack with the reciprocity program (idea 5) — a completely-multiplicative function valued in roots of unity is exactly the kind of thing that *can* have a reciprocity law (Jacobi symbol is one, with `m=2` but `g(p) = ±1` depending on residue, not constant).

**First experiment.** Formalize the equivalence "`poly-time Ω` ⇔ `poly-time evaluation of some completely-multiplicative `g` with `g(p)=ζ_m ∀p`," and contrast `g` with the Jacobi symbol (also completely multiplicative, root-of-unity valued, *and poly-time* — but its prime values vary with residue). Pin down **exactly which property** (constant-on-primes vs. residue-dependent) is what makes Jacobi easy and `λ` hard. This comparison is the sharpest conceptual lead in the list and costs only thinking + a small table.

---

## Cross-cutting summary

**Which ideas secretly reduce to factoring (flag honestly):**
- **6, 11** — exact, provable collapse to divisor sums / `φ(N)` (which is factoring-equivalent). *Value: they produce clean theorems "analytic route X = factoring."*
- **7, 9** — would yield factor-parity / large-semiprime resolution, i.e. factoring on hard instances.
- **2** — trial division in disguise (needs the full prime basis).

**Which ideas have a *specific* reason to possibly dodge the walls:**
- **5** (reciprocity for a factor-sensitive sum) and **8** (modular descent) — the only two that could produce a *genuinely new* poly-time algorithm; both are moonshots but both are the "right kind" of structure (the Jacobi/Gauss precedent lives here).
- **10** (rank, not magnitude) — the one invariant *type* that survives CRT without collapsing.
- **13** (completely-multiplicative reframing) — sharpest *conceptual* reduction; turns the problem into a single clean question and explains *why* Jacobi is easy while `λ` is hard.

**Recommended first moves for the "work the ideas" agents (cheapest, highest info):**
1. **Idea 12's harness** — always plot `S(N) − log log N` vs. truth. (Infrastructure; do first.)
2. **Idea 6** — implement the idempotent/Gauss-sum count and watch divisors appear. (Produces a real theorem + a prime-power detector.)
3. **Idea 5's regression** — does *any* cubic/quartic/Salié/Kloosterman scalar correlate with `ω`? (Highest upside per compute-hour.)
4. **Idea 13's table** — Jacobi (easy) vs. `λ` (hard): isolate the distinguishing property. (Pure thought; sharpens the whole program.)

**For the "novel vs. known" agents:** ideas 1, 2, 7, 11 are essentially **known folklore / known reductions** (Perron averages, log-relation = trial division, `λ`-hardness, `φ ≡ factoring`) and should be cited as calibration, not claimed as novel. Ideas 5, 8, 10, 13 are where any novelty would live; the key literature to check is reciprocity laws for higher Gauss/Kloosterman sums, automorphic descents, and any prior work framing factor-counting as evaluation of a completely-multiplicative root-of-unity function.
