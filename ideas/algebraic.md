# Algebraic & Structural Approaches to Counting Prime Factors

**Target.** Given `N` in binary (so input size is `n = log₂ N`), compute either

- **Ω(N)** = number of prime factors **with** multiplicity (Ω(12)=3), or
- **ω(N)** = number of **distinct** prime factors (ω(12)=2),

in time `poly(log N)`. State which one each idea attacks. The conjecture under test is that such a method exists (i.e. the counting function is in **FP**). This file is a breadth-first idea dump from the *algebra / structure / complexity* lens; depth and verification are downstream jobs.

---

## 0. Two invariants everything keeps colliding with

Before the ideas, two facts that recur so often they're worth stating once.

**(I) The square-root-of-unity identity (the "2^ω wall").**
For odd `N`, the number of solutions to `x² ≡ 1 (mod N)` is exactly `2^{ω(N)}`. (Each prime power `p^a ∥ N` contributes the 2 roots `±1` locally; CRT multiplies them.) More generally the 2-rank of the unit group `(Z/NZ)*` equals `ω(N)` (with a small correction for the factor of 2). So:

> ω(N) = log₂ #{x : x² ≡ 1 (mod N)}.

Almost every "count the group structure" idea below reduces to *computing this count* — and *finding* a non-trivial such `x` factors `N`. The open question each idea really pokes at is: **can you compute the count `2^{ω}` without exhibiting a root?**

**(II) The log-scale / additivity picture.**
On the log scale, `log N = Σᵢ aᵢ log pᵢ`. Then **Ω(N) = Σ aᵢ** (sum of exponents) and **ω(N) = #distinct terms**. Recovering "how many hidden prime-log atoms sum to log N" is a sparse-recovery / integer-relation problem. This is the natural home for the Fourier / log-N lens requested, and also where the exponential obstruction (you'd need the primes as a dictionary) bites.

---

## Group A — "In P" attempts: count structure without extracting a factor

### A1. Count square roots of unity analytically (attack the 2^ω wall head-on) — ω
**Mechanism.** `S(N) := #{x mod N : x²=1}` is a multiplicative function equal to `2^{ω}`. Try to compute `S(N)` by a route that never produces an actual root: a character sum `S(N) = (1/N) Σ_{x,t mod N} e(t(x²−1)/N)` = a Gauss-sum expression. Evaluate/estimate the quadratic Gauss sums `g(t,N)=Σ_x e(t x²/N)` (these have closed forms via the Jacobi symbol and CRT) and sum over `t`.
**Why plausible.** Gauss sums have *known magnitudes* (`|g(t,N)|` is multiplicative, `√N`-sized, controlled by `(t/N)` Jacobi symbols which ARE poly-time). We're asking only for a *count*, not a witness — exactly the regime where number theory sometimes gives closed forms.
**Likely obstruction.** The closed form for `Σ_t g(t,N)` re-expresses `S(N)` in terms of data (the exact Jacobi-symbol pattern across all residues) that itself encodes the factorization; collapsing the sum seems to require knowing `rad(N)`. Expect it to reduce back to (I).
**First experiment.** Symbolically expand `S(N)=2^{ω}` as a Gauss-sum double sum for `N=15,105,1155` (ω=2,3,4) and see *which* step forces knowledge of the primes. Pinpointing that step is the real deliverable.

### A2. Solution-counting of `x²≡1` as a point-count / zeta question — ω
**Mechanism.** Treat `V = {x²−1 = 0}` as a 0-dim scheme over `Z/N`. `#V(Z/N)=2^{ω}`. Ask whether `#V(Z/N)` for this *specific, fixed* polynomial is computable without factoring, using the local-global structure of counting points mod composite moduli (Hensel/CRT) in reverse.
**Why plausible.** Point-counting mod primes is poly-time (it's just 2 here); the question is purely the CRT recombination.
**Likely obstruction.** Recombination is CRT, which presupposes the prime decomposition. This is (I) in geometric clothing; most likely a *lemma that this is factoring-equivalent*, which is itself a valuable output.
**First experiment.** Prove or refute: "an oracle returning `#{x:x²≡1 mod N}` lets you factor `N` in randomized poly time." (Guess: yes via a self-reduction over `#{x:x²≡a}`.) Settling this classifies the whole approach.

### A3. Order-2 part of (Z/NZ)* via random elements — ω
**Mechanism.** Sample random `a`, compute `b=a^{(N-?)/2^k}`… more concretely use the Miller–Rabin machinery: for random `a`, the sequence of square roots of 1 encountered reveals the 2-rank statistically. The *distribution* of `#{a : a² ≡ 1}` hits is governed by `ω`.
**Why plausible.** Poly-time per sample; purely about aggregate statistics of an easily-computed map.
**Likely obstruction.** Each informative sample is *exactly* a Miller–Rabin witness that would factor `N`; you can't gather the statistic without (whp) tripping a factor. Reduces to (I) again, but *quantifying* "how much ω-information per non-factoring sample" is a crisp open mini-question.
**First experiment.** Monte-Carlo: for semiprimes vs 3-prime numbers of equal size, measure the information about ω extractable from `k` random squarings that *don't* yield a factor. If it's `0`, that's a clean barrier statement.

### A4. Cyclotomic / AKS-style identity certificate for the factor count — Ω and ω
**Mechanism.** AKS certifies `ω=Ω=1` (primality) via `(X+a)^N ≡ X^N + a` in `(Z/N)[X]/(X^r−1)`. Seek a *generalized congruence* whose failure pattern encodes the number of primes. For composite `N`, the ring `(Z/N)[X]/(X^r−1)` splits by CRT into `ω` blocks; the Frobenius `X↦X^N` acts block-wise. The *number of invariant factors / the factorization type of `Φ_r` mod N* carries `ω`-information.
**Why plausible.** This is the only known family of *algebraic identities* that already extracts exact multiplicity info (k=1) in poly time; generalizing "degree of splitting" upward is the most natural structural attack.
**Likely obstruction.** The splitting type of cyclotomics mod `N` depends on the orders of each `pᵢ` mod `r`, i.e. on the primes themselves; reading the number of blocks from the *quotient ring* without a basis for the idempotents seems to need the idempotents (= factors). Expect: compositeness is detectable, the *count* is not, without extra input.
**First experiment.** Compute `gcd(X^N − X, Φ_r(X))` and the rank/nilpotency structure of Frobenius on `(Z/N)[X]/(X^r−1)` for small `N` of known ω; tabulate whether any basis-free invariant (trace, char. poly. of Frobenius, dimension of fixed space) tracks `ω`. The fixed-space dimension of Frobenius is a prime candidate — test it.

### A5. Density of quadratic residues via Jacobi symbols — ω
**Mechanism.** Exactly `φ(N)/2^{ω}` residues are QRs (odd N). The Jacobi symbol `(a/N)` is poly-time but `(a/N)=+1` only *necessarily*, not sufficiently, signals a QR; the gap set `{a : (a/N)=1 but a is a non-residue}` has size tied to `2^{ω}−1`. If the *density* of true QRs among Jacobi-`+1` elements could be estimated without a QR oracle, you'd read `ω`.
**Why plausible.** Jacobi symbols are cheap and their multiplicative structure over primes is explicit.
**Likely obstruction.** Estimating the true-QR density is the Quadratic Residuosity Problem, believed hard; this is essentially a cryptographic hardness wall (QRA). Good candidate for a *conditional hardness* statement rather than an algorithm.
**First experiment.** State cleanly: "computing `ω(N)` ≥ (break QRA)?" — attempt the reduction QRA→ω or ω→QRA for Blum integers.

---

## Group B — Transform / analytic on log N (the requested lens, honestly costed)

### B1. Integer-relation / LLL recovery of the exponent vector — Ω and ω
**Mechanism.** With `log N` to high precision and a dictionary `{log p : p ≤ B}`, run lattice reduction (LLL/PSLQ) to find integers `(a_p)` with `log N = Σ a_p log p`. The support size is `ω`, the sum `Σa_p` is `Ω`.
**Why plausible.** LLL is poly-time; integer-relation detection genuinely recovers sparse combinations — *for smooth N it works and gives the full factorization*. It's the clean realization of invariant (II).
**Likely obstruction.** Needs the primes dividing `N` in the dictionary; for a factor near `√N` the dictionary is exponentially large. So it only resolves the **B-smooth part** — but that's exactly the *free* part other methods also get. No asymptotic win on the hard core.
**First experiment.** Implement for `B`-smooth `N`; confirm it returns exact `(ω,Ω)` and degrades gracefully (gives smooth part + unresolved cofactor) otherwise. Establishes it as the "smooth preprocessor," matching C1.

### B2. Perron / Dirichlet-series pointwise — Ω
**Mechanism.** `Ω` is additive with Dirichlet series `Σ Ω(n)n^{-s} = ζ(s)·P(s)` where `P(s)=Σ_k Σ_p p^{-ks}`. One dreams of a contour integral extracting `Ω(N)` for a single `N`.
**Why plausible.** These transforms *do* extract additive arithmetic data in the aggregate.
**Likely obstruction.** Perron/contour methods yield *summatory* `Σ_{n≤x} Ω(n)` (average `≈ log log x`), **not** pointwise `Ω(N)`. There is no known single-`N` contour. Record as a *barrier*: explain precisely why pointwise extraction fails (the transform integrates over `n`, destroying individual info).
**First experiment.** None computational; write the half-page note on why "analytic NT gives averages, not pointwise" so downstream agents don't re-tread it.

### B3. Local zeta / p-adic valuation spectrum — Ω
**Mechanism.** The Igusa local zeta or the ring `Z/N`'s own zeta encode `v_p(N)` in local factors; `Ω=Σ v_p`. Extracting the "valuation spectrum" of `N` would give `Ω` directly.
**Why plausible.** Local factors literally are the multiplicities.
**Likely obstruction.** Accessing local factors = localizing at each `p` = knowing the primes. Reduces to factoring. Keep as a framing, not an algorithm.
**First experiment.** Skip — mark as factoring-equivalent by inspection.

---

## Group C — Reductions, the hard core, and the semiprime bottleneck

### C1. Smooth-peel + prime-power cofactor (a real partial algorithm) — Ω and ω, EXACT on many inputs
**Mechanism.** (1) Trial-divide / ECM up to bound `B`, recording small primes and multiplicities (exact local Ω, ω contributions). (2) Let `C` be the cofactor. Primality-test `C` (AKS): if prime, add 1. Perfect-power-test `C`: if `C=q^k` with `q` prime, add `k` to Ω and 1 to ω. (3) If `C=1`, done.
**Why plausible.** Every step is poly-time; this already returns **exact `(ω,Ω)`** whenever the non-smooth part of `N` is `1`, a prime, or a prime power. That's a large, explicitly characterized class.
**Likely obstruction.** Leaves a composite, non-prime-power cofactor `C` with `ω(C)≥2` unresolved. The entire hardness concentrates there.
**First experiment.** Implement and measure the *fraction of n-bit inputs* fully resolved. This sharpens exactly where the open problem lives and is a useful baseline the "worked-on" agents should start from.

### C2. Semiprimality is the crisp first wall — ω
**Mechanism.** After C1, the simplest unresolved case: composite, non-prime-power cofactor — decide `ω=2` (semiprime) vs `ω≥3`. **Testing whether N is a product of exactly two primes is not known to be in P.** Framing the whole conjecture as "is SEMIPRIME ∈ P?" isolates the minimal obstruction.
**Why plausible as a wedge.** It's the smallest instance; any `ω`-in-P method must in particular test semiprimality. Conversely a semiprimality test might bootstrap (recurse on cofactors) — *if* it also yielded a split, which it needn't.
**Likely obstruction.** A pure *decision* ("is it a semiprime") that doesn't hand you a factor is not obviously weaker than factoring, but no reduction either way is known — genuinely open.
**First experiment.** Literature + reduction hunt: does SEMIPRIME∈P imply FACTOR∈BPP? Attempt: given a semiprimality *oracle*, binary-search a factor by testing `gcd`-perturbed / CRT-combined moduli. If that fails, we have evidence SEMIPRIME is *strictly* easier — big if true.

### C3. Carmichael/Euler reduction (ω via group exponent) — ω
**Mechanism.** `λ(N)=lcm_i (pᵢ^{aᵢ−1}(pᵢ−1))`, `φ(N)=∏ pᵢ^{aᵢ−1}(pᵢ−1)`. Computing `φ(N)` or `λ(N)` is **equivalent to factoring** (Miller 1976; Bach–Miller–Shallit). The 2-rank of `(Z/N)*`, i.e. `ω`, is extractable from the 2-adic structure of `λ` once you have it.
**Why plausible.** Direct, exact.
**Likely obstruction.** The premise (`φ/λ`) is factoring-hard; this is a reduction *establishing* difficulty, not an algorithm. Use it to prove "`ω∈FP` would follow from `φ∈FP`?" — careful: the implication we can *prove* is the easy direction (factor ⇒ ω). The converse (ω ⇒ factor) is the open, interesting one.
**First experiment.** Nail the implication graph among {FACTOR, φ, λ, σ, ω, Ω, SEMIPRIME, SQUAREFREE} with cited reductions; mark which arrows are known vs open. This map should anchor the whole project.

### C4. Squarefreeness as a sub-target (distinguishing Ω from ω) — Ω−ω
**Mechanism.** `Ω(N)=ω(N) ⟺ N` squarefree. Deciding squarefreeness is **itself not known to be in P** (no poly-time squarefree test without factoring is known). So even the *gap* between the two targets is open.
**Why plausible.** `μ(N)²=1` iff squarefree; computing `μ²` is a clean, well-studied open problem — progress there directly informs Ω-vs-ω.
**Likely obstruction.** Known squarefree tests need the factorization or are conditional; unconditional poly-time squarefreeness is open.
**First experiment.** Survey the best known squarefreeness algorithms (what's their complexity assumption?) and test whether *radical* computation `rad(N)` (ABC-linked) is the true blocker.

---

## Group D — Hardness / "NOT in P" conditional results

### D1. Parity-only: Liouville λ and Möbius μ — parity of Ω
**Mechanism.** `λ(N)=(−1)^{Ω(N)}`, `μ(N)=λ(N)·[squarefree]`. Even computing the **single bit** `Ω(N) mod 2` in poly time is open and would be spectacular (ties to Chowla-type randomness, Möbius pseudorandomness).
**Why relevant.** Suggests Ω is hard "all the way down to one bit" — a *conditional-hardness* narrative: "if even λ(N) were poly-time, [consequence in analytic NT / derandomization]."
**Likely obstruction / payoff.** Likely no algorithm; the value is a theorem of the form "pointwise μ ∈ FP ⇒ (something believed false)." Hunt for that consequence.
**First experiment.** Collect the known conditional consequences of fast pointwise μ/λ (e.g. implications for the parity problem, sieve limitations) and write them up as the "not in P" dossier.

### D2. Ω is unlikely NP-hard (soft evidence it *could* be in P) — meta
**Mechanism.** Factoring (hence Ω via it) lies in `NP ∩ coNP` and in `BQP` (Shor). If Ω-counting were NP-hard, `NP ⊆ coNP` collapse-type consequences follow. So the function is *not expected to be NP-hard* — meaning "in P" is not absurd, unlike for NP-hard problems.
**Why relevant.** Calibrates expectations: the project targets a problem in the "factoring-ish" belt, plausibly in P, definitely not provably-hard-unless-P=NP.
**Likely obstruction.** Soft/structural, not a proof either way.
**First experiment.** Write the one-paragraph complexity-placement note (NP∩coNP, BQP, randomized self-reducibility) as the project's "why this is a reasonable conjecture" preamble.

### D3. Oracle / relativization barrier — meta
**Mechanism.** Ask whether there's an oracle `A` with `Ω ∈ P^A` fails to relativize the FACTOR→ω question — i.e. are the reductions in C3 relativizing? Many number-theoretic reductions are *non-relativizing* (they use algebraic structure), which both explains why this is hard and warns against purely oracle-based attacks.
**Why relevant.** Tells the hardness-side agents which proof techniques *can't* work (anything relativizing can't separate ω from factoring if the real reduction is algebraic).
**Likely obstruction.** Meta-level; produces guidance, not a bound.
**First experiment.** Classify the C3 reductions as relativizing or not; document which lower-bound techniques are off the table.

---

## Shortlist: cheapest high-information first moves (for the downstream team)

1. **C3 reduction map** — the implication graph among φ, λ, σ, ω, Ω, SEMIPRIME, SQUAREFREE with citations and known-vs-open arrows. *Anchors everything; pure literature + small proofs.*
2. **C2 / SEMIPRIME∈P ⇒ FACTOR∈BPP?** — attempt the oracle→factor reduction. A yes kills the easy hopes; a no is a breakthrough-flavored separation.
3. **A4 Frobenius fixed-space experiment** — does `dim Fix(X↦X^N)` on `(Z/N)[X]/(X^r−1)` (or char-poly of Frobenius) track `ω`? The one place an *algebraic identity* already counts multiplicity (AKS, k=1); test if it generalizes. Cheap to code, high upside.
4. **A2 "count without witness"** — prove/refute that a `#{x:x²≡1 mod N}`-oracle factors `N`. Resolves the entire Group A direction.
5. **C1 baseline implementation** — measure the exactly-resolvable fraction of inputs so everyone knows precisely where the hard core is.

## Pointers / known results to confirm (not re-derive)
- Square roots of 1 mod N ↔ factoring; `#{x²=1}=2^{ω}` (CRT).
- φ(N), λ(N), σ(N) computation ⟺ factoring (Miller '76; Bach–Miller–Shallit '86).
- AKS primality (certifies ω=Ω=1); perfect-power test (Bernstein) — both poly-time.
- Pointwise μ/λ in P: open; tied to Möbius randomness / parity problem.
- Squarefreeness in P: open without factoring; `rad(N)` computation ABC-linked.
- Factoring ∈ NP∩coNP, ∈ BQP (Shor) ⇒ Ω not expected NP-hard.
