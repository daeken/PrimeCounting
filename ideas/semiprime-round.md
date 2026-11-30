# Semiprime round: unanchored ideas for deciding Ω(N) = 2

*Idea generator, written before reading SYNTHESIS.md or work/. Prior-art flags were added afterwards from literature/known.md and my own knowledge (§Prior art). Target: a poly(log N) decision procedure for SEMIPRIME (Ω(N)=2), or Ω(N)=k. Since Ω(2N)=1+Ω(N), any fixed-k test solves all lower k.*

## Ground rules I held myself to

1. **Information vs computation.** "X determines N" never counts as an obstruction (log N to O(n) bits, one residue mod 2^{n-1}, or a CRT family all determine N). Every "why it might fail" below is a *computational* worry, stated as such.
2. **Sampling filter.** A statistic whose informative event has density N^{-1+o(1)} cannot be estimated by poly sampling. Every sampling proposal below has O(1) relative variance per query, checked explicitly.
3. **The p²q case.** An Ω=2 test must reject p²q as well as pqr. Ideas that only work for squarefree N say so.

## A framing that organizes the list

AKS works because, for prime N, the ring Z/N has one component and "Frobenius is a ring map" is a polynomial identity checkable in a poly-size quotient. For N = p·m, any identity in a uniform Z/N-algebra A_N holds iff it holds in every component A_N/p, and in that component the cofactor m = N/p shows up **only as an integer exponent** (e.g. (X+a)^N ≡ σ_p((X+a)^m) mod p, with σ_p: X ↦ X^p). Asking whether m is prime from inside characteristic p is unnatural, though not impossible: m < p^d - 1 for d ≥ 2, so m isn't reduced away. This is a heuristic, not a barrier. It suggests looking at structures where different primes of N **meet each other**: quadratic fields of discriminant ±N (genus theory), complete character sums whose CRT factors multiply, Z/N² and Witt vectors, and lattice geometry over Z. Most ideas below live there.

---

## Log-scale / analytic / Fourier (S1–S5)

### S1. Complete character sums whose closed form is ω-sensitive [Fourier]

**Mechanism.** For squarefree odd N, a complete sum over Z/N of a CRT-multiplicative summand factors as a product over p | N of local sums. Several of these have closed forms that depend on ω only:

- **Parity identity.** For f(x) = ax² + bx + c with gcd(2a·disc(f), N) = 1 and N squarefree,
  `Σ_{x mod N} (f(x)/N) = μ(N)·(a/N)`.
  Each local sum Σ_{x mod p}(f(x)/p) equals −(a/p) (a conic has p−1 affine points). The Jacobi symbol and (a/N) are both poly-time, but the sum has N terms. For p²q the p²-factor contributes p(p − r_p) ≈ p² (r_p = number of roots of f mod p), so the sum is large rather than ±1: **non-squarefree inputs are flagged automatically.**
- **Magnitude identities (give 2^ω, not just parity).** Kloosterman sums: with twisted multiplicativity K(a,1;N) = Π_p K(a_p,1;p) and Sato–Tate, the average over a of |K(a,1;N)|⁴/N² is Π_p(2 + O(1/p)) ≈ 2^ω. The per-prime ratio E[x⁴]/E[x²]² is (E[(2cosθ)^8]/E[(2cosθ)^4]²) = 14/4 = 3.5, so the relative variance is 3.5^ω = O(1) for ω ≤ 3. **O(1) random a distinguish ω=2 from ω=3**, provided each K(a,1;N) can be evaluated. Cubic Gauss sums S(a;N) = Σ e(ax³/N) satisfy the exact identity mean_a |S(a;N)|²/N = 2^{ω₁}, where ω₁ counts the primes ≡ 1 mod 3. It is useless for primes ≡ 2 mod 3, and safe primes defeat every fixed-degree Gauss sum, which is why Kloosterman, which works at every p, is the better target.
- **Elliptic version.** For a cubic f, Σ_{x mod N}(f(x)/N) = μ(N)·a_N(E_f) with a_N = Π a_p, the N-th coefficient of E_f's newform. Averaging over random curves, mean |·|⁴/N² ≈ 2^ω with constant relative variance.

**Why it might work.** Quadratic exponential sums Σ e(ax²/N) are poly-time for every N by the theta transformation (Landsberg–Schaar / Hiary-style descent), with no factoring. That is the precedent: reciprocity sometimes evaluates a length-N sum. The quadratic Gauss sum happens to be ω-blind (|G| = √N always). The question is whether the descent extends one notch, either to Jacobi-symbol sums of quadratics (value μ(N)) or to Kloosterman sums (magnitude carries 2^ω).

**Calibration lemma (I believe this is easy; it's included to prevent wasted effort).** Not all such sums can be fast. The **Salié sum** S(a,b;N) has the evaluation ε√N·(b/N)·Σ_{y²≡ab} e(2y/N). Choose ab = x₀² with x₀ known. The inner sum then becomes Σ_{u²≡1} e(2ux₀/N), and for N=pq it equals 2cos(4πx₀/N) + 2cos(4πex₀/N), where e is the nontrivial square root of 1. One accurate value gives cos(4πex₀/N) → ±ex₀ mod N → gcd(e−1, N). **A fast Salié evaluator factors N.** The same holds for the unit-restricted quadratic Gauss sum Σ_{y∈(Z/N)*} e(y²/N) = Σ_{d|N} μ(d)(d/(N/d))ε_{N/d}√(N/d), whose value exposes √p and √q. So the live question is sharper than "is any ω-sensitive complete sum fast?" It is: **which side do Kloosterman sums and Jacobi-quadratic sums fall on?** Neither has an evident "reveal a root of unity" attack, because the magnitudes enter through Frobenius angles, not through explicit roots.

**Cheapest decisive experiment.** (a) Numerically verify the three identities and the 3.5^ω variance on N ≤ 10⁶ (minutes). (b) Then the real test, which is a theory/numerics hybrid: attempt a reciprocity descent for T(N,c) = Σ_{x mod N}((x²+c)/N). Flip each term with Jacobi reciprocity to (N mod (x²+c) / (x²+c)), and look for a Euclid-like recursion (N, c) → (smaller modulus, new c) that preserves T up to computable factors. Brute-force T on all N < 10⁵ and search for linear relations T(N,c) = ε·T(N', c') over candidate maps (N mod c, c mod N, quadratic-form reduction of x²+c). If no relation exists among small (N,c), that is strong evidence the descent doesn't exist. Do the same for Kloosterman via the Kuznetsov / Poincaré-series side, which is the only known "modular" handle on composite-modulus Kloosterman sums.

### S2. Fourier coefficients of automorphic forms at a composite index [analytic]

**Mechanism.** S1's sums are Fourier coefficients: μ(N)a_N(E) for weight-2 newforms, r_Q(N) for theta series, and Kloosterman sums inside Poincaré series. So SEMIPRIME reduces to: **find a modular form F whose coefficient at squarefree N is an ω-sensitive function of the local data, and evaluate c_F(N) at one huge composite N in poly(log N).** Candidates by how "bare" the coefficient is:
- Weight-1 dihedral theta series θ_Q for binary forms of discriminant D: the genus-summed coefficient is r_D(N) = w·Σ_{d|N} χ_D(d), which is 2^ω for all-split N and 0 if any inert prime divides N to an odd power. This is a **bare count**; it leaks no residue of p.
- Weight-3/2: r₃(N) = 12·h(−4N) for squarefree N ≡ 1,2 mod 4, linking to S3.
- Weight 2: a_N(E) = Π a_p, a signed product of Frobenius traces.

**Why it might work.** Edixhoven–Couveignes compute τ(p) (and other a_p) in poly(log p) via mod-ℓ Galois representations, which is a genuinely non-obvious "coefficient at one huge index" algorithm. For theta functions of weight 1/2, modular transformations evaluate partial theta sums fast. The question is whether **some weight-1 or weight-3/2 theta series** admits a descent that reaches a single coefficient. For weight 1/2 the coefficient is trivial (1 if N is a square), so the descent there is evaluating sums, not coefficients. The bridge would be: express c_F(N) as a finite combination of *theta-like sums* (S1) that each admit the Landsberg–Schaar descent.

**Why it might fail.** Coefficient extraction at a single index from a fast *function* evaluator needs ~N sample points (uncertainty principle). Galois-representation methods need Frob_N, which for composite N is only defined in abelian quotients; this is exactly why Jacobi symbols are easy and a_N may not be.

**Cheapest decisive experiment.** Literature first (Bach–Charles 2007, "The hardness of computing an eigenform"), to see exactly which composite-index coefficients are known to be factoring-hard and whether the *bare-count* coefficient r_D(N) escapes their reduction. Their reduction needs coefficients that carry residues of p. Then a 1-hour numeric check: for D = −4, −8, −3, does the vector (r_Q(N))_{Q ∈ Cl(D)}, with individual classes rather than the genus sum, leak p? If individual class counts leak, only the genus sum is a candidate, and the question becomes whether a genus sum can be fast when its summands are not.

### S3. Genus theory: the 2-part of the class group counts ω [analytic/algebraic]

**Mechanism.** Genus theory: the 2-rank of the form class group C(D) is μ(D) − 1, where μ counts the odd primes dividing D (plus a 2-adic correction from D mod 32). Take auxiliary discriminants D = −N (if N ≡ 3 mod 4), D = −ℓN (ℓN ≡ 3 mod 4), and D = −4ℓN, with ℓ a small odd prime. The 2-rank is then a known function of the shape *if* ω(N) = 2, and is one larger if ω(N) = 3. Since 2^{2-rank} | h(D), **ω(N) ≥ 3 forces v₂(h(D)) > r_semi(D) for every D in the family**, while ω(N) = 2 gives v₂(h(D)) = r_semi(D) exactly when the 4-rank vanishes. Rédei's matrix controls the 4-rank, and it changes with ℓ.

**Checked numerically** (`work/semiprime-round/checks.py`, `genus_scan.py`). For all odd N < 1500 of shape pq, pqr and p²q, the rule "accept iff some D in the family has v₂(h(D)) = r_semi(D)" accepted **293/293 pq**, rejected **76/76 pqr**, and accepted **68/68 p²q**. The p²q acceptances are expected: genus theory counts *distinct* primes, so S3 decides ω = 2 and must be paired with a squarefreeness test (S10, or S1's parity sum, which is ±1 only for squarefree N). The number of discriminants needed looked geometric: 140 needed 1, 72 needed 2, 30 needed 3, with a maximum of 14. **So ω(N)=2 reduces to computing v₂(h(D)), or just h(D) mod 2^{r+1}, for a handful of D = O(N).** Dirichlet's formula makes h an incomplete Jacobi sum: for −D ≡ 3 mod 4 squarefree, h(−D) = (2 − (2/D))^{−1}·Σ_{0<a<D/2}(a/D). The equivalent route through r₃(N) mod 96 uses the Burnside count of sign/permutation orbits: r₃ mod 48 is determined by counts with repeated or zero coordinates. Those are binary-form counts r_{x²+y²}(N), r_{x²+2y²}(N), which bottom out in S2's bare counts.

**Why it might work.** We need h mod 8, not h. For prime discriminants, h(−p) mod 8 and mod 16 are *known* poly-time computable from representations p = x² + 32y² and similar (Barrucand–Cohn, Williams, Hasse), via Cornacchia, which only needs a square root mod a prime. The analogue for composite N would need representations of N by those forms, whose *count* is again a genus-type bare count. So this idea creates a closed loop of bare counts {h mod 2^k, r_Q(N), 2^ω}. Breaking into it anywhere solves all of them.

**Why it might fail.** Computing h(D) exactly factors D (Schnorr–Lenstra / Shanks style: random form^h_odd → ambiguous form). The regulator for D > 0 factors D via infrastructure (an ambiguous ideal sits at distance R/2). So exact h and exact R are out; only **h mod 2^k** might be weaker. Rédei-type formulas for h mod 8 are stated in terms of the prime factors.

**Cheapest decisive experiment.** (a) Done at N < 1500 (above). Repeat at N < 10⁶ with PARI to confirm the geometric tail. (b) Test for an incomplete-sum Euclid recursion: compute H(x, D) = Σ_{0<a<x}(a/D) mod 8 for many (x, D), and search for a relation of the form H(x,D) ≡ ±H(x', D') + (computable term) under (x, D) → (D mod x, x)-type steps. The analogue for Dedekind sums exists, s(a,c)+s(c,a) = elementary, and is exactly what makes Dedekind sums O(log c).

### S4. Differenced summatory counts: d(N) = D(N) − D(N−1) [log-scale]

**Mechanism.** Any pointwise count is the difference of two summatory counts at adjacent arguments. For squarefree N, d(N) = 2^ω is the jump of the Dirichlet divisor count D(x) = #{(a,b): ab ≤ x} at N. So **D(x) mod 16 at x = N, N−1** decides ω for squarefree N; D also gives d(p²q) = 6, which is distinct, so p²q is caught. Variants: r₂(N) as a jump of the Gauss circle count, and **Φ(x, x^{1/3}) mod 2** (the count of n ≤ x with no prime factor ≤ x^{1/3}), whose jump at N is 1 exactly when N is N^{1/3}-rough, i.e. a balanced semiprime or a prime.

**Why it might work.** These are lattice-point counts under explicit curves at full log-scale precision. The review's point bites here: nothing about a log-scale summatory count is "magnitude only". The Voronoi summation formula is the modular transformation for d(n), mapping a sharp sum of length x to an oscillatory dual sum. Iterating theta's transformation is what makes Gauss sums poly(log). **Is there an iterated-Voronoi descent for D(x) mod 2^k**, where the reduction mod 2^k kills the Bessel-function tails that obstruct the exact recursion?

**Why it might fail.** Prior art: Tao–Croot–Helfgott (2012) compute the **parity of π(x)** in O(x^{1/2−c}) via exactly this circle of ideas, and poly(log x) parity of π(x) is open. Here D(x) mod 4 already encodes π(x) mod 2 (d(p)=2). So a poly(log) algorithm for D mod 16 would solve an open problem harder-looking than SEMIPRIME. Since we only ever need the *difference* at adjacent points, the question is whether a method can compute D(N) − D(N−1) mod 16 without computing either term. The convex-hull method (O(x^{1/3}) hull vertices, Balog–Bárány) is a lower bound only for hull-enumeration methods.

**Cheapest decisive experiment (and an honest caveat).** The two lattice-point sets for x = N and x = N−1 differ *exactly* at the points of ab = N, which are the divisors. Any algorithm that *localizes* the difference is therefore a factoring algorithm, so a hull-differencing approach is circular. The only non-circular route is a **global congruence** for D(x) mod 2^k. The cheap test is to compute D(x) mod 8 for x ≤ 10⁷ and ask whether it is generated by any small recursion in (x mod m, ⌊x/m⌋), i.e. whether it is m-automatic or m-regular. Since D(x) mod 4 contains π(x) mod 2, and the prime indicator is not k-automatic (Hartmanis–Shank), I expect a fast negative. **I rate S4 weak.** It is included as the log-scale summatory representative, and to record that "difference of two summatory counts" doesn't escape factoring by locality.

### S5. Lattice decision beyond the Coppersmith root bound [lattice / log-scale geometry]

**Mechanism.** After trial division to B and a primality test, a composite N with Ω(N) ≥ 3 has a prime factor ≤ N^{1/3}. A composite N with Ω = 2 has one only when unbalanced, and then the cofactor is prime. So the **balanced** half of SEMIPRIME is "is N N^{1/3}-rough?", a question about the existence of a divisor in an interval on the log scale. Coppersmith/Howgrave-Graham *finds* a divisor d ≥ N^β of N within N^{β²} of a known approximation. That gives a N^{2/9}-window search for d = pq ≈ N^{2/3}, or equivalently a N^{1/9}-window search for p ≈ N^{1/3}. Proposal: **don't ask the lattice to find the root; ask whether its reduced basis *looks different*** when a divisor exists in a window much wider than N^{β²}. The construction is Howgrave-Graham's lattice for f(x) = x + a mod d, with d unknown and d | N, and X far above the provable bound. When a root exists, the polynomial system has a "near-root" that biases the Gram–Schmidt profile, the shortest-vector norm, or the sign pattern of the reduced polynomials evaluated at the window centre.

**Why it might work.** Decision is often easier than search for lattice problems (GapSVP vs SVP), and a statistical bias can appear well before the root becomes recoverable. Only one bit is needed. The windows can also be stacked: one lattice per dyadic shell, with poly many shells per log-scale octave of [B, N^{1/3}] if each shell has width N^{c} for constant c.

**Why it might fail.** Coppersmith's bound is believed essentially tight for the *search* problem, and heuristic lattice arguments suggest the reduced basis is statistically independent of root existence beyond the bound. That is the hypothesis to test, not assume.

**Cheapest decisive experiment.** At 60–90 bits, with balanced pqr against balanced pq at matched log N (the project's log₂N control), build Howgrave-Graham lattices (dimension 10–30, fpylll) for windows of width N^{β²+δ}, δ ∈ {0.02, 0.05, 0.1}. Record GS-profile features, the shortest-vector norm, and the reduced polynomials' values at the window centre. Run a classifier with the size-control feature. AUC ≈ 0.5 at δ = 0.02 kills it within an afternoon; AUC > 0.6 at δ = 0.05 would be startling and worth a dedicated thread.

### S6. Generic-ring calibration: can an AKS-style identity decide SEMIPRIME at all? [algebraic / restricted-model theorem]

**Mechanism.** AKS, Miller–Rabin and Frobenius tests are **generic ring algorithms** over Z/N: straight-line programs with exponents computed from N, plus equality tests. Two calibration points are known. Primality is generically easy (Miller–Rabin), while the **Jacobi symbol is generically as hard as factoring** (Jager–Schwenk, J. Cryptology 2013, in the Aggarwal–Maurer generic ring model), even though it is in P non-generically via reciprocity. So the first question is which side SEMIPRIME falls on. **Conjecture:** any generic ring algorithm deciding Ω(N)=2 against Ω(N)=3 with non-negligible advantage yields a factoring algorithm. The heuristic proof: equality outcomes are AND over components of "ord_p(·) divides F(N)", where the component sees the cofactor m only through F(N) mod (p^d − 1). A transcript that differs between pq and pqr must contain an equality that holds on some components and fails on others, and gcd turns that into a factor. Making this rigorous (or refuting it) settles whether "an AKS identity for semiprimes", read literally as a polynomial identity over a Z/N-algebra, can exist.

**Status after prior-art check.** The in-model theory appears to exist already (known.md §6 → `work/unified-barrier.md` Thm G, "split-or-blind"). What remains here is the counterexample-check search (b) and the audit flag in §Prior art.

**Why it matters.** If true, it is a **restricted-model** theorem in the review's sense. It does not close SEMIPRIME; it closes only generic algorithms. It directs the search to the *non-generic* primitives that already beat genericity: reciprocity (S1, S3, S7, S9), Euclid/continued fractions, lattice reduction on integer representatives (S5), and archimedean size (S4). If false, the counterexample *is* an AKS-type semiprime test.

**Cheapest decisive experiment.** Do two things in parallel. (a) The theory: adapt Jager–Schwenk's simulation argument. Their oracle answers equality queries via the CRT components; check whether the decision transcript for pq vs pqr is simulatable without the factorization except on a factor-revealing event. (b) A **computer search for identities**. Enumerate a grammar of uniform identities in Z/N[X]/(h) for small fixed h (degree ≤ 6), with exponents among {N, N±1, N², (N±1)/2, N^k ± small}, compositions with X ↦ X^N, and one auxiliary a ≤ 5. Keep any identity that holds for **all** semiprimes in [10³, 10⁵] and fails for some Ω=3 numbers there. Expect only trivial survivors, such as identities that hold for all composites or are equivalent to Fermat. A non-trivial survivor would be the most important output of the round.

### S7. Power-residue symbols in cyclotomic orders: non-Jacobi cheap characters [algebraic, non-generic]

**Mechanism.** Cubic, quartic and general e-th power residue symbols (α/𝔫)_e for α ∈ Z[ζ_e] and an ideal 𝔫 are poly-time via Eisenstein-type reciprocity (Damgård–Frandsen for e=3,4; de Boer–Pagano 2017 for general fixed e), **without factoring 𝔫**. Take 𝔫 = (N) for rational N. For a prime p ≡ 1 mod 4 (π̄ is π's conjugate), (α/π)_4·(α/π̄)_4 = (α·ᾱ⁻¹/π)_4, so (α/(N))_4 = Π_{p|N} χ_{π_p}(α/ᾱ). These are **characters of (Z[i]/N)*, not pulled back from (Z/N)***. They are evaluated at points that encode √−1 mod p, information no Jacobi symbol of an integer sees. The project's cheap-character theorem (as I understand it from memory, not re-read) is about characters of (Z/N)*, so this family is outside its scope.

**Why it might work.** (Z[ζ_e]/N)* has rank ≈ ω·φ(e)-ish, larger than (Z/N)*'s rank ω, so there is more room for computable characters. A family of computable characters whose **joint kernel** has index growing with ω would give a semiprime test: estimate the index by sampling, with O(1) relative variance when the index is 2^{O(ω)}.

**Why it might fail.** Galois-conjugate symbols may span only O(1) dimensions regardless of ω, because the symbol w.r.t. the rational ideal (N) is a single character "diagonal" across conjugates. The cheap-character argument probably generalizes.

**Cheapest decisive experiment.** For e = 3, 4, 8 and N ≤ 10⁵ with ω ∈ {2,3}, enumerate the characters of (O_K/N)* obtainable as products of computable symbols (α ↦ (α/(N))_e, (σα/(N))_e, (α/(M))_e for small known M, and their Galois twists). Compute the rank of their span (index of the joint kernel) exactly by brute force. If the index is independent of ω, record the generalized cheap-character lemma and close the idea. If it scales as c^ω, run the sampling estimator at 64 bits.

### S8. Square-density routes: SEMIPRIME ≤ QR, and weaker primitives that would suffice [algebraic, prior-art anchored]

**Mechanism.** For odd squarefree N, among x with (x/N) = 1 the fraction of squares is 2^{1−ω}. So a quadratic-residuosity decider gives a randomized semiprime test with O(1) samples. This is folklore; I am listing it as the anchor. The productive question is **which weaker primitive suffices.** We don't need QR on adversarial inputs, only an unbiased square-density estimate on *some* efficiently samplable family S ⊂ J_N^{+1} on which the 2^{1−ω} ratio survives. Candidates: (i) S = {y : y = Norm(α) for α ∈ Z[√d]/N} with d of known splitting, where squares among norms depend on genus characters; (ii) "QR with a hint", deciding whether y is a square given a square root of y·d for a fixed known d; (iii) QR for elements of a subgroup generated by small primes, where relations may give extra structure.

**Why it might work.** QR-hardness is an average-case assumption about uniform y. A structured family might permit a density estimate (one number) while individual membership stays hard.

**Why it might fail.** Random self-reducibility of QR: multiplying a structured y by a random square makes it uniform, so a density estimator on a structured family that is closed under that operation is a uniform-family estimator. Most families aren't closed under it, but the estimator's answer must still be consistent with the uniform one.

**Cheapest decisive experiment.** On paper first: for each candidate family, check whether the family is invariant under y ↦ y·r² for random r. If it is, the density statement is equivalent to QR-density on uniform inputs. Only families that fail invariance deserve numerics.

### S9. Map the reach of reciprocity: which functions of N are "Euclid-computable"? [analytic/algebraic, restricted-model program]

**Mechanism.** Collect every known poly(log N) non-generic evaluation: Jacobi/Kronecker symbols, quadratic Gauss sums and Landsberg–Schaar, Dedekind sums s(a,N) (s(a,c)+s(c,a) = elementary), the Rademacher φ-function and η-multiplier, power residue symbols (S7), and incomplete linear floor sums Σ⌊(ak+b)/c⌋ (the Euclid-like floor-sum algorithm). Each is evaluated by a descent (N, a) → (a, N mod a) that preserves the value up to explicit factors. **Programme:** characterize the class R of functions with such a descent. The conjecture to test is that every f ∈ R evaluated at N is a function of (N mod M) and of the Artin symbols of N in a fixed *abelian* extension. Then ω ∉ R, a restricted-model theorem, and the S1/S3 crux sums are outside R. The *twisted* Dedekind sum s(a,N;χ_N), whose character modulus equals the Dedekind modulus, is the natural boundary case: at a=1 it is (up to normalisation) B_{1,χ_N}, i.e. the class number h(−N).

**Why it might work as an algorithm search.** Writing down the descent rules explicitly as rewriting systems lets us *search* for new members of R mechanically, e.g. two-parameter sums with χ_N twists that close under (N,a) → (a, N mod a). A new member that is ω-sensitive is a semiprime test.

**Cheapest decisive experiment.** Brute force: for the twisted sum T(a, N) = Σ_{k<N} χ_N(k)((ak/N)) and its variants, compute values for all coprime 1 ≤ a < N < 3000. Search for any reciprocity of the form T(a,N) + ε·T(N mod a, a) = R(a,N), with R among products of Jacobi symbols and low-degree rational functions of a, N, a⁻¹ mod N. A clean negative (no relation in a large ansatz space) is evidence for the abelian-Frobenius conjecture.

### S10. Rejecting p²q: squarefreeness as primitivity of a computable character [Fourier]

**Mechanism.** An Ω-test must reject p²q, and a μ-based test (S1) must know squarefreeness. For odd N the character χ(M) = (M/N), computable for any M by reciprocity, is **primitive mod N iff N is squarefree**. For N = p²q it collapses to (M/q): the function M ↦ (M/N) is then **periodic with the much smaller period q**, and its Gauss sum τ(χ) = Σ_{M mod N} χ(M)e(M/N) is exactly 0 (μ(N/f) = μ(p²) = 0) instead of having modulus √N. So squarefreeness of N is "does this poly-time ±1 function on Z/N have a period smaller than N?". That is a *promise* period-finding problem with a structured, non-black-box function.

**Why it might work.** The function isn't a black box; we know its algebraic form, and the period divides N, so candidates are divisors. A test for "has *some* proper period" doesn't need the period. Window statistics already distinguish weakly: with a birthday search on length-L windows, a collision of windows at distance ≢ 0 mod q is a 2^{−L} event, while collisions mod q are certain. That gives an Õ(√q) squarefree test, already sub-trial-division when q ≤ N^{1/2}.

**Prior art.** This is the idea behind Booker–Hiary–Keating 2015 (known.md §9): they test primitivity of χ_N through the functional equation of L(s,χ_N), under GRH, at subexponential cost.

**Why it might fail.** For a primitive χ of conductor N and one of conductor q ≈ N^{1/3}, short-interval statistics (Burgess range, autocorrelations at known shifts) are heuristically identical at poly length. Any proper-period test is at least as hard as factoring in the black-box model (Simon/Shor-type HSP lower bounds); the hope rests entirely on non-black-box structure.

**Cheapest decisive experiment.** Make a list of *every* poly-time statistic of the function M ↦ (M/N) that uses its algebraic form. These include values at algebraically related points ((M/N) vs (M'/N) for M' = f(M, N) with f rational) and reciprocity-flipped evaluations (N mod M / M). Test them for squarefree vs p²q at 64 bits with the size control. This is quick to run and quick to kill.

---

## Screened out on arrival (recorded to stop re-proposals)

Each item factors N, or reduces to an item above. One line of proof is given where it's mine.

- **σ_{it}(N) = Σ_{d|N} d^{it} (log-scale divisor resonance).** Mean_t |σ_{it}|² = 2^ω exactly, but two values of σ_{it}(N) at chosen t give p^{it} + q^{it}, then log p via Prony, then the factor. *Factors N.*
- **Half-interval Wilson products Π_{x<N/2, (x,N)=1} x mod N.** For a prime this is Mordell's ±1 tied to h(−p). For composite N the value is a square root of ±1 mod N, nontrivial with probability ≥ 1 − 2^{1−ω}. *Factors N.*
- **Exact class number h(D) or regulator R(D).** Shanks/Schnorr–Lenstra (ambiguous forms) and infrastructure (an ambiguous ideal at distance R/2) both *factor N*. Only h mod 2^k survives, in S3.
- **Salié sums, unit-restricted quadratic Gauss sums.** *Factor N* (S1 calibration lemma).
- **Quantum-inspired sampling.** The QFT of a coset state of {u : u² = 1} has output distribution ∝ |Σ_{u²=1} e(a x₀ u/N)|², which is the Salié-type sum, so any classical sampler that can compute output probabilities *factors N*. Tang-style dequantization needs low rank, but the natural operators (multiplication maps, Jacobi–Hankel matrices ((x+y)/N)) are CRT tensor products of flat-spectrum factors. ω lives only in multiplicities with N^{−1/2}-size spectral weight, below sampling resolution.
- **Gowers/autocorrelation norms of (x/N) at known shifts.** Local factors are O(p^{−1/2}) by Weil, so the product is N^{−Ω(1)}, below sampling resolution. This is an instance of the project's sampling lemma.
- **Hecke traces tr T_N (Eichler–Selberg).** The trace formula carries Σ_{dd'=N} min(d,d')^{k−1}, so the Kronecker–Hurwitz relation gives σ(N). *Factors N.* Individual a_N(f) remains open (S2).
- **Conic / quaternion-algebra solvability (x² − ay² = Nz²), negative Pell, 2-Selmer of congruent-number curves.** All are faces of the genus/2-part hub (S3) or of QR (S8); no independent route.
- **Witt vectors / Z/N² cross terms.** In Z/p²[X], the cofactor m = N/p appears as a *multiplier* (m·p·W(X)·(…)^{m−1}), so the component knows m mod p. Primality of m is not a function of m mod p, so this adds no leverage over S6.

---

## How the ideas connect

Almost everything live funnels into three hubs. Progress on any member of a hub solves the hub:

1. **Complete sums at composite modulus** (S1, S2, S10): Jacobi-quadratic sums = μ(N), Kloosterman moments ≈ 2^ω, a_N(E) = Π a_p, τ((·/N)) ∈ {0, √N·unit}. The precedent is the quadratic Gauss sum's theta descent; the crux is a second descent.
2. **The 2-part of class groups / bare representation counts** (S2, S3, S8): 2-rank Cl(−4N) = ω − 1, r_D(N) = Σ_{d|N} χ_D(d), r₃(N) = 12h(−4N), QR-density 2^{1−ω}. The precedent is Barrucand–Cohn-type h(−p) mod 2^k for *prime* p via Cornacchia; the crux is the composite analogue.
3. **Non-generic integer structure** (S5, S6, S7, S9): lattices beyond the root bound, reciprocity beyond abelian Frobenius. S6 and S9 are restricted-model theorem programmes that say which hub can possibly work.

## Ranking for worker assignment (after the prior-art pass)

1. **S1 (complete sums): Jacobi-quadratic parity sum + Kloosterman moments.** The identities are verified, and the descent target is concrete and bounded: a brute-force search for a reciprocity relation for T(N,c) = Σ_x((x²+c)/N). No prior art in known.md.
2. **S3 (genus theory, h mod 2^k).** The ω=2 criterion is verified (293/293 vs 76/76). Worker task: the incomplete Jacobi sum / twisted Dedekind sum recursion mod 2^k, plus the composite analogue of the Barrucand–Cohn h(−p) mod 2^k formulas.
3. **S5 (lattice distinguisher beyond the Coppersmith bound).** A pure experiment, fast to kill or to surprise.
4. **S7 (power-residue spans).** A finite brute-force rank computation decides it, and it tests whether the project's cheap-character theorem extends beyond (Z/N)*.
5. **S6 (identity search).** Downgraded: the in-model theory already exists in-project (known.md §6, `work/unified-barrier.md` Thm G). The grammar search is still worth one day as a *counterexample check* of that theorem, which is what the acceptance criteria ask for. See the audit flag below.
6. S9, S2, S10, S8, S4: framing value, but weaker or already covered by prior art (S10 ≈ Booker–Hiary–Keating; S8 = Goldwasser–Micali/Bach anchor).

## Numerical checks run this round

Code: `work/semiprime-round/checks.py`, `work/semiprime-round/genus_scan.py` (pure Python, about a minute each).

- **S1 parity identity** Σ_{x mod N}((x²+c)/N) = μ(N): **0 mismatches in 2714** (N, c) pairs, all odd squarefree N < 1500 and c ∈ {1,2,3,5,7} coprime to N. Non-squarefree N give values ≠ ±1 (9 → 9, 25 → 15, 45 → −9, 49 → 49), so the sum also flags p²q.
- **S1 Kloosterman 4th moment**, mean over units a of |K(a,1;N)|⁴/N²: pq 3.55, 3.73, 3.82 (→ 4 as p grows); pqr 5.23, 6.24 (→ 8); p²q 5.69, 5.62. The per-a relative variance is 8–13 for pq and 26–34 for pqr, consistent with the 3.5^ω prediction at these small primes. **A few hundred evaluations of K separate ω=2 from ω=3**, if they can be computed.
- **S3 genus test**: pq 293/293 accepted, pqr 76/76 rejected, p²q 68/68 accepted (expected: ω=2), for all such odd N < 1500. The number of auxiliary discriminants needed has a geometric-looking tail (max 14).

These confirm the *identities*. None of them is an algorithm: each still needs a fast evaluation of an N-term sum or of h(D) mod 2^k, which is the crux named in each entry.

## Prior art (checked against literature/known.md on main after writing; [new] = not yet in known.md)

- **S1.** The local evaluation Σ_{x mod p}((ax²+bx+c)/p) = −(a/p) is classical (Jacobsthal-type sums). Twisted multiplicativity and Sato–Tate moments of Kloosterman sums are standard (Weil, Katz). The CRT-product parity identity and the moment-based ω test are elementary consequences, and I don't know them as stated anywhere. Theta/Landsberg–Schaar descent for quadratic sums [new]: Hiary's quadratic and cubic exponential-sum algorithms (cubic only for small cubic coefficient).
- **S2.** [new] Edixhoven–Couveignes (τ(p) in poly(log p)); Bach–Charles, *The hardness of computing an eigenform* (2008), which treats composite-index coefficients and must be read before any work here (details to verify).
- **S3.** Genus theory and Rédei (classical). known.md §3 lists "class number of Q(√±N) ⇒ factor N (Shanks)", consistent with the claim that only h mod 2^k can survive. [new] Barrucand–Cohn / Williams congruences for h(−p) mod 8, 16 at prime p.
- **S4.** [new] Tao–Croot–Helfgott, *Deterministic methods to find primes* (Math. Comp. 2012): parity of π(x) in O(x^{1/2−c}). Hartmanis–Shank (primes not k-automatic); known.md §6 cites Coons 2010 for ω, Ω non-k-regular, which is the same flavour.
- **S5.** [new] Coppersmith 1996; Howgrave-Graham 2001; Lenstra 1984 and Coppersmith–Howgrave-Graham–Nagaraj 2008 (divisors in residue classes); Harvey–Hittmeir deterministic N^{1/5}-type factoring.
- **S6.** known.md §6 (generic ring: Aggarwal–Maurer, Jager–Schwenk; "split-or-blind", `work/unified-barrier.md` Thm G). **Audit flag:** known.md §6 says "any generic-ring algorithm that does something factorization-dependent must produce a zero-divisor". Read literally, Miller–Rabin is a counterexample: it separates primes from composites generically, with no zero divisor (a^{N−1}−1 is typically a unit). The statement needs its hypothesis, presumably the hard core of composites of fixed shape, stated where it is quoted.
- **S7.** [new] Damgård–Frandsen (cubic/quartic residuosity, gcd in Z[ω], Z[i]); de Boer–Pagano, *Calculating the power residue symbol and ibeta* (ISSAC 2017).
- **S8.** known.md §3.2–3.3: QR reduces to factoring, converse open (Goldwasser–Micali); counting square roots = 2^ω (Bach). The anchor is known; only the "weaker primitive" question is new.
- **S9.** Dedekind-sum reciprocity and the floor-sum Euclid algorithm are classical; Berndt's character Dedekind sums [new]. I know of no attempt to classify "Euclid-computable" functions as a restricted model.
- **S10.** known.md §9: **Booker–Hiary–Keating 2015 is essentially this idea**: detect squarefreeness via the functional equation of L(s, χ_N), i.e. primitivity of χ_N, under GRH, at conjectured exp((log N)^{2/3+o(1)}). Pollard–Strassen N^{1/6} is the unconditional baseline, which my birthday test only matches. S10 is kept only as the p²q component of an Ω test.
- **Screened-out items.** Class number and σ ⇒ factoring are in known.md §3. The Salié, half-interval Wilson-product, σ_{it} and coset-sampling lemmas are mine; they are easy, and I'd expect them to be folklore.
