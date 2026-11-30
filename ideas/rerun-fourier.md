# Fourier and spectral methods, rerun: SEMIPRIME, Ω and ω

*Idea generator, fresh rerun of the Fourier/spectral lens, 2026-11-30. Targets: a poly(n) algorithm for Ω(N) or ω(N), and above all the decision problems SEMIPRIME (Ω(N) = 2) and Ω(N) = k.*

**Protocol.** Part A (13 candidates, F1–F13) was written before reading anything in the repository. Part B lists numerical checks run afterwards. Part C maps each candidate onto earlier ideas and work notes. Part D ranks them. Labels follow [`REVIEW_CHECKLIST.md`](../REVIEW_CHECKLIST.md). Nothing here is labelled [proved]: identities are [empirical] in the stated ranges or [known] when classical, and lemmas are [sketch]. Every obstruction says whether it concerns information being absent or extraction being expensive. `python3 audit/counterexamples.py` passes 14/14 on this branch.

**Summary.**
- **Top 5:** F5 (reciprocity for twisted second moments of L-functions at a composite modulus), F10 (AKS-style semiprime identities: the known-exponent wall, plus a search over identities that depend only on p and q mod r), F3 (exact lattice-point counting under the hyperbola mod 8), F4 (class numbers mod 2^k over multipliers recover ω), F13 (one root number of an explicit curve gives ω mod 2).
- **Verified facts that correct earlier notes:**
  - The root number of E_N: y² = x³ + x² − N carries (−1)^{ω(N)}. This refutes `round3` B5's prediction that N-attached root numbers telescope to congruences.
  - min over m of v₂(h(−Nm)) recovers ω. This sidesteps `classgroup.md`'s 4-rank objection.
  - d(N) = D(N) − D(N−1), so "summatory, not pointwise" is not an obstruction to *exact* summatory algorithms.
- **New filters:**
  - Salié sums mod N factor N.
  - Farey exponential sums compute Mertens values.
  - Sparse Fourier on ℤ_N needs a function biased mod p.
  - Identities at a known exponent cannot characterise semiprimes unless factoring is easy.

## Part A: candidates written blind (before reading the repo)

Conventions. N is odd, n = log2 N bits. "Information present" means the quantity is a function of N; "extractable" means poly(n) time. Every obstruction below says which of the two it is about, and restricted-model statements are labelled restricted.

### F1. Twisted conic sums: μ(N) is a single length-N Jacobi autocorrelation

**Mechanism.** For any odd N and a quadratic f(x) = ax^2 + bx + c with gcd(a·disc(f), N) = 1, CRT factors the complete sum
A_f(N) := Σ_{x mod N} (f(x)/N) = ∏_{p^e || N} p^{e-1}·Σ_{x mod p} (f(x)/p)^e.
For prime p, Σ_x (f(x)/p) = −(a/p). So for squarefree N, **A_f(N) = μ(N)·(a/N)**. With f = x(x+1), Σ_x (x(x+1)/N) = μ(N) exactly. For non-squarefree N, |A_f(N)| > 1 (factors p^{e-1}(p−2) when e is even), so the same sum also detects non-squarefreeness. A cubic f gives ∏_p (−a_p(E)) = μ(N)·a_N(E) for the elliptic curve y^2 = f(x).
A sibling identity shows exactly what is missing. ∏_{p|N} G(1,p) = G(N′, N), where N′ = Σ_{p|N} N/p is the arithmetic derivative. So the product of the local Gauss sums with no cross-reciprocity factors carries the bit (N′/N) = (−1)^{C(t,2)}, where t = #{p | N : p ≡ 3 mod 4}. For N = pq with N ≡ 1 mod 4 this bit is exactly "is N a Blum integer".

**Why it might be poly.** Gauss sums with quadratic phases are poly-time for any modulus via reciprocity (theta transformation, Euclid on (a, N)). A_f(N) looks like "one Jacobi symbol plus a quadratic phase", which is just past the edge of that calculus.

**Obstruction (extraction, not information).** Expanding (y/N) through its Gauss sum, which needs primitivity, i.e. squarefree N, turns A_f(N) into exactly the Ramanujan sum c_N(1) = μ(N). So the known reciprocity maps the problem to itself; it does not shrink the modulus. The same calculation for Σ_x (x/N) e(cx^2/N) gives an involution c ↦ −(4c)^{-1}, again with no descent. The information is there. What is missing is a descent law.

**Cheapest decisive test.** (i) Verify the identities for all N < 10^5 (minutes). (ii) Lemma to attempt: the closure of {quadratic phases, linear phases, at most one Jacobi factor, CRT-uniform moduli} under known reciprocities consists of expressions whose CRT local factors are characters in p. If so, every output is a Dirichlet character in N times computable magnitudes, and μ(N) or (N′/N) can come out only from a reciprocity outside the calculus. That isolates the needed new law precisely: a uniform-local-factor product ∏_{p|N} ψ(p) with ψ not a character.

**Target.** μ/λ parity; the Blum bit. Not SEMIPRIME directly. Priority: medium (likely folklore, but a clean target statement).

### F2. DC-leak lemma: what classical sparse Fourier (and Cayley-graph spectra) can see on Z_N

**Mechanism.** Akavia–Goldwasser–Safra and Goldreich–Levin over Z_N find every τ-heavy Fourier coefficient of a query-access function f: Z_N → C in poly(n, 1/τ) time. A heavy coefficient at a frequency a with 1 < gcd(a, N) < N factors N. Lemma: if f is a CRT tensor product f = ⊗_p f_p, then the Fourier mass on the frequency set pZ_N is exactly |E f_p|^2·‖f_{N/p}‖^2. So sparse FFT finds a factor if and only if some poly-time computable f has a p-component with a non-negligible mean, i.e. is biased mod p.

**Why it might be poly.** AGS is genuinely poly-time and needs no knowledge of N's structure. It is the classical skeleton of Shor's algorithm.

**Obstruction (extraction).** (a) Algebraic recipes (ring operations, Jacobi symbols, polynomial maps) give local factors f_p that are "the same recipe at every p". By Weil/Deligne their means are O(d/√p), unless the recipe is degenerate over Q, in which case it is biased at every prime and the bias sits at frequency 0. (b) Archimedean recipes (interval indicators of residues) are not CRT products, but |1̂_I(a)| ≤ 1/(N‖a/N‖), so the mass on p-multiples is O(1/p^2) per coefficient and O(d/p) in total after a degree-d polynomial map (Erdős–Turán). (c) Exponentiation recipes h(a^x mod N) on Z_M put mass ~1/ord(a) on each peak unless h is a computable character on the orbit, and the only computable characters of (Z/N)^* found so far are powers of the Jacobi symbol (order 2). (d) Corollary: any Cayley graph on Z_N or (Z/N)^* with a poly-time membership test has spectrum equal to the DFT of its connection set, so its "factor eigenvalues" obey the same bound. Random walks mix in O(1) steps and see only uniform samples.

**Cheapest decisive test.** Brute-force DFTs for N ≤ 10^7 on a menu (Jacobi of quadratic and cubic polynomials, interval∘x^k, interval∘a^x on Z_{N−1} and Z_{N^2}, Jacobi autocorrelation products). Measure the non-unit mass against the predicted O(d/p). Prove the O(d/p) bound for the algebraic-archimedean grammar. This is a restricted no-go. Its value is the escape specification: one needs a poly-time function with Ω(1) bias mod p and none mod q, which is itself a factor detector.

**Target.** Factoring/SEMIPRIME through Fourier sampling. Priority: medium-low (expected to close the sub-direction cleanly, which is still useful).

### F3. Hyperbola versus line: SEMIPRIME from the divisor summatory function mod 8

**Mechanism.** d(N) = D(N) − D(N−1), where D(x) = Σ_{n≤x} d(n) counts lattice points under the hyperbola xy = x. For squarefree N, d(N) = 2^ω, so **D mod 8 alone decides ω = 2 versus ω ≥ 3 among squarefree N**, since d ≡ 4 versus 0 mod 8. In general v2(d(N)) = Σ_i v2(e_i + 1). D mod 4 is related to parity counts of the form Σ_m π(x/m^2) (n with d(n) ≡ 2 mod 4 are p^{e}·(square), e ≡ 1 mod 4). If I recall correctly, this is the mechanism Tao–Croot–Helfgott use to get the parity of π(x) in x^{1/2−c}; to verify. The partial hyperbola H(x, y) = Σ_{a≤y} ⌊x/a⌋ gives #{d | N : d ≤ y} = H(N, y) − H(N−1, y), and binary search on y then finds the least prime factor. So **poly-time H ⇒ factoring, while poly-time D (or D mod 8) ⇒ SEMIPRIME for squarefree inputs** without obviously giving factoring.

**Why it might be poly (the log-N angle).** Lattice points under lines with rational slope are poly(log) via Euclid and continued fractions (floor sums, the SL2(Z) self-similarity). In log coordinates the hyperbola is a line: log a + log b = log N. The obstruction is that the point set becomes log Z^2, which has no lattice symmetry. So "Fourier on log N" here becomes the question of whether the multiplicative semigroup admits an analogue of the Euclid descent that the additive lattice has. That is the cleanest formulation of the log-N hope I can find.

**Obstruction.** The best known algorithms for D(x) are about x^{1/3} (convex hull of lattice points under the hyperbola; Sladkey 2012 and earlier Vinogradov-style methods). Hull-walking methods are bounded below by the number of hull vertices, Θ(x^{1/3})-ish (Balog–Bárány type). That is a restricted lower bound for one method family only. Voronoi summation re-expresses Δ(x) through d(n) for n ≤ M, with error about x^{1/2}/M^{1/2}, so exactness needs M ~ x: self-referential. The information is clearly present; extraction is the open question, and no general lower bound exists.

**Cheapest decisive test.** (i) Write down the exact map D(x) mod 8 ↔ counts of {n ≤ x : v2(d(n)) = j} and its relation to semiprime-counting functions. If D mod 8 is equivalent to a parity of π_2-type counts (semiprime counting), the question is "how hard is π_2(x) mod 2?". (ii) Check whether the TCH parity-of-π(x) machinery extends to mod 8, and what exponent it gives. Even x^{1/2−c} would be informative about where the hardness sits.

**Target.** SEMIPRIME (squarefree inputs) through a summatory function mod 8. Priority: **high as a framing** (it turns the log-N intuition into a precise lattice-point question with known partial algorithms).

### F4. Class numbers mod 2^k as incomplete Jacobi sums, and the Gauss-factorial wall

**Mechanism.** Genus theory gives rk_2 Cl(D) = ω(D) − 1 for fundamental discriminants. For N ≡ 3 mod 4 squarefree, h(−N) = (2 − (2/N))^{-1}·Σ_{0<x<N/2} (x/N), an incomplete Jacobi sum of half length. Randomised reduction: for random small m with known factorisation and D = −Nm fundamental, v2(h(D)) = ω(N) + ω(m) − 1 exactly when the Rédei 4-rank vanishes, which happens with positive probability over m (Fouvry–Klüners statistics). So **SEMIPRIME ≤_R "compute h(D) mod 2^{O(log log N)}"**.

**Why it might be poly.** h mod 2 is computable: it is odd iff D is a prime discriminant, i.e. primality. The hierarchy h mod 2^k is a ladder of single-bit questions about a half-range character sum.

**Obstruction (extraction; strong).** L(1, χ_D) to 1/poly precision is poly-time under GRH via short Euler products, but h needs precision |D|^{-1/2}. Exact h(D) ⇒ factoring (raise random forms to the odd part of h, then square down to an ambiguous form). Worse, h mod 4 already looks hard for *primes*: Mordell's congruence ((p−1)/2)! ≡ (−1)^{(h(−p)+1)/2} (mod p), for p ≡ 3 mod 4 and p > 3, ties h(−p) mod 4 to a half-factorial, and no poly(log p) algorithm for n! mod p is known. For composite N, the Gauss factorial ∏_{x<N/2, (x,N)=1} x is a square root of ±1 mod N, and when it is a non-trivial one, its gcd with N factors N (Cosgrave–Dilcher study exactly these). So the class-number route to SEMIPRIME runs into the factorial wall.

**Cheapest decisive test.** (i) Numerically check the randomised reduction for N < 10^6 (PARI qfbclassno): the frequency of v2(h(−Nm)) = ω(m) + 1 for semiprimes versus 3-almost-primes. (ii) Lemma: derive the composite-N Mordell congruence (the Gauss factorial in terms of h and the genus structure). If it shows "h mod 4 for D = −Nm ⇒ a non-trivial square root of 1 mod N", the route is factoring-hard and should be closed.

**Target.** SEMIPRIME. Priority: medium (likely closes, but the closure itself is a good lemma: "class number mod 4 is factorial-hard").
### F5. Reciprocity for twisted second moments of L-functions at a composite modulus

**Mechanism.** Cotangent sums c_0(h/k) = −Σ_{m<k} (m/k) cot(π m h/k), which are values of the Estermann function D(s, h/k) = Σ d(n) e(nh/k) n^{-s}, satisfy an exact reciprocity in (h, k) ↔ (k, h) with an analytic period function (Bettin–Conrey). The twisted second moment M(h, k) = Σ_{χ mod k} χ(h)|L(1/2, χ)|^2 obeys Conrey's reciprocity M(h,k) ≈ M(−k,h)·(k/h)^{1/2} + main terms (Young; Bettin made it exact). Euclid descent therefore computes such moments in poly(log k) steps, given that the formula holds and its extra terms are computable.

**Why this could leak ω.** For k = N, orthogonality makes M(h, N) a weighted count over {(m, n) : hm ≡ n mod N, gcd(mn, N) = 1}. Removing the coprimality condition gives sums over a 2-D lattice of determinant N, which are poly-time (lattice reduction or theta transformation). Putting coprimality back by Möbius gives
M(h, N) = Σ_{d1, d2 | N} μ(d1) μ(d2)·T(h, N; d1, d2), with each T computable *if d1 and d2 are known*.
Any piece of T that depends on (d1, d2) only through a uniform-in-p function of gcd and lcm, say f(gcd) with f(p) = c for every p, contributes ∏_{p|N} (c − 1) = (c − 1)^ω. That is ω in closed form, by the same mechanism as F1.

**Obstruction.** If the composite-modulus reciprocity held with explicit terms computable from N alone, iterating it would compute M(1, N), whose main term contains φ(N), and that would be factoring. So the composite version must contain divisor-dependent terms. The precise question is what *shape* they take: size-like (∏(1 − 1/p), factoring-hard, Wall B) or count-like (c^ω). Information is present in both cases. Extraction needs either the composite reciprocity with a computable right-hand side, or a cancellation that removes the size-like terms.

**Cheapest decisive test.** (i) A pencil-and-paper derivation: run Young's or Bettin's off-diagonal analysis with the Möbius-over-d | N decomposition and list every term's dependence on (d1, d2). (ii) Numerically, compute M(h, N) exactly (via Hurwitz zeta) for N ~ 10^3–10^4 with ω = 1, 2, 3 and fit the h-dependence. Then test whether differences M(h, N) − M(h′, N), where the size-like main term cancels, have a residual that scales like c^ω.

**Target.** ω exactly (count-like leak), or at least a decision bit. Priority: **high** (concrete, literature-anchored, decided by one calculation, and it is the only reciprocity in this list that natively handles a sum over all characters mod N).

### F6. Salié sums: a guard rail with a 2^ω second moment

**Mechanism.** Salié sums have closed forms: for odd N and gcd(ab, N) = 1 (squarefree N, to be verified numerically for general N),
|S(a, b; N)| = √N·|Σ_{y^2 ≡ ab (mod N)} e(2y/N)|, where S(a,b;N) = Σ_x (x/N) e((ax + b x^{-1})/N).
So **a Salié sum mod N is the Fourier transform of the set of square roots of ab mod N**. For N = pq and ab = 1 the inner sum is 2cos(4π/N) + 2cos(4πu/N), with u a non-trivial square root of 1. O(n) bits of S(1,1;N) then give u, and gcd(u − 1, N) factors N. Averaging over squares b = x^2 with x known gives E_x |S(1, x^2; N)|^2/N ≈ 2^ω.

**Why it matters.** Salié sums appear inside Fourier coefficients of half-integral-weight Poincaré series (Kohnen plus space, Zagier's traces of singular moduli, Duke, Bruinier–Jenkins–Ono). Any "spectral" proposal that ends up evaluating a weight-1/2 or 3/2 coefficient with a modulus-N Salié term to O(n) bits is a factoring algorithm in disguise.

**Obstruction (extraction).** The single value is factoring-hard (shown above). The 2^ω moment needs per-sample Salié values. No reciprocity is known, because the explicit formula already moves the problem to square roots mod N.

**Cheapest decisive test.** Verify the composite-N formula numerically (including the sign and Jacobi factors). Then add "evaluates a Salié sum mod N" to the pre-reject filter.

**Target.** Guard rail, not an attack. Priority: low as research, high as a filter.

### F7. Major-arc localisation, and why coefficient extraction from Eisenstein series stalls

**Mechanism (unifying observation).** In every Fourier picture over Q/Z, the p-specific information sits on frequencies whose denominators are divisible by p: the non-unit frequencies of Z_N (F2), the q = p terms of Ramanujan expansions, the major arcs at a/p in the circle method, and the cusps of denominator dividing N for modular objects. Efficient algorithms reach two kinds of frequency: (i) small denominators q ≤ poly(n), which are computable but, if every prime factor of N exceeds Q, satisfy c_q(N) = μ(q) for all q ≤ Q (genuinely factor-blind; a rigorous restricted statement); and (ii) generic denominators near N via reciprocity, which carry only global (Jacobi-type) data.
Concretely, d(N) is the N-th Fourier coefficient of the real-analytic Eisenstein series E(z, s) at s = 1/2 (σ_{2s−1}(N) in general), and E(z, s) is poly-time evaluable at any z (reduce to the fundamental domain, then use the exponentially convergent expansion). Sampling at M nodes aliases coefficient N onto the progression N mod M. For prime M, the Hecke relation computes the untwisted M-node sum from 2 evaluations, E(z) and E(Mz).

**Obstruction (restricted).** Any algorithm that would work for every coefficient sequence of a given shape, i.e. one that treats d(·) as unknown, has to resolve one coefficient among about X/M aliases. Progression sums with moduli ≤ m0 span only about m0^2 dimensions (Farey frequencies), so it needs m0 ≳ √X. This is a valid information bound **only for sequence-oblivious linear methods**. The review's warning applies: d(·) is a fixed sequence, so a method that exploits its specific structure is not covered.

**Cheapest decisive test.** State and prove the oblivious-linear bound carefully, as a guard rail. Then state the escape specification: a non-oblivious step, for example one that uses multiplicativity of d to cancel aliases N + jM against computable values d(N + jM) when N + jM is prime (primality is in P). This sub-idea, "**alias cancellation using primality of the aliases**", is worth a quick experiment. Among the aliases N + jM, those that are prime have d = 2, which is known. If a positive fraction of the alias mass could be "explained" by poly-time-known values, the residual would concentrate on N. I expect the residual still has about X/(M log X) unknown composite aliases, but this has not been checked.

**Target.** Guard rail plus one cheap alias-cancellation experiment. Priority: medium-low.

### F8. Divisor counts as Fourier coefficients of the Farey measure

**Mechanism.** Two exact identities. First, #{d | N : d ≤ M} = Σ_{q≤M} c_q(N)·H(⌊M/q⌋)/q, with H the harmonic number: the N-th Fourier coefficient of a weighted Farey measure of order M. Second, the unweighted Farey exponential sum is Σ_{x ∈ F_M} e(Nx) = Σ_{q≤M} c_q(N) = Σ_{d|N, d≤M} d·M(M/d), where M(·) is the Mertens function. So a "fast Farey transform" (evaluating Σ_{x∈F_M} g(x) e(Nx) in poly(log M) time for nice g) would compute divisor data of N **and** Mertens values simultaneously. With M = √N, SEMIPRIME is decided by #{d | N : d ≤ √N} = 2.

**Why it might be poly.** The Farey sequence is generated by the Stern–Brocot tree, which has SL2(Z) structure, the same structure that makes Dedekind and Gauss sums fast. Sums over Farey fractions of quadratic phases are partly accessible through Rademacher/Kloosterman machinery.

**Obstruction (extraction).** The identity shows that any fast Farey transform also computes M(x) for x up to √N, which is not believed to be poly-time (best known is about x^{2/3}, Deléglise–Rivat; no poly algorithm is known). So the Farey route to d(N) must avoid computing Mertens values. The weighted version can avoid them only if the weights were tuned to cancel the Möbius structure, and they were (that is what the H(⌊M/q⌋) weights do), and then it is literally trial division up to M. This is information present with a sharp extraction trap.

**Cheapest decisive test.** None needed beyond the identity. It is a filter: any Fourier-over-Q/Z method summing over all denominators up to M either is trial division or computes Mertens. Priority: low (filter).
### F9. Cusps of X0(N) as cycles of a computable permutation

**Mechanism.** The cusps of Γ0(N) are the orbits of T = [[1,1],[0,1]] on P^1(Z/N). For squarefree N, the cycle lengths of T are exactly the divisors of N, so the number of cycles is d(N) = 2^ω. The same 2^ω shows up spectrally: it is the size of the scattering matrix of Γ0(N), the exponent of the Gamma factor in its determinant, and the number in the second term of Weyl's law. Separately, the number of fixed points of the Fricke involution W_N, which *is* computable without factoring, is a class number of −4N (and −N), so tr(W_N | S_2(Γ0(N))) is class-number data (Lefschetz; Yamauchi / Skoruppa–Zagier trace formulas).

**Why it might be poly.** T acts in poly time, and so does W_N. "Count the cycles of an explicit permutation" is a natural spectral question.

**Obstruction (extraction).** By Burnside, #cycles = E_k[Fix(T^k)] with Fix(T^k) = ∏_{p | gcd(k,N)} (p+1). Almost every k contributes 1, and the 2^ω comes from k ≡ 0 mod p, which occur with probability 1/p and weight about p. This is the heavy-tail sampling wall. The normalised trace is about 2^ω/N, so even a one-clean-qubit (DQC1) trace estimator cannot see it. The W_N route reduces to F4 (class numbers). The spectral invariants need a fundamental domain of index ψ(N), which is factoring-hard to even know.

**Cheapest decisive test.** None. This is a filter: "count cycles/orbits of a computable map whose small orbits encode divisors" is the rare-event wall again. Priority: low.

### F10. AKS in Fourier coordinates: the known-exponent wall for semiprime identities

**Mechanism.** AKS checks, in Z_N[x]/(x^r − 1) ≅ ∏_{d|r} Z_N[ζ_d] (a Fourier decomposition over Z_r), that the N-th power map acts like the Galois automorphism σ_N. For N = pq and f a common multiple of ord_r(p) and ord_r(q), on A = Z_N[ζ_r]:
- α^{N^f + 1} = α^{p^f + q^f} for all units α (semiprime Frobenius identity);
- α^{N^f} ≡ α^{q^f} (mod p) and ≡ α^{p^f} (mod q) (the Frobenius swap).
For k prime factors, the analogue is α^{∏(p_i^f − 1)} = 1, with the exponent an alternating sum of elementary symmetric polynomials in the p_i^f. So the "defect" s = N^f + 1 − (exponent) has size about N^{f/2} when ω = 2 and N^{2f/3} when ω = 3 (balanced factors).

**Lemma (the wall).** Suppose an identity "α^{E(N)} = σ(α) for all α ∈ A^*" holds for every semiprime N, with E poly-time computable and σ a computable automorphism. Reducing mod p, σ acts as Frob_p^j on each residue field, so (p^{f'} − 1) | (E(N) − p^j) for the local degree f'. If such E existed uniformly, then E(N) − (Galois part) would be a computable multiple of the group exponent of a large quotient, and Miller's argument (a multiple of λ factors N) would factor N. Concretely: fix p and let q vary over primes; then pq covers every unit class mod p − 1, so a fixed polynomial E ∈ Z[X] with (p − 1) | E(pq) for all primes p, q must vanish identically. **So no AKS-style identity at a known exponent can characterise semiprimes unless factoring is easy.** An AKS generalisation has to use a different kind of structure: additivity or linearity of a map, a norm or trace identity, or a two-exponent identity whose unknown part is guessable (poly-size).

**Why this is useful.** It answers Sera's AKS question negatively for the obvious family and points at what is left. The only unknowns that are "guessable" are small: p mod r and q mod r for small r. So the right object is an identity whose dependence on (p, q) is only through (p mod r, q mod r), which leaves poly(r)^2 cases to try. The Frobenius swap is such a candidate: σ_p and σ_q are determined by p mod r and q mod r. α^{N^f} mod p equals α^{q^f}, not a Galois conjugate, unless q ≡ p^j (mod p^{f'} − 1); that last condition is not guessable.

**Cheapest decisive test.** (i) Write the lemma carefully, including the σ-twisted version and the "guess p mod r" escape. (ii) Search small r for identities in A that depend on (p, q) only through their classes mod r and hold for all semiprimes up to 10^5 (brute force over a grammar of norm, trace and power expressions, with exponents in N and its digits mod r). An empty search with a proof sketch closes the AKS-exponent family. A hit is a lead.

**Target.** SEMIPRIME through an AKS-type identity. Priority: **high** (it answers the question Sera actually posed, and the search is cheap).

### F11. Berlekamp for integers, and why the generic model cannot be the barrier

**Mechanism.** Over F_q[T], counting the irreducible factors of a squarefree f *is* in P, and it is spectral: ω(f) = dim ker(F − 1), where F: a ↦ a^q is Frobenius on A = F_q[T]/(f) (Berlekamp). A has polynomial dimension and exponential size, and F is linear. The integer analogue is Z/NZ, which has 2^ω idempotents, and ω = dim_{F_2} (Z/N)^*/squares. But Z/N has dimension 1 over itself, no field of scalars and no linear Frobenius. AKS is the test "is x ↦ x^N additive on Z_N[x]/(x^r − 1)", i.e. "is the would-be Frobenius linear".

**Key structural point.** Any uniform algebraic computation over Z_N produces ring elements whose CRT components are "the same formula at every p". A constant like −1 at every prime is just the element −1, so **ring elements cannot count components**. Counts appear only through (i) sums over the whole ring (exponential), (ii) zero divisors (gcd, i.e. factoring), or (iii) reciprocity, which exploits the integer representation (Euclid) and so is non-generic. Jager–Schwenk (ASIACRYPT 2009) showed that computing the Jacobi symbol is as hard as factoring *in the generic ring model*, while it is in P. So **generic-model lower bounds cannot separate ω from P**, and any proof that ω ∉ P must survive the Jacobi example.

**Why it might be poly.** The only known way to beat the generic model is reciprocity (descent on the pair (a, N) using the integer structure). So the attack is: find a reciprocity for a second functional on (Z/N)^*/squares, independent of Jacobi, or for a "uniform local factor" product (F1, F5).

**Obstruction.** No second functional is known. Power-residue symbols in number fields (computable by de Boer–Pagano) restricted to rational arguments collapse to Jacobi or to 1. On their own groups (O_K/N)^* they give one functional each, of the same global-product type.

**Cheapest decisive test.** Lemma: classify functionals on (Z/N)^* computable by "Euclid-type descent" (algorithms whose recursion replaces (a, N) by (N mod a, a) with a sign rule depending on residues mod 8 or mod small m). Conjecture: every such functional is a Dirichlet character of a, times characters in N. A proof would show exactly what a new reciprocity must look like. A counterexample would be the breakthrough. Priority: medium (a theory anchor; it overlaps the existing jacobi-escape work, to check).

### F12. Calibration: pseudorandom spectra do not mean hard

**Mechanism.** Compute Walsh–Fourier spectra (degree weight, noise sensitivity) of 1_{prime}, 1_{semiprime}, μ^2, and λ on n ≤ 26-bit odd integers. Compare against nilsequence orthogonality (Green–Tao) and the AC^0 bounds (Green; Bourgain; Allender–Saks–Shparlinski).

**Point.** Primes are in P and look spectrally white (Mauduit–Rivat), so spectral flatness is not evidence of hardness. This lens yields only restricted-class lower bounds (AC^0, AC^0[p]) and should not be used to close general directions.

**Cheapest decisive test.** Already likely done in the repo (hardness work). If so, add the primes control. Priority: low (calibration).

### F13. Root numbers as Möbius values (Helfgott families)

**Mechanism.** E_N: y^2 = x^3 + x^2 − N has Δ = 16N(4 − 27N), and split multiplicative reduction at every p | N (a node with tangent slopes ±1). At p | 27N − 4 there is a node with slopes ±√−1, so it is split iff (−1/p) = 1. Hence w(E_N) = (computable)·μ(N)·μ(27N − 4) for squarefree arguments. By Dokchitser–Dokchitser parity, this is also the parity of the 2^∞-Selmer rank. A family with no auxiliary bad primes would give μ(N) as the **sign of a functional equation**, and L(E_N, 1) = 0 would be forced when μ = −1.

**Why it might be poly.** Root numbers are 1-bit global invariants. The sign of a functional equation can sometimes be found by evaluating the completed L-function at two symmetric points.

**Obstruction.** Λ(s) needs about √conductor ≈ √N coefficients. Local root numbers need the factorisation. 2-descent needs the bad primes. Helfgott already relates average root numbers in families to λ of polynomial values, so this is a reformulation of μ, not a new handle. Priority: low (literature note; it says "root number = Möbius" is known territory).

---

## Part B: numerical checks (run after Part A was written)

Scripts: `ideas/rerun-fourier/checks.py` (sympy and numpy; run `python3 checks.py F1 F1b F2 F4 F6 F6b F8 F9 F10`, about 10 minutes) and `ideas/rerun-fourier/checks2.py` (PARI via cypari2, about 5 minutes). Every row is **[empirical]** in the stated range. Nothing here is labelled [proved].

| idea | claim | range | result |
|---|---|---|---|
| F1 | Σ_x (x(x+1)/N) = μ(N) for squarefree odd N | odd N < 3000 | 1213/1213; non-squarefree N all have \|A\| > 1 (286/286) |
| F1 | ∏_{p\|N} G(1,p) = G(N′, N) and (N′/N) = (−1)^{C(t,2)} | squarefree odd N < 1200, ω ≥ 2 | 290/290 and 290/290 |
| F2 | DC-leak lemma, f = Jacobi(x(x+1)) | N = 11·13, 17·23, 31·37, 41·59 | exact to 1e−9 |
| F4 | Mordell: ((p−1)/2)! ≡ (−1)^{(h(−p)+1)/2} mod p | primes 7 ≤ p < 3000, p ≡ 3 mod 4 | 217/217 |
| F4 | the Gauss half-factorial ∏_{x<N/2,(x,N)=1} x of a squarefree semiprime is a **non-trivial** square root of 1 mod N, so it factors N by gcd | squarefree semiprimes < 3000 | 487/587 (83%); all 587 square to ±1 |
| F4 | ω(N) = 1 + min_m [v₂(h(−Nm)) − ω(m)], with m ranging over 1 and the first 40 odd primes (−Nm fundamental) | random products of 2 or 3 primes in [200, 3000) | ω = 2: 150/150; ω = 3: 145/148 (3 need more m) |
| F4 | genus theory r₂(Cl(−N)) = ω(N) − 1 | fundamental −N, N < 3000 | 0 mismatches |
| F6 | \|S(a,b;N)\| = √N·\|Σ_{y²≡ab} e(2y/N)\| | **all** odd N < 400, 4 pairs (a,b) | 635/635, including non-squarefree N |
| F6 | \|S(1,1;pq)\| pins the non-trivial root u, and every matching x gives a factor via gcd(x ± 1, N) | 143 semiprimes | 143/143 |
| F8 | Σ_{q≤M} c_q(N) = Σ_{d\|N, d≤M} d·M(M/d); weighted Farey sum = #{d \| N : d ≤ M} | 344 (N, M) pairs | 344/344 both |
| F9 | T-cycles on P¹(ℤ/N) have lengths exactly the divisors of N (squarefree) | N = 15, 21, 35, 105 | exact |
| F10 | α^{N^f+1} = α^{p^f+q^f} in ℤ_N[x]/Φ_r with f = lcm(ord_r p, ord_r q) | 4 semiprimes × r ∈ {5, 7, 9} × 3 random α | 36/36 |
| F13 | w(E_N)·(−1)^{ω(N)}·(−1)^{#{p \| 27N−4 : p ≡ 1 mod 4}} depends only on N mod 64 | **all** odd N < 6000 (not only squarefree) | yes |
| F13 | ω(N) mod 2 from **one** root number, after choosing a small k with 27kN − 4 prime | 300 random odd N in [10⁵, 10⁷) | 300/300 |

Two results came out stronger than Part A predicted. First, F13 gives (−1)^{ω(N)} itself, not μ(N): the reduction at p | N is split multiplicative for every exponent, because v_p(c₄) = 0. Second, the F4 family recovers ω exactly, not just "semiprime or not".

---

## Part C: overlap with the repository (read after Part A)

I read `SYNTHESIS.md`, `REVIEW_CHECKLIST.md`, every `ideas/*.md`, and the overlapping `work/` notes. The synthesis's withdrawn barriers are not treated as settled here.

| idea | closest prior items | what is new here | verdict |
|---|---|---|---|
| F1 conic sums / Blum bit | `analytic.md` #5, #13 ("g(p) = ζ_m for all p" framing); `reciprocity.md` Thms 1–2; `fourier.md` #6; `round8` #1 | the single-sum identity μ(N) = Σ(x(x+1)/N); the reciprocity orbit closing at c_N(1); ∏G(1,p) = G(N′,N) and the Blum bit (N′/N) | partial overlap; the identity is probably folklore; the closure lemma is the useful part |
| F2 DC-leak | `fourier.md` #3, #4, #7, #12, #14; `ramanujan-fourier.md` sampling no-go; `round8` #5, #7 | the exact tensor formula for the mass on pℤ_N; archimedean O(1/p) leak; the Cayley-graph corollary | **covered**; keep as a one-line filter |
| F3 hyperbola mod 8 | `bare-counts.md` (d(N) lives on xy = N, outside Barvinok); `analytic.md` Wall A; withdrawn floor-sum claim in `real-arith.md` | exact differencing d(N) = D(N) − D(N−1) means Wall A is not an obstruction to *exact* summatory algorithms; D mod 8 suffices for squarefree SEMIPRIME; partial hyperbola ⇒ factoring; best known cost Õ(x^{1/3}); log-coordinate framing | **new angle** |
| F4 class number mod 2^k | `classgroup.md` (2-rank = ω − 1; "v₂(h) ≠ r₂, so even exact h does not give ω"); `round3` C7 (Rédei) | randomising over multipliers m removes the 4-rank objection (verified); Mordell half-factorial link; the composite Gauss factorial factors 83% of semiprimes | **sharpens and partly corrects** `classgroup.md` |
| F5 twisted moments | `round7-hatch4` C3 (Dedekind sums at one a: collapsed); `reciprocity.md` (Kloosterman: no reciprocity) | averages over h, i.e. sums over all characters mod N, are where divisor data lives; Conrey/Young/Bettin reciprocity is a genuine two-parameter Euclid; the Möbius decomposition question (size-like versus count-like terms) | **new** |
| F6 Salié | `reciprocity.md` table ("Salié needs √ mod N"); `analytic.md` #5 | explicit factoring from O(n) bits of S(1,1;N); formula verified for all odd N; half-integral-weight filter | **covered**; filter |
| F7 major arcs | `ramanujan-fourier.md` (c_q(N) = μ(q) for q ≤ Q when all prime factors exceed Q); `round2` B7; `round8` #9; `fourier.md` #11 | Eisenstein aliasing plus Hecke at prime sampling moduli; the alias-cancellation-by-primality experiment | mostly covered; one cheap experiment |
| F8 Farey | `ramanujan-fourier.md` (truncation is trial division) | Farey exponential sum = Σ d·M(M/d) (divisors **and** Mertens) | new identity framing; filter |
| F9 cusps | `round3` C8 (dynamical zeta = divisor sums); `fourier.md` #8; sampling no-go | Fricke trace = class number, which routes into F4 | **covered**; filter |
| F10 AKS exponent wall | `semiprime-aks.md` Thm 2.1 (pass-rate version of the exponent argument); `frobenius.md` (AKS fixed space, Prop 4); SYNTHESIS §6.1 | the identity version via Miller (a computable multiple of λ factors N); the verified semiprime Frobenius identity and Frobenius swap; a search spec for identities that depend on (p, q) only through (p mod r, q mod r) | **partly new**; directly answers §6.1 |
| F11 Berlekamp / generic | SYNTHESIS §2 (Jager–Schwenk); `frobenius.md` Prop 4 (uniform-or-split); `hardness.md` Thm 1; `round3` A1; `higher-reciprocity.md` | the Berlekamp template ω(f) = dim ker(Frobenius − 1) as the exact function-field analogue; "Euclid-descent functional" classification conjecture | mostly covered; theory anchor |
| F12 calibration | `hardness.md` (Walsh experiments done); `fourier.md` #10 | primes-in-P control | **covered** |
| F13 root numbers | `round3` B5 ("root numbers = Liouville parity"; it **predicted no N-attached family depends on ω beyond a congruence**) | E_N: y² = x³ + x² − N is split multiplicative at every p \| N, so its root number carries (−1)^{ω(N)}; with a prime-selected multiplier, one root number gives ω mod 2 (verified). This **refutes B5's prediction**, while agreeing with its conclusion that the route equals the Liouville-type parity problem | **corrects** a prior claim |

Corrections to earlier notes that these checks support:
- `round3` B5: the "telescoping to a congruence" prediction is false. E_N is a counterexample (F13 rows of Part B).
- `classgroup.md` §3.2: "even exact h does not give ω" holds for one discriminant, but the family {h(−Nm)} gives ω exactly with high probability (F4 rows). This is moot for algorithms, since exact h already factors N, but it moves the question to h mod 2^{O(log n)}.
- `analytic.md` Wall A ("summatory, not pointwise") is not an obstruction for exact summatory algorithms: d(N) = D(N) − D(N−1). The whole cost is computing D exactly, best known Õ(x^{1/3}).
- `round8` #9 calls r₂, r₄, r₈ "cheap closed forms". They are divisor sums, and r₄ gives σ(N) for odd N, hence factoring.

---

## Part D: ranking

Ranked by expected value for SEMIPRIME or Ω: probability that the decisive step teaches something non-obvious, times how far it would move the project.

### Top 5

1. **F5. Reciprocity for twisted second moments at composite modulus.** This is the only reciprocity in the list that natively sums over *all* characters mod N, which is where divisor information lives. Decisive step: redo Young's or Bettin's off-diagonal analysis with the Möbius decomposition over d₁, d₂ | N and classify each term as size-like (∏(1 − 1/p), which means factoring) or count-like (c^ω). In parallel, compute M(h, N) exactly for N ≈ 10³–10⁴ with ω = 1, 2, 3 and test whether h-differences carry a c^ω residual. Either outcome is informative: a count-like term is a lead, and all-size-like closes the family with a reason.
2. **F10. The known-exponent wall for AKS-style semiprime identities.** This answers SYNTHESIS §6.1 directly. Write the lemma (an identity α^{E(N)} = σ(α) holding for all semiprimes yields a computable multiple of a large group exponent, hence factoring by Miller). Then run the brute-force search over identities whose dependence on (p, q) is only through (p mod r, q mod r), with poly(r)² guesses, checked exactly for all semiprimes and 3-almost-primes up to 10⁵. An empty search plus the lemma closes the exponent family. A hit is a lead.
3. **F3. Exact hyperbola counting mod 8.** Decisive step: derive the exact map between D(x) mod 8 and counts of n ≤ x by v₂(d(n)), then check whether Tao–Croot–Helfgott-type parity machinery extends from mod 4 to mod 8 and at what exponent. This turns "Fourier on log N" into a lattice-point question with known sub-√x algorithms, and it is the cleanest place to test whether multiplicative structure admits any Euclid-like descent.
4. **F4. Class numbers mod 2^k with multipliers.** The randomised reduction ω ≤_R {v₂(h(−Nm))} is verified. Decisive step: derive the composite-modulus Mordell congruence (the Gauss half-factorial in terms of h(−Nm) and the genus structure). If h mod 4 for D = −Nm determines a non-trivial square root of 1 mod N, as the 83% statistic suggests, the route is factoring-hard and closes with a theorem.
5. **F13. Root numbers as ω-parity, and uniform epsilon factors.** Verified: one root number of an explicit curve gives ω(N) mod 2. Decisive step: look for N-attached automorphic families whose local epsilon factor at every p | N is the same root of unity ζ_m with m ≥ 3; that would give ω mod m, and ω mod 6 already separates squarefree ω = 2 from ω = 3. Expected obstruction: such families seem to need characters of order m mod N, whose definition needs the factorisation. That is the precise point to check.

### Honourable mention

**F1.** The identity μ(N) = Σ_x (x(x+1)/N) and the Blum bit (N′/N) give clean single-sum targets. The closure lemma ("the Gauss-sum calculus only outputs characters in p") is the right statement of what a new reciprocity must do. This is worth a short note, but not a worker.

### Add to the pre-reject filter

- A method that evaluates a Salié sum mod N, or a Fourier coefficient containing one, to O(n) bits factors N (F6).
- A method that sums e(Nx) over Farey fractions of order M either is trial division or computes Mertens values (F8).
- Counting orbits or cycles of a computable permutation whose small orbits encode divisors is the rare-event sampling wall (F9, `ramanujan-fourier.md`).
- Sparse Fourier on ℤ_N needs a poly-time function biased mod p; algebraic recipes give O(d/√p) bias and archimedean ones O(d/p) (F2) **[sketch, restricted to those recipe grammars]**.
- AKS-style identities at a computable exponent cannot characterise semiprimes unless factoring is easy (F10) **[sketch]**.
