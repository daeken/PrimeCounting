# Rerun ideation: log-scale and analytic tests for Ω(N), ω(N), SEMIPRIME

*Idea generator, analytic/log-scale lens. Fresh rerun (the first analytic list ran on a weaker fallback model). Targets, in priority order: SEMIPRIME (Ω(N)=2), Ω(N)=k, then ω(N)/Ω(N) counting. Candidates §1 were written before reading `ideas/*.md` or `SYNTHESIS.md`; overlaps are marked afterwards in §2.*

## 0. Ground rules this list uses

- **Information vs extraction.** O(n) bits of log N determine N (audit C1), so no claim here says "information is absent" unless the statistic provably factors through a *coarse* quotient (e.g. N mod M with M ≤ N^{1−ε}). Every obstruction below is labelled **[method]** (closes one family of extraction methods, with the family stated), **[leak]** (computing the quantity would factor N, so it is at least as hard as factoring), or **[open]**.
- **Semiprime bookkeeping.** Ω(N)=2 ⟺ N=p² (perfect-power test + AKS, poly time) or N=pq with p≠q. So an ω-test alone is not a semiprime test: ω(N)=2 also holds for p²q, p^a q^b. Where a candidate yields ω, I say what extra squarefreeness information it would need.
- **Size control.** Any empirical separation must carry a log₂N control feature and magnitude matching (the θ₃ size leak in work/real-arith is the cautionary example).

## 1. Candidates

Five of the twelve (A1, A2, A3, A6, A12) are *structural lemmas* that tell the other candidates where they can and cannot live; the rest are concrete mechanisms. I put the lemmas first because they change which mechanisms are worth running.

### A1. The log-space uncertainty principle (a correct, narrow replacement for the withdrawn "log barrier") — [method]

**Claim.** Let G(s)=Σ aₙ n^{−s} with |aₙ| ≤ n^{O(1)}. Any procedure that outputs a *fixed linear combination* of J values G^{(m)}(s_j) (points with |s_j| ≤ T, Re s_j in a fixed strip) computes Σₙ aₙ w(n) where u ↦ w(e^u) is an exponential polynomial of exponential type ≤ T. On the window u ∈ [log N − 1, log N + 1] the integers sit at density ≈ N, far above the Nyquist density T/π. By Plancherel–Pólya / Duffin–Schaeffer sampling inequalities, a function of type T ≪ N cannot equal 1 at u = log N and be ≤ ε at all other integer sample points, unless T ≳ N·(1 − O(ε)). With characters mod q (twists), the conserved quantity becomes (number of twists) × (height T) ≳ N. *Status: sketch.* The vertical (Mellin) case is standard Paley–Wiener sampling. The Laplace-side case (real s_j, where n^{−s_j} grows rather than oscillates) needs the interval version of the sampling inequality (Remez/Nazarov type), and that is where a proof needs care.

**Instances it covers:** Perron's formula at a point, explicit formulas with T zeros, Voronoi summation for d(n) (window × dual length ≈ N), Ramanujan-sum truncations, prime-sum divisor detectors Σ_p g(p)(1−cos 2πN/p), root numbers via theta series at t and 1/t (length(t)·length(1/t) ≈ conductor), and Laplace-side evaluation at large real s (peeling the terms 4^{−σ}, 6^{−σ}, … is enumeration).

**What it does *not* cover:** nonlinear extraction (super-resolution, A6), anything that uses the digits of N arithmetically (reciprocity, A7), discrete invariants computed by algebra (A4). The withdrawn Lemma 0 tried to close all log-scale methods with an information argument; this closes only the *linear smooth-weight* family, with a quantitative reason.

**Cheapest decisive step.** A one-page proof, plus a numerical sanity check: explicit-formula estimate of Λ near N = 10⁶…10⁹ using the first T zeros; measure the resolution window. Prediction: window ≈ N/T.

### A2. Leak lemmas: continuous invariants factor semiprimes, so only discrete invariants can help — [leak]

**Claim (Vieta + Coppersmith).** For N = pq, any real quantity F(N) = Φ(p,q) symmetric in p,q is Ψ(p+q, N). If Ψ is computable to poly precision and strictly monotone in its first argument with derivative ≥ 2^{−poly}, Newton/bisection recovers p+q, hence p. Coppersmith strengthens this: knowing p to within N^{1/4} (the top half of p's bits) already factors N in poly time. So an invariant whose p-dependence is visible at relative scale above about N^{−1/4} leaks the factorisation.

**Examples that leak:** σ(N), φ(N), ψ(N) = N∏(1+1/p), r₄(N) = 8σ(N) (N odd), dim S_k(Γ₀(N)) (contains ψ(N)), the S-regulator ∏ log p, the leading Taylor coefficient of the coprime zeta at 0 (A4), D_N′(1) = log p·log q (A4), Salié sums mod N to O(n) bits, L(1,χ) to precision N^{−1/2}.

**Design rule this gives.** A factor-free SEMIPRIME or Ω test must go through a **discrete** quantity: an order of vanishing, a rank, a sign or root number, a parity, a 2-adic valuation, a winding number, a count of irreducible constituents. It may carry a continuous part, but only one too small to be read (below the N^{−1/4} Coppersmith scale). This is a filter on candidates, not a barrier for the decision problem.

**Cheapest decisive step.** State and prove the Ψ-monotone version (half a page); list which existing project invariants are continuous and therefore at least as hard as factoring.

### A3. Non-localisability: an Ω-procedure that can be windowed by prime size factors N — [leak, with a design consequence]

**Claim.** If a procedure computes, for any interval [a,b], the number of prime factors of N (or of divisors of N) of size in [a,b], then binary search on [2, √N] finds a factor in O(n) calls. So if factoring is hard, a poly-time Ω algorithm must be **non-localisable**: its intermediate quantities cannot be reorganised by the size of the prime.

**Why this is the central tension for the log-scale lens.** Archimedean operations act on n^{−s} by the phase n^{−it} = ∏ p^{−i a_p t}, a *p-dependent* rotation that sorts primes by log p. Anything built from them can be tapered to a window in log-space, so an archimedean method that "sees" primes at positions log p is localisable and therefore a factoring method. Ω needs the *uniform* rotation z_p ↦ e^{iθ} z_p (the same phase on every prime): the Ω-twist ζ(s) ↦ ∏(1 − e^{iθ}p^{−s})^{−1} ≈ ζ(s)^{e^{iθ}}·G(s,θ) (Selberg–Delange). That operator is easy on ζ as a whole and is exactly the problem on a single term N^{−s}.

**Consequence.** Log-scale methods should target *global* invariants (an order at a point, a total degree, a trace over a whole group) and never test functions that localise in log p.

**Cheapest decisive step.** Formalise the bisection reduction (straightforward). Then audit each surviving candidate for a windowed variant; if one exists, the candidate is a factoring algorithm in disguise and should be judged as such.

### A4. Orders of vanishing equal ω: "rank without regulator" — [open; evaluation route is a leak]

**Identities (elementary, checked by hand).**
- Coprime zeta: Z_N(s) = Σ_{(n,N)=1} n^{−s} = ζ(s)∏_{p|N}(1 − p^{−s}). Since ζ(0) = −1/2 ≠ 0, **ord_{s=0} Z_N = ω(N)**, and the coefficients 1_{(n,N)=1} are poly-time (one gcd each).
- Ramanujan-sum series: D_N(s) = Σ_n c_N(n) n^{−s} = ζ(s) N^{1−s} ∏_{p|N}(1 − p^{s−1}), so **ord_{s=1} D_N = ω(N) − 1**. D_N(1) = −Λ(N) is Ramanujan's identity; for N = pq, D_N(1) = 0 and D_N′(1) = log p·log q.
- Ω-version: ζ(s)∏_{p^a‖N}(1 − p^{−s})^a has order Ω(N) at 0. Its coefficients equal 1 when gcd(n,N) = 1 but need the shape of gcd(n,N) otherwise.
- S-units: ω(N) = rank Z[1/N]^×, and the leading coefficient of Z_N at 0 is −½∏ log p (the S-class number formula).

**Why s = 0 (and s = 1 for D_N) is special.** Every other zero of ∏_{p|N}(1 − p^{−s}) sits at 2πik/log p, a p-specific location, so probing it localises (A3) and leaks. s = 0 is the only point where all the Euler factors vanish together, which makes the order there a global invariant.

**Mechanism sought.** Compute the *order* (discrete) without the *leading coefficient* (a leak by A2, since it gives log p·log q next to the known log N). This is the BSD pattern: algebraic rank by descent is easier than the regulator.

**Obstruction.** Evaluating Z_N near 0 needs continuation of a period-N coefficient sequence, which costs about N terms (A1), and any evaluation to relative precision gives the leading coefficient (A2). Sturm-type root counting cannot help either: a poly-time polynomial whose real roots number ω would have computable roots, and roots depending continuously on p leak them, while p-independent roots just encode ω directly (circular).

**What would be new.** A "descent" whose output is the order, e.g. a finite complex built from N in poly size whose Euler characteristic or rank equals ord_{s=0} Z_N. **Cheapest test:** check whether any natural poly-size presentation (Z[x]/(Nx−1), Koszul complexes on (N, x)) has a rank computable by Smith normal form that equals ω. Prediction: Smith form over Z is factor-blind (it gives gcds), so the answer is no unless the complex is built over a ring where N splits.

### A5. SEMIPRIME is exactly one coefficient of a poly-time-evaluable analytic function — [open; linear extraction closed by A1]

**Identity.** With the prime zeta P(s) = Σ_p p^{−s} = Σ_{k≥1} (μ(k)/k) log ζ(ks),
S₂(s) := Σ_{Ω(n)=2} n^{−s} = ½(P(s)² + P(2s)), and in general Σ_{Ω(n)=k} n^{−s} = [z^k] exp(Σ_j z^j P(js)/j) (complete homogeneous symmetric function in the p^{−s}).

**Why it is poly-time to evaluate.** For fixed Re s = σ > 1, P(s) to m bits needs about m/σ values log ζ(ks), and ζ(ks) to m bits costs poly(m) by Borwein's alternating-series algorithm or Euler–Maclaurin. So S₂(σ + it) is computable to 2^{−poly} precision, for |t| ≤ poly, in poly time. SEMIPRIME is then **literally** "is the coefficient of N^{−s} in this efficiently evaluable function nonzero?"

**Obstruction.** A1 rules out every linear combination of poly many such values. What is left is nonlinear use: the coefficient sequence 1_{Ω(n)=2} is not sparse, so Prony-type methods (A6) do not apply directly.

**Value.** A clean, exact statement of where the difficulty sits: *evaluation* is easy and *extraction* is the whole problem, with no information argument involved. It also says what a positive result must look like: a nonlinear identity among values S₂(s_j) (or P(s_j)), with s_j depending on N, whose output is the N-th coefficient.

**Cheapest decisive step.** Look for an algebraic relation between P at points depending on N (for example s_j = σ + 2πij/log N) that cancels every n ≠ N. Prediction: none exists, because any such relation is linear in the coefficients once the P-values are expanded, and A1 applies. The step is worth writing because it would turn A1 into a statement about *polynomial* functionals of P (degree d ≤ poly), which is new.

### A6. Super-resolution loophole, and the Prony leak — [leak for divisor-supported objects; open otherwise]

**Point.** A1 binds only linear methods. Prony / annihilating-filter methods recover a K-sparse exponential sum Σ_{k≤K} c_k n_k^{−s} from 2K samples whatever the frequency spacing. The cost is conditioning: with spacing 1/N in log-space you need about 2K·n bits, which is **polynomial for K = poly**. So sparse objects escape the uncertainty principle completely.

**Prony leak lemma.** If any Dirichlet polynomial supported on the divisors of N with nonzero coefficients, e.g. σ_{−s}(N) = Σ_{d|N} d^{−s}, can be evaluated at 2d(N) points to poly precision in poly time, Prony returns its support, which is the set of divisors, so N is factored. For N = pq one evaluation suffices: σ_{−s}(N) = 1 + p^{−s} + q^{−s} + N^{−s}, and with p^{−s}q^{−s} = N^{−s} known, a quadratic gives p.

**Remaining loophole (open).** A sparse object whose support is *not* the divisors and whose amplitude carries Ω, for example c(N)·N^{−s} + (terms at known integers), constructed as A(s) − B(s) where A and B are dense but efficiently evaluable and their dense parts cancel exactly. The natural families of efficiently evaluable series (polynomials in P(js), L(ks,χ) for small-conductor χ, ζ(ks)) have no known exact cancellation that leaves a single unknown term.

**Cheapest decisive step.** A rank computation: over the space spanned by products of degree ≤ d of {P(js), log L(js,χ) : j ≤ J, cond χ ≤ C}, ask whether any combination has coefficient support ⊆ {N} ∪ (a known finite set) for generic N. This is linear algebra on coefficient vectors over integers up to about N·poly, and can be run for N ≤ 10⁶ and small d, J, C. Prediction: the only such combinations are trivial, which would sharpen A1 into a degree-d statement.

### A7. Modular reciprocity is the one analytic compressor we have: does any reciprocity-computable cusp statistic see Γ₀(N)'s cusps? — [open, cheap to test]

**Mechanism.** Theta and eta transformation laws compress N-term sums to O(log N) steps along the Euclidean algorithm: the Jacobi symbol, the quadratic Gauss sum (θ near the cusp a/N), the Dedekind sum s(a,N), the eta multiplier and Rademacher's Φ(γ). Through them, for any η-quotient f on Γ₀(N), the period homomorphism k_f(γ) = (1/2πi)∫_τ^{γτ} d log f ∈ Z is poly-time for any explicitly given γ ∈ Γ₀(N). For squarefree N, Γ₀(N) has 2^{ω(N)} cusps, and the Eisenstein part of H¹ has rank 2^{ω} − 1. That is a **global, discrete** ω-invariant (A2, A3).

**Why it might be poly time.** Every element we can write down without factoring, such as [[a,b],[Nc,d]] or the Fricke involution, has reciprocity-computable periods.

**Obstruction (stated carefully).** The η-quotients we can name without factoring are built from η(τ) and η(Nτ), so they span only the cusps {∞, 0}. The other Eisenstein classes need η(dτ) for d | N. *Naming* the 2^ω objects requires the divisors, and visiting a cusp a/c with c chosen blindly reveals gcd(c,N), which is trial division. This is a statement about one construction, not about the information in the constructible periods.

**Cheapest decisive experiment.** For size-matched classes (primes, pq, pqr; 40–64 bits) compute a battery of reciprocity-computable invariants of constructible γ ∈ Γ₀(N): Φ(γ) mod 24, s(d,N)·6N mod small primes, k_f(γ) for f = Δ(Nτ)/Δ(τ), and their commutator and power statistics. Carry the log₂N control. Prediction: AUC ≈ 0.5. A positive signal would be the first reciprocity-type ω-signal and worth a full thread.

### A8. Counting irreducible constituents: d(N) as a Burnside ratio, with poly-time character values — [leak pattern; open only via exact structured summation]

**Identity.** For odd squarefree N, the Weil representation ρ of SL₂(Z/N) on C[Z/N] is ⊗_p(ρ_p⁺ ⊕ ρ_p⁻), so it has exactly **2^{ω(N)} irreducible constituents**, multiplicity-free. Hence
2^{ω(N)} = ⟨χ_ρ, χ_ρ⟩ = E_{g∈SL₂(Z/N)} |tr ρ(g)|² = E_g |Fix(g) on (Z/N)²| = number of SL₂(Z/N)-orbits on (Z/N)² (Burnside). The orbits are indexed by gcd(x, y, N), so the orbit count is d(N) for every N; whether the trace identity |tr ρ(g)|² = |Fix(g)| also holds over Z/p^a needs checking before using the non-squarefree case.

**Why it looks promising.** Each character value is poly-time: |tr ρ(g)|² = |ker(g − 1)| = gcd(e₁,N)·gcd(e₂,N) from the Smith form of g − 1 over Z, and tr ρ(g) itself is a Gauss sum computable by reciprocity.

**Obstruction.** (i) Monte-Carlo: the average is carried by the g with |Fix(g)| > 1, which have density about 1/p and reveal a factor through the gcd (the project's sampling lemma applies, correctly, since this *is* Monte-Carlo estimation). (ii) Exact summation by trace classes gives Σ_t #{g : tr g = t}·gcd(2 − t, N) + corrections. Both #{tr = t} and Pillai's Σ_x gcd(x,N) are multiplicative and continuous in p, so they leak (A2). The discrete count appears only as a **ratio of two leaky quantities**.

**General lesson (useful as a filter).** Orbit counts, constituent counts, cusp counts and genus counts are typically ratios or alternating sums of leaky multiplicative quantities. A successful method has to compute the ratio *without* its numerator and denominator, which needs a canonical-form or descent argument, and canonical forms here are gcds, i.e. divisors.

**Cheapest decisive step.** Write the Bruhat-cell decomposition of Σ_g |tr ρ(g)|² and check whether any single cell sum is both reciprocity-computable and non-leaky. Prediction: the big cell gives Kloosterman-type sums whose exact evaluation is again multiplicative.

### A9. Hyperbola lattice-point counting: d(N) = D(N) − D(N−1), and why the convex-hull method stalls at x^{1/3} — [open]

**Mechanism.** D(x) = Σ_{k≤x} ⌊x/k⌋ = #{(a,b) ∈ Z²_{>0} : ab ≤ x}, so d(N) = D(N) − D(N−1), and d(N) = 4 ⟺ N = pq or p³ (p³ is caught by the perfect-power test). **Exact D at two consecutive integers therefore decides SEMIPRIME.**

**Why it might be poly time.** Lattice points under a line segment with rational slope are counted in O(log) steps by a Euclid/Dedekind-sum reciprocity. Exact D(x) in Õ(x^{1/3}) comes from approximating the hyperbola by the convex hull of the lattice points beneath it, one reciprocity call per hull edge. The bottleneck is the number of hull vertices, which is about x^{1/3} for a region of area x with this curvature.

**Obstruction (stated carefully).** It is a bound on *that* method. The log-space/Voronoi route is closed by A1 (window × dual length ≈ x). The split hyperbola ab = x has no infinite symmetry group, since the units of Z × Z are ±1. Reciprocity for lines works because SL₂(Z) acts; nothing acts on the hyperbola.

**A twist that adds symmetry.** Replace ab ≤ x by a norm form of a real quadratic order with a tiny regulator, e.g. x² + xy − y² (units ±φ^k). Then r(N) = Σ_{d|N} (5/d), which equals 2^{ω(N)} when every p | N splits and 0 if some p ‖ N is inert, and is still a discrete ω-signal. The region modulo units has finite area, the unit acts as a hyperbolic element of SL₂(Z), and the boundary arcs are images of one another under that element.

**Cheapest decisive experiment.** Count hull vertices of the lattice points under x² + xy − y² ≤ X inside one fundamental domain of the unit action, for X up to 10¹², and check whether the vertex sequence is periodic or self-similar under the unit (which would give a recursion) or grows like X^{1/3}. Prediction: X^{1/3}, since curvature, not symmetry, drives the vertex count. A self-similar structure would be a real lead.

### A10. Root numbers and theta inversion: the sign is discrete, but extraction obeys the same uncertainty — [method; overlaps any root-number idea]

**Mechanism.** For a family E_N whose local root numbers are −1 at every p | N, the global root number is (−1)^{ω(N)}, a discrete, global invariant (A2, A3). With N fixed, w is read from θ(1/t) = w·t^k·θ(t), θ(t) = Σ a_n e^{−2πnt/√q}.

**Obstruction (precise).** θ(t) needs about √q/t terms and θ(1/t) about √q·t terms, so the product of the two lengths is about q (conductor ≈ N^{1 or 2}). That is the A1 uncertainty principle in the modular variable, so the approximate functional equation is not a loophole. Parity-of-Selmer-rank routes need the local data at each p | N.

**Why small conductor cannot rescue it.** An unramified local factor has trivial local root number, so ε_p ≠ +1 forces p to divide the conductor. A root number that sees every p | N therefore has conductor ≥ rad(N), and every approximate-functional-equation method costs at least about √rad(N). That closes this direction for analytic methods. What remains is a reciprocity in a *second* variable (A7-type) or an algebraic descent, and descents need the local data at each p | N.

### A11. Winding numbers count zeros of products, but divisors are coincidences — [method]

**Mechanism tried.** h(z) = sin(πz)·sin(πN/z) has zeros at the integers and at the points N/k, with a double zero exactly at each divisor of N in range. Its logarithmic derivative has a closed-form antiderivative (log sin), so the argument principle on a thin rectangle around [2, √N] can be evaluated in poly time.

**Why it fails, and the general lesson.** The winding number of a product is the *sum* of the factors' windings: #(integers in R) + #{k : N/k ∈ R}, both computable by floors, with divisors counted twice *automatically*. So it carries no information about N. A divisor is a *coincidence* of two zero sets, and detecting coincidences needs a non-multiplicative combination such as g = sin²(πz) + sin²(πN/z). The log of g has no closed form, and the winding along an edge passes about N near-zeros, so it needs about N samples (A1 again).

**Stronger reason (A3).** Any coincidence-counting winding integral that is poly-time for every rectangle R localises, so bisection over R factors N. A winding-number method for Ω must use a contour that cannot be shrunk, i.e. a global one such as the small circle around s = 0 for Z_N in A4.

**Cheapest decisive step.** None needed beyond writing the coincidence lemma down. Its use is to stop future rounds from proposing argument-principle divisor counters.

### A12. Approximation amplification: crude approximations of Ω are exactly as hard as exact Ω — [lemma; redefines the target]

**Lemma (Ω).** Ω is completely additive, so Ω(N) = Ω(N^k)/k. If a poly-time algorithm approximates Ω(M) within additive error (log M)^{1−ε} *for all M*, apply it to M = N^k with k > (2n^{1−ε})^{1/ε} (polynomial for fixed ε) and round: this gives Ω(N) exactly.

**Lemma (ω, the log-scale "dimension").** d(N^k) = ∏_{p^a‖N}(k·a + 1), a polynomial in k of degree exactly ω(N) with leading coefficient ∏ a. So **ω(N) = lim_k log d(N^k)/log k**: ω is the growth dimension of the divisor box. To remove the unknown ∏a, take two powers: log d(N^{k²}) − log d(N^k) = ω·log k − δ with 0 ≤ δ ≤ ω/k. A constant-factor-C approximation of d(M), used at k ≥ 2ω with log k > 1 + 4 log C (both polynomial), gives ω(N) exactly after dividing by log k and rounding. Once ω = 2 is known, ∏a = 1 (a semiprime pq) versus ∏a ≥ 2 (p²q, p^a q^b) is a factor-(2k+1)/(k+1) → 2 gap in d(N^k), so **a C-approximation of d at powers of N with C < √2 decides SEMIPRIME.**

**Why it matters for the analytic lens.** Analytic methods naturally produce approximations. This says the approximation does not need to be good, only worst-case-valid at perfect powers. The caveat is real: an algorithm can detect perfect powers (Bernstein) and recurse, so the lemma is an equivalence of worst-case difficulties, not a free lunch. Its practical content is that "approximate Ω within the Erdős–Kac scale √(log log M), worst case" is no easier than exact Ω, and any analytic route should aim directly at exactness or at a discrete invariant.

**Cheapest decisive step.** A short write-up and a novelty check (it is likely folklore for Ω, less likely stated for d via the growth dimension).

## 2. Overlap map (written after §1, from `ideas/*.md`, `SYNTHESIS.md` and keyword sweeps of `work/`, `literature/`)

Two blind generators reaching the same idea shows it is natural, not that the map is complete.

| Candidate | Where the repo already has it | Verdict and increment |
|---|---|---|
| A1 uncertainty principle | `rerun-wildcard.md` W3 (Khovanskii/o-minimal: tame formulas in x = log N fail); `semiprime-round.md` S2 (one line: "needs ~N sample points"); `analytic.md` #1 (Wall A) | **Complementary to W3.** W3 bounds *formulas* in log N by zero counts; A1 bounds *linear functionals of Dirichlet-series evaluations*, including character twists (#twists × height ≳ N) and theta inversion. Together they should replace withdrawn Lemma 0. |
| A2 continuous-leak rule | instances only: (pq)′ = p + q (`SYNTHESIS.md` §3.1), σ_{it}(N) via Prony (`semiprime-round.md`, screened list), h(D) and R(D) factor N (S3) | **New as a general rule** (Ψ(p+q, N) monotone ⇒ factoring; Coppersmith scale N^{−1/4}). Useful as a pre-reject filter. |
| A3 non-localisability | instances: partial hyperbola H(x, y) + binary search (`rerun-fourier.md` F3); "localising the difference is factoring" (S4) | **New as a general rule**, plus the archimedean-phase explanation (n^{−it} sorts primes by size; Ω needs a uniform phase). |
| A4 orders of vanishing | `rerun-wildcard.md` W5 (coprime zeta, order ω at 0, Λ_k, Stickelberger); `round3.md`, `round7-hatch4.md`, `rerun-algebraic.md` C5 (S-units) | **Covered.** Increments: Ramanujan's series D_N has order ω − 1 at s = 1 with D_N′(1) = log p·log q (a leak); s = 0 is the unique common zero of the Euler factors, which is *why* the order there is global. |
| A5 S₂ = ½(P(s)² + P(2s)) | `analytic.md` #1 (Ω-series via prime-power zeta, Perron), #13 (roots-of-unity filter) | **Mostly covered.** Increment: the exact poly-time-evaluable series for Ω = k (complete homogeneous in P(js)), and the reduction of SEMIPRIME to one coefficient with no information claim. |
| A6 Prony | `semiprime-round.md` screened list (σ_{it} factors N) | **Covered for σ_{it}.** Increment: the general lemma, and the one loophole left (sparse series supported *off* the divisors). |
| A7 reciprocity at cusps | `semiprime-round.md` S9 (map the reach of reciprocity), `rerun-fourier.md` F9 (cusps as T-cycles; Burnside wall) | **Overlaps S9/F9.** Increment: a concrete, size-controlled experiment on reciprocity-computable periods of elements of Γ₀(N) constructible without factoring. |
| A8 Weil representation | `rerun-algebraic.md` C15 (identical identity and heavy-tail verdict) | **Duplicate.** Only increment: the "ratio of two leaky quantities" lesson for orbit/cusp/genus counts. |
| A9 hyperbola counting | `rerun-fourier.md` F3, `semiprime-round.md` S4 (d(N) = D(N) − D(N−1), x^{1/3} hull bound, Tao–Croot–Helfgott parity) | **Covered**, including the log-coordinates remark. Increment: the **unit twist**. Pass to a norm form with tiny regulator so the region acquires an infinite hyperbolic symmetry, and test for self-similar hull structure. |
| A10 root numbers | `rerun-fourier.md` F13, `rerun-wildcard.md` W6 (Booker–Hiary–Keating) | **Covered.** Increment: the length product length(t)·length(1/t) ≈ conductor, and conductor ≥ rad(N) for any root number that sees every p, which closes AFE methods. |
| A11 winding/coincidence | `round3.md` proposes rotation/winding numbers of circle maps (different construction) | **New, low value.** A pre-reject note: argument-principle divisor counters either see only factor-wise sums or localise. |
| A12 approximation amplification | `work/hardness.md` Obs. 2.2 notes Ω(N^k) = kΩ(N) "leaks nothing" in the oracle setting; nothing on approximation | **New to the project** (likely folklore for Ω; the growth-dimension form for d and the √2-approximation SEMIPRIME corollary look less standard). Needs a novelty check. |

**Semiprime-specific note.** No candidate here rejects p²q on its own. A4, A7 and A10 see ω (or 2^ω), A9 sees d(N), which does separate pq (4) from p²q (6), and A12's d-route separates them by the factor-2 gap in ∏a. Booker–Hiary–Keating (W6) certifies only "not squarefull", which is weaker than squarefree.

## 3. Ranking after overlaps

**Blunt summary.** The analytic lens, run honestly, mostly produces *constraints*. Evaluation of the relevant analytic objects is easy (A5); linear extraction is provably expensive (A1); continuous invariants factor N (A2); size-windowed procedures factor N (A3). What survives is narrow: a factor-free Ω or SEMIPRIME test through this lens has to compute a **discrete, global** invariant (an order at the common zero s = 0, a sign, a constituent count) by a **nonlinear or descent** computation, and must never compute the continuous quantities (regulators, ψ(N), class numbers) that sit next to it in every known formula. I found no mechanism that meets all of that. The list below is ranked by what it buys the project.

### Top 5

1. **A12, approximation amplification.** New and cheap. Additive-(log M)^{1−ε} worst-case approximation of Ω, or constant-factor approximation of d, is exactly as hard as the exact problem; a (<√2)-approximation of d at powers of N decides SEMIPRIME. It changes the target for every analytic method that produces estimates. *Next:* half-page proof and novelty check.
2. **A1, linear uncertainty principle (with W3).** Replaces withdrawn Lemma 0 with a true restricted theorem from a second side: W3 handles tame formulas, A1 handles linear extraction from Dirichlet-series data, including twists (#twists × height ≳ N) and theta inversion. *Next:* one-page proof (care needed on the Laplace side) and the explicit-formula resolution check (window ≈ N/T).
3. **A2 + A3, the two design filters.** Continuous symmetric invariants factor semiprimes (down to the Coppersmith N^{−1/4} scale), and size-localisable procedures factor by bisection. Hence: discrete and global only. *Next:* write both into the pre-reject filter and audit the live directions against them.
4. **A9 with the unit twist.** The one runnable log-scale experiment with a real (if small) chance of surprise. Replace ab ≤ x by a norm form with tiny regulator (x² + xy − y², units ±φ^k), so the boundary arcs are images of each other under a hyperbolic element of SL₂(Z). *Next:* hull-vertex counts in one fundamental domain for X ≤ 10¹²; look for self-similarity under the unit, which would be a reciprocity-type recursion. Prediction: X^{1/3}.
5. **A7, reciprocity battery on Γ₀(N).** Cheap, size-controlled null test of whether any reciprocity-computable invariant of elements constructible without factoring (Φ(γ) mod 24, Dedekind sums, periods of Δ(Nτ)/Δ(τ), commutator statistics) sees the cusp count 2^ω. *Next:* 40–64 bit classes, log₂N control. Prediction: AUC ≈ 0.5; a positive would justify a full thread.

### Honourable mentions

- **A4 increment:** D_N(s) = Σ c_N(n) n^{−s} has order ω − 1 at s = 1 (Ramanujan), and s = 0 is the unique common zero of the Euler factors. Worth one line in W5's write-up.
- **A6 loophole:** a sparse series supported *off* the divisors with an Ω-dependent amplitude would evade both A1 and the Prony leak. No construction known; the small-N rank search in A6 is cheap.
- **A10:** closed for AFE methods by conductor ≥ rad(N); record it next to F13.

### Add to the pre-reject filter

- **Continuous leak (A2).** A real invariant of N = pq that varies monotonically with p + q at relative scale above about N^{−1/4} factors N.
- **Localisation leak (A3).** If the procedure can be restricted to primes in a size window, bisection factors N.
- **Coincidence note (A11).** Argument-principle counts of zeros of products are factor-wise sums. Divisors are coincidences, which a closed-form winding cannot see without localising.
- **Burnside ratio (A8).** Orbit, cusp and constituent counts are ratios of leaky multiplicative quantities; computing numerator and denominator separately is a leak.
