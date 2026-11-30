# Counting the prime factors of N: a synthesis

*Audited 2026-11-30 (PR #41). Updated the same day for the rerun round (PRs #42–#47), the
permutation-sign work (PR #49), the geometry and dynamics rerun (`ideas/rerun-geometry.md`, PR #50),
the survey of representations of multiplication (PR #51), the growing-shape identity work (PR #52),
the complexity-lens rerun (`ideas/rerun-complexity.md`, PR #53) and the Dickson-sign work (PR #54), and
corrected by an independent referee of PRs #49 and #51–#54 (`audit/referee-2026-11-30b.md`, PR #55).
This version replaces the synthesis at `e75ea97`.*

> **Status.** An external review and an independent audit
> ([`audit/AUDIT-2026-11-30.md`](audit/AUDIT-2026-11-30.md)) found that the previous
> synthesis's headline results do not hold as stated. The claimed separation "a bare
> ω-oracle does not factor N" is **withdrawn**; the "near-complete barrier map", its
> split-or-blind dichotomy, the three-hatch theorem and the "only one remaining cell" claim
> are **withdrawn as theorems**; the GRH "discharge" of the modular coordinate is
> **withdrawn**. The directions those arguments had closed (logarithmic, analytic and Fourier;
> residue-based; additive; representative-based) are **reopened**. What survives is a set of
> scoped experiments, some correct elementary facts and restricted-model results, and a
> clearer view of what a valid argument has to do. Every reviewer and worker now runs
> [`REVIEW_CHECKLIST.md`](REVIEW_CHECKLIST.md) and `python3 audit/counterexamples.py` before
> labeling a claim `[proved]`.
>
> **Rerun round (PRs #42–#47).** Five independent idea lists and one worker. The worker proved,
> inside a fixed-shape model, that no AKS-style identity of fixed shape separates Ω = 2 from
> Ω = 3 (§3.2, §6.1). The lists found several factor-free characterizations of μ(N), ω(N) mod 2
> and ω(N) (§3.4). Each is information present in N, and none is known to be efficiently
> computable. The round refuted one conjectured lemma (`rerun-algebraic.md` C4) and corrected six
> statements in older notes, one of them in this file (§4.2). The 62 candidates are deduplicated
> into 13 mechanisms and ranked in [`ideas/rerun-merged.md`](ideas/rerun-merged.md); §7 gives the
> next round.
>
> **Permutation signs (PR #49, [`work/permutation-sign.md`](work/permutation-sign.md)).** The
> power-map sign identity is proved for every valid exponent and extended to every odd N: a layered
> power map has sign (−1)^{(N − d(N²))/2} = λ(N)·(−1/N). Dickson, Rédei and étale-algebra families
> have closed-form signs; each one that is not a congruence function is μ, λ or a Jacobi symbol of a hidden
> integer, none known to be computable without the factors. An exact criterion says which sign
> families reduce to Jacobi symbols, and it corrects two classifications in the wildcard list (§4.2).
> Every sign examined is either a congruence function of N or equivalent, under randomized
> reductions, to μ, λ or a Jacobi symbol of a hidden integer such as φ(N). No reciprocity law exists
> for power-map signs, and proving one of these signs hard would separate UP ∩ coUP from ZPP. A sign
> decides SEMIPRIME under the promise Ω ∈ {2, 3}; bounded sign families cannot decide it without one
> (§6.1, §6.3).
>
> **Geometry and dynamics rerun ([`ideas/rerun-geometry.md`](ideas/rerun-geometry.md)).** Twelve ideas
> from elliptic curves mod N, isogeny graphs, modular curves, maps on ℤ/N and cohomology, written before
> reading the repo. Nine land in existing hubs. New and small: multiplication by m on E(ℤ/N) has sign
> (m / #E(ℤ/N)) when every #E(𝔽_p) is odd, a second family of Jacobi symbols of hidden integers (§3.4);
> a permutation family defined by one Presburger formula has an eventually periodic sign, so it can
> never give μ or λ (§6.3); isogeny-graph statistics over ℤ/N are CRT products and reduce to census
> counts or class numbers. The queued search for a Euclid-type recursion for Σ_{0<a<x} (a/D) mod 8 was
> run and is null on the forms tested (§6.4).
>
> **Representations of multiplication (PR #51,
> [`work/multiplication-representations.md`](work/multiplication-representations.md)).** Twenty-six ways of
> writing multiplication (digits, logarithms, composition, operators, quaternions, lens spaces, dynamics,
> units, modular forms and others) were examined for a framing in which Ω, SEMIPRIME or factoring falls out.
> None does classically. The cost of reading the factorization reappears as conversion, size about N, an
> exponential search, a birthday collision, a witness-borne average, or a quantum model (Shor). The survey
> adds a design specification, two small results (fixed families over ℚ see only thin sets; explicit
> N-units factor N), four experiments, one ledger correction and the Bach–Charles statement (§6.6).
>
> **Growing-shape identities (PR #52, [`work/growing-identity.md`](work/growing-identity.md)).**
> AKS-style tests whose ring grows with N, as AKS's r does. Unrestricted, this is exactly the question
> whether SEMIPRIME ∈ P: once the ring may grow, zero tests read N by CRT, and one zero test can decide
> any circuit (Prop 0). A general no-go would be a circuit lower bound for a problem in NP ∩ coNP, so
> the negative results are restricted. A nested conjunction of pure fixed-shape identities that
> accepts every large semiprime accepts every N whose prime factors avoid a finite set of bad primes,
> so it is trial division (Thm A). Introspection conjunctions at a shape fixed by the size accept a
> vanishing fraction of balanced semiprimes once r ≥ n^{1+δ} (Thm C). Every kernel certificate on a
> uniformly sampled group containing the constants, or on a norm-one torus, is a factorization, so such a
> test certifying Ω ≥ 3 with pass rate ≥ 1/poly(n) on a δ-fraction of balanced pqr would factor a
> δ/2-fraction of balanced semiprimes (Thm B). Ten growing families, screened on every
> odd N in [1001, 100001] and on 4,400 random 48- and 62-bit inputs, gave no candidate. A Korselt
> census to 10¹² finds Ω = 3 coverage falling like X^{−0.75}, and the torus families fire on Ω = 2
> only at twin-prime products (§3.1–§3.3, §6.1).
>
> **Complexity-lens rerun (PR #53, [`ideas/rerun-complexity.md`](ideas/rerun-complexity.md)).** Twelve
> ideas from derandomization, SZK, proof complexity, algebraic circuits and dequantization, written
> before reading the repo; seven were already here. New: SEMIPRIME ∈ SZK by one Entropy Difference
> instance [sketch], and a reduction of [ω ≤ k] to a quadratic-residuosity oracle with 2^{O(k)} queries
> (O(1) for SEMIPRIME's [ω = 2]; the unrestricted "ω ≤ QR" is withdrawn by the referee) that is provably
> blind to square factors when sampled, which leaves SQUAREFREE ≤ QR as the open arrow (§1); the observation that a
> fixed formal identity in (ℤ/N)[X] is testable in coRP (Agrawal–Biswas), so AKS's growing r is
> derandomization, with a sketch that such identities have p-automatic local verdicts, a model that
> Thm A of PR #52 does not reach (§6.1); the torus liar groups C_h × C_h, found independently of
> PR #52's Prop K, which give the pass rate of the Lucas torus test at every pq (§3.1); and a lemma that
> an unconditional blindness theorem for any polynomial-time invertible encoding of N implies
> P ≠ NP, proposed as checklist line A.11 (§7).
>
> **Dickson signs (PR #54, [`work/dickson-signs.md`](work/dickson-signs.md)).** This answers Question 6.5
> of the permutation-sign note as far as it goes. The full Dickson family D_k(x, a) has sign
> ((a/N)·|T_a(ℤ/N)| / k) on every odd N, where T_a is the conic x² + ay² = 1; a = −1 gives (φ(N)/k) for
> every N. For each fixed a, the oracle reveals one hidden quadratic field. Two values of a decide
> quadratic residuosity modulo every Pell-free N. That includes every balanced N with at most three prime
> factors, but not every balanced N with four (13·17·19·29 is exceptional; referee). So on Pell-free N the
> two-parameter oracle sits above QR in the map of §1. It decides [ω ≤ 2], and so SEMIPRIME, on every
> squarefree N without an exceptional pair of prime factors (the referee's coding bound). It estimates ω
> with 2^{O(ω)} queries on Pell-free N. Computing the signs, even for most k, is at least as hard as
> QR. The hidden order would factor N
> completely, and its squarefree kernel would factor balanced semiprimes. But extracting the kernel from
> the signs is a hidden-quadratic-field problem with no known classical method. Whether the oracle factors
> N, and whether it detects square factors, stay open (§1, §3.4, §6.3).
>
> **Referee round (PR #55, [`audit/referee-2026-11-30b.md`](audit/referee-2026-11-30b.md)).** An
> independent referee re-derived the proofs of PRs #49 and #51–#54 and checked them with 31 new numerical
> tests. Every theorem with a complete proof stands, except that Dickson Cor 3.3(c) needed a caveat.
> Several summary sentences did not stand, and are corrected here and in the notes. Balanced moduli can
> be Pell-exceptional once they have four prime factors (13·17·19·29), so the Dickson QR test and its ω
> count hold on Pell-free N only. The Dickson SEMIPRIME decision on squarefree inputs survives with a new
> proof: when no pair of prime factors is exceptional, the exceptional sets form a binary code of minimum
> weight 4, which covers at most 1/8 of the units. "ω ≤ QR" holds as [ω ≤ k] ≤ QR with 2^{O(k)} queries,
> which is all SEMIPRIME needs. The NR placement of squarefreeness was vacuous as worded. "Every closed
> form needs the factors" fails for even-degree étale algebras. Lens-space homotopy is one Jacobi
> symbol for Blum semiprimes. Step (c) of R2 is answered only for sampled kernels and size-fixed shapes.
>
> **SQUAREFREE versus QR (PR #56, [`work/squarefree-qr.md`](work/squarefree-qr.md)).** The open arrow
> SQUAREFREE ≤ QR of §1 stays open in the real model, where N is given and QR may be asked about any
> integer. Three things are settled. QR mod N, and k-th-power residuosity for every k coprime to N, depend
> only on a mod rad N, and as functions QR and the Jacobi symbol carry exactly (rad N, core N), so pq and
> p³q have identical oracles. In a generic group model (N given, group elements behind handles, QR,
> Jacobi and any residuosity exponents coprime to N as oracles), every algorithm's view is simulated in
> polynomial time from N and the isomorphism type of (G/G^K, Jacobi). For QR that type is ω(N), so QR can
> be removed from generic algorithms on ω = 2 inputs **[proved, model GG; elimination, not separation]**.
> On the positive side, quartic residuosity sees some square factors: "Jacobi is trivial on
> {h : h² is a fourth power}" together with "−1 is not a square" certifies a square factor. It never fires
> on squarefree N and fires on p²q exactly when p ≡ 3 and q ≡ 1 (mod 4), a quarter of random p²q. The
> 2-power hierarchy reaches 1/3 of random p²q, the ceiling for generic use of residuosity exponents coprime
> to N. Relative to QR, SEMIPRIME is equivalent to SQUAREFREE on ω = 2 inputs, where the deciding
> information is the conductor of the free Jacobi character. A reduction,
> if one exists, must use constants, addition or integer operations on N that are not ring operations
> mod N.
>
> **Cube factors and fixed prime powers (PR #57, [`work/cubefree.md`](work/cubefree.md)).** Sera asked
> whether a prime to a power above 2 is easier to detect, for any one power. In the worst case it is not:
> N is squarefree iff N^{k−1} is k-free, so a polynomial-time test for p^k ∣ N with any single fixed k
> would put SQUAREFREE in P **[proved, elementary]**. For exponential algorithms it is: all p with p^k ∣ N
> are found in N^{1/(4k)+o(1)} (Harvey–Hittmeir 2022), so squarefreeness takes N^{1/8} (not N^{1/6} as this
> file said) and cubefreeness N^{1/12}. Balanced p^k q costs N^{1/(k+1)²} by the BDH lattice, which needs
> the top 1/(k+1) of p's bits as a hint; an fpylll run matches the predicted bound within one bit for
> k = 1, …, 6, and the hint-free lattice is diagonal, so inside that family the decision costs as much as
> the search **[checked; restricted to BDH lattices]**. The cubic residue symbol on (ℤ[ζ₃]/N)^× is
> computable without factoring and has conductor c₃(N) = ∏_{3∤v_p} p; N is cubefree iff N ∣ c₃(N)². Reading
> c₃(N) is the squarefree decomposition problem again. In the generic group model a cubic certificate
> ("the cubic symbol is trivial on {h : h³ ∈ G⁹}" and "ζ₃ is not a cube") never fires on cubefree N and
> fires on 2/9 of random p³q; the ceiling is 1/4 for cubes against 1/3 for squares, and 1/(ℓ + 1) for a
> prime exponent ℓ **[proved, model GG]**. So residue methods see cubes less often than squares, while
> lattice methods see them more cheaply. Relative to QR, [Ω = 3] reduces to CUBEFREE, and on ω = 2 inputs
> CUBEFREE reduces back to [Ω = 3].

## Executive summary

**The question.** Can Ω(N) (prime factors with multiplicity) or ω(N) (distinct prime
factors) be computed in time polynomial in n = log₂N? Sera conjectures yes. The sharpest
first case is the decision problem **SEMIPRIME: is Ω(N) = 2?**, open as far as the project
knows, and now the project's focus together with k-almost-primality.

**Where it stands.** No algorithm has been found and no impossibility has been proved. The
project has **not** established a nearly complete barrier map, a counting-versus-factoring
separation, or a unique remaining route to the conjecture. It has produced:

- experiments with honest controls, including the discovery that a theta-function "signal"
  was a size leak (AUC 0.78 → 0.51 once size is controlled), null results for the specific
  features, sizes and classifiers tested, an exhaustive screen of 41 fixed-shape identities
  on every odd N ≤ 30,000 with no survivor, and a screen of ten growing-shape families on every
  odd N in [1001, 100001], also with no survivor (§3.3);
- a few correct elementary facts: gcd(f(N), N) = gcd(f(0), N); coprime bases; a large-factor
  counting bound; the arithmetic-derivative leak (pq)′ = p + q; the downward reduction
  between almost-primality tests; the powering reduction that makes every fixed k-free test at
  least as hard as squarefreeness; and, from the rerun, leak lemmas that expose disguised
  factoring (§3.1);
- restricted-model results that are correct inside their models: generic ring, a generic group
  model with residuosity oracles (where QR is worth only ω(N)), uniform-prime CRT model, fixed
  character families, finite automata (prior art: Coons 2010), fixed-shape
  identity programs, factorization over ℚ of fixed polynomial families, and nested or size-indexed
  conjunctions of identities whose ring grows with N (§3.2). Without such a restriction,
  growing-shape identity tests for SEMIPRIME exist iff SEMIPRIME ∈ P, so an unrestricted no-go
  would be a circuit lower bound (§6.1);
- factor-free characterizations: μ(N) as a single Jacobi sum and as the sign of one explicit
  permutation, λ(N) as the sign of another, all with complete elementary proofs, and ω(N) mod 2
  as a root number (§3.4). These are information, not algorithms: the permutation signs are
  equivalent to μ and λ themselves under randomized reductions (§6.3), and the Dickson signs, once
  their second parameter varies, are at least as hard as quadratic residuosity (§1).

**The central error** was treating information *present* in an encoding as if that settled
whether it can be *efficiently extracted*. O(n) bits of log N recover N; a single residue
modulo 2^{n−1} recovers N; residues at about 0.7n small primes recover N. Arguments that
called such data "blind to ω" were false, and arguments that conditioned on such data were
vacuous. A second recurring error was treating matching distributions (a Gaussian limit,
equal means) as if they gave an indistinguishable simulation (§4).

**What next.** The merged ranking (§7) puts first the question all five idea lists reached
from different sides: whether any reciprocity-type descent can compute a product of
non-character local factors, such as μ(N) (§6.3). For permutation signs the congruence-level
answer is now exact: a sign family reduces to Jacobi symbols iff its local sign, restricted to the
family's domain, extends to a character. Next come two single calculations that could
each close a hub (class numbers mod 2^k, §6.4; twisted second moments at composite modulus,
§6.2), and one lattice-point experiment. The growing-shape form of the AKS question now has a model
and restricted answers; what stays open there is AKS's own shape rule and single-ring programs of
poly(n) degree (§6.1).

---

## 0. Labels

**[proved]** complete proof at the stated level. **[proved, model M]** a theorem inside
model M only; it must keep that label wherever it is used. **[empirical]** numerical
evidence within the tested features, sizes, distributions and classifiers. **[known]**
prior art. **[sketch]** an unreviewed argument. **[withdrawn]** false as stated, or not
established by its proof. **[refuted]** a conjecture shown false. **[open]**. A claim
downstream of a withdrawn or gapped lemma is itself withdrawn until repaired.

---

## 1. The problem

For N = ∏ pᵢ^{aᵢ}: ω(N) = #{pᵢ}, Ω(N) = Σ aᵢ, μ(N) (zero unless squarefree, else (−1)^ω),
λ(N) = (−1)^Ω.

- **SEMIPRIME** is Ω(N) = 2: N = p² or N = pq. It is **not** ω(N) = 2: ω(12) = 2 but
  Ω(12) = 3, and p²q has ω = 2. Distinct-prime RSA moduli are SEMIPRIME plus squarefree.
- **k-almost-primality** T_k(N) = [Ω(N) = k]. Since Ω(2N) = 1 + Ω(N),
  T_k(2^{k−j}N) = T_j(N) for j ≤ k: a polynomial-time test for any fixed k gives one for every
  smaller k. The reverse is not known. T_1 is primality (in P by AKS), so the first open
  level is T_2 = SEMIPRIME. **[proved, elementary]**
- **Where the difficulty is.** If Ω(N) ≥ 3 then N has a prime factor ≤ N^{1/3}. So on inputs
  promised to have no prime factor ≤ N^{1/3}, SEMIPRIME is just compositeness, which is in P.
  Among the hard instances are balanced semiprimes pq set against products of three or more
  large primes; on those, a SEMIPRIME test decides whether a composite N has a prime factor
  below N^{1/3}, without finding it. (Unbalanced pq against pqr is hard too.)
  **[proved, elementary; folklore]**
- **Best known algorithms.** The same observation gives deterministic Õ(N^{1/6}) algorithms
  for Ω, ω, μ, λ, squarefreeness and SEMIPRIME: remove every prime factor up to N^{1/3} with
  Pollard–Strassen, then apply AKS and a square test to the cofactor. The best known
  deterministic factoring algorithm takes Õ(N^{1/5}) (Harvey 2021; Harvey–Hittmeir 2022). The
  gap is between best known rigorous deterministic algorithms only; randomized and heuristic
  factoring (ECM, NFS) is subexponential. **[known, elementary]** (`rerun-wildcard.md` W2)
  Squarefreeness alone is faster: Harvey–Hittmeir (Res. Number Theory 2022) list every p with
  p^r ∣ N in N^{1/(4r)+o(1)}, so squarefreeness takes N^{1/8+o(1)} and cubefreeness N^{1/12+o(1)}.
  **[known]** (`work/cubefree.md` §2)
- **Relation to factoring.** FACTOR ∈ P implies all of ω, Ω, μ, λ, SEMIPRIME, squarefreeness
  in P. In the other direction φ(N) and σ(N) are factoring-equivalent (Miller 1976;
  Bach–Miller–Shallit 1986). For ω, Ω, d(N), SEMIPRIME, squarefreeness and quadratic
  residuosity, **no reduction from factoring is known**; quadratic residuosity reduces *to*
  factoring, and the converse is open. **[known]** (The previous synthesis called d(N)
  factoring-equivalent; no such result is known.)
- **Complexity placement.** The factorization certifies either answer, so SEMIPRIME and each
  T_k are in NP ∩ coNP, and in BQP by Shor. **[known]** For x uniform on the units mod N,
  H(x) − H(x² mod N) = ω(N), which puts {N : ω(N) ≤ k} in SZK for every k through Entropy
  Difference **[sketch]** (`rerun-wildcard.md` W4). The kernels of x ↦ x^N on (ℤ/N)^× and
  (ℤ/N²)^× differ in size by the factor N/rad N, which adds log₂(N/rad N) to the gap: one Entropy
  Difference instance then has gap ω(N) + log₂(N/rad N), exactly 2 on squarefree pq and at least 3
  on every other composite that is not a prime power, so SEMIPRIME itself is in SZK **[sketch]**
  (`rerun-complexity.md` K3; prior art to check: Boyar–Friedl–Lund 1989 on squarefreeness). Like
  NP ∩ coNP, SZK membership says nothing about P.
- **Below quadratic residuosity.** Let QR be an oracle that decides whether a is a square mod N.
  For odd non-square N and a uniform unit a, P(QR | Jacobi = +1) = 2^{1−ω}, so [ω ≤ k] ∈ BPP^QR with
  2^{O(k)} queries, and [ω ≤ k] ∈ P^QR with 2^k·O(log²N) queries given GRH for Dirichlet L-functions
  modulo N (Bach's bound for the single modulus N, in range). [ω = 2] takes O(1) queries. Reading ω
  itself this way takes about 2^ω queries, polynomial only when ω = O(log n), and no polynomial-time
  reduction of the function ω to QR is known (the referee's correction of "ω ∈ BPP^QR",
  `audit/referee-2026-11-30b.md` §4). QR queried at random units is blind to square factors:
  (Jacobi, QR) has the same law on pq and p²q. So SEMIPRIME ≤ QR + SQUAREFREE, and whether SQUAREFREE
  reduces to QR is open. It is still open in the real model, but more is now known
  (`work/squarefree-qr.md`). QR mod N, and every k-th-power residuosity with gcd(k, N) = 1, depend only on
  a mod rad N, and as functions QR and the Jacobi symbol carry exactly (rad N, core N), so they coincide
  on pq and p³q **[proved, elementary]**. In a generic group model (N given, elements behind handles) QR
  is worth ω(N) and nothing more, so it can be removed from generic SQUAREFREE algorithms on ω = 2 inputs
  **[proved, model GG; elimination]**. Quartic residuosity with Jacobi certifies a square factor on a
  quarter of random p²q, never firing on squarefree N **[proved; randomized, one-sided]**. Relative to
  QR, SEMIPRIME is equivalent to SQUAREFREE restricted to ω = 2. Given GRH modulo N (Bach's bound, as
  above), an N-th-power-residuosity oracle decides whether gcd(N, φ(N)) = 1. That implies squarefreeness, so a "yes" certifies it, but a "no" does not separate
  pq with q ∣ p − 1 from p²q. (The earlier wording, "SQUAREFREE reduces to NR on the slice", was vacuous:
  every N on the slice is squarefree.) With a λ oracle, SEMIPRIME takes Õ(N^{1/8}): remove the factors up to N^{1/4}, then one
  query. **[proved, elementary; deterministic forms given GRH]** (`rerun-complexity.md` K1) These are
  upper bounds, not separations.
- **Above quadratic residuosity: Dickson signs.** Let O(a, k) be the sign of the permutation
  x ↦ D_k(x, a) of ℤ/N, with D_k the Dickson polynomial and k a prime above N + 1. Then
  O(−x, k)·O(−1, k) = (D/k) with D = (x/N)·∏_{p ∣ N, (x/p) = −1}(p² − 1). This is +1 at every k when x is
  a square mod N, and −1 at about half of the primes k otherwise, unless that product is a perfect square
  (S(x) is then "exceptional"). A two-prime coincidence needs q > 3.6p (Lemma 3.2), so N with at most
  three prime factors, all within a factor 3.6 of each other, are Pell-free; every balanced semiprime is.
  Larger coincidences do occur among balanced primes: S = {13, 17, 19, 29} has ∏(p² − 1) = 120960²
  (`audit/referee-2026-11-30b.md` §3.2, withdrawing "they never occur for balanced inputs"). Hence
  QR ≤ O on Pell-free N, and [ω ≤ k] ≤ QR ≤ O ≤ FACTOR. The [ω ≤ 2] decision needs less than
  Pell-freeness. The exceptional sets form a binary linear code; when no pair of prime factors is
  exceptional its minimum weight is 4, so by the Singleton bound at most 1/8 of the units are taken for
  squares when ω ≥ 3. So O decides SEMIPRIME on every squarefree N without an exceptional pair, balanced
  inputs of any ω included. **[proved; unconditional with O(n²)-bit primes k, O(n)-bit under GRH]**
  (`work/dickson-signs.md` Thm 3.1, Lemma 3.2, Cor 3.3; referee Prop R) Whether O also detects square
  factors, which sampled QR cannot (K1c) and generic QR cannot either (`work/squarefree-qr.md` Cor 5.1),
  is open.
- **Approximation is no easier in the worst case.** Ω(N) = Ω(N^k)/k, so approximating Ω within
  additive (log M)^{1−ε} for every M is as hard as computing it exactly. Likewise
  d(N^k) = ∏(k·aᵢ + 1), so a constant-factor approximation of d at powers of N gives ω exactly,
  and a factor below √2 decides SEMIPRIME; exact values at k ≤ n + 1 give Ω as well, by
  interpolation. **[proved, elementary; novelty unchecked]** (`rerun-analytic.md` A12,
  `rerun-complexity.md` K1e) An algorithm can detect perfect powers, so this is an equivalence of
  worst-case difficulty, not a shortcut.

---

## 2. The known landscape

- **In P:** gcd, modular exponentiation, the Jacobi symbol (reciprocity), AKS primality,
  perfect-power detection (Bernstein), hence prime-power detection. Polynomial squarefree
  factorization over 𝔽_q is easy via gcd(f, f′); its integer analogue is exactly what is not
  known. **[known]**
- **Not known in P:** integer squarefreeness (best known deterministic N^{1/8+o(1)}, Harvey–Hittmeir
  2022; before that N^{1/6+o(1)} via Pollard–Strassen, as surveyed by Booker–Hiary–Keating 2015, who also
  give a GRH-based method conjectured to run in subexponential time; Mulder 2023 computes the squarefree
  decomposition in heuristic subexponential time with class groups), cubefreeness and every fixed k-free
  property (each at least as hard, via N ↦ N^{k−1}), ω, Ω, μ, λ, d, SEMIPRIME, quadratic residuosity mod
  composite N, deciding whether N is a sum of two squares. **[known]** (`work/cubefree.md` §1–§2)
- **Analytic theory** (Hardy–Ramanujan, Erdős–Kac, Selberg–Delange, Dirichlet series with
  Euler products) describes averages and distributions. Reading a single coefficient at a
  specific N by Perron/Mellin inversion is not known to be cheap. These are known
  **obstacles**, not impossibility theorems. **[known]**
- **Restricted lower bounds.** μ and λ have vanishing correlation with AC⁰ (Green 2012;
  Bourgain); squarefreeness and primality are not in AC⁰. ω and Ω are not k-regular and λ is
  not k-automatic for any k ≥ 2 (**Coons 2010**, J. Théor. Nombres Bordeaux 22, Thm 3.4 and
  Thm 1.4). In the generic ring model, Jacobi is factoring-equivalent (Jager–Schwenk 2013)
  although Jacobi ∈ P, so generic lower bounds over-state hardness. Each of these says a
  particular model cannot compute these functions. None says polynomial-time algorithms
  cannot. **[known]**
- **Oracle factoring.** Oracles for φ, σ, the Carmichael function, multiplicative orders and
  elliptic-curve point counts factor N (Miller; Bach–Miller–Shallit; Morain–Renault–Smith
  2018; Dąbrowski–Pomykała–Shparlinski 2019). No such result is known for ω, Ω or d.
  **[known]** The precise sense in which a count is weaker is per query: an ω answer has
  O(log n) bits, so O(1) ω-queries can always be eliminated by guessing (§5). That says
  nothing about reductions that use many queries.

---

## 3. What the project established

### 3.1 Correct elementary facts

- gcd(f(N), N) = gcd(f(0), N) for f ∈ ℤ[x]; an explicit integer Q is either coprime to N or
  yields a factor via gcd(Q, N). **[proved]**
- Coprime bases ("factor refinement") of poly(n) integers are computable in polynomial time
  using gcd and exact division, and ω is additive over a coprime base. **[known]**
  (Bach–Driscoll–Shallit 1993; Bernstein 2005)
- #{r > z prime : r ∣ Q} ≤ log Q/log z. For Q = f(N), deg f = d, coefficients ≤ C, this is at
  most (d·log N + log C)/log z, which is O(1) only when d = O(1) and log C = O(log N).
  **[proved]**
- The arithmetic derivative satisfies (pq)′ = p + q, so an efficient N′ factors squarefree
  semiprimes via x² − N′x + N. A good test for whether a proposed invariant has silently
  become factoring. **[known, folklore]**
- ω(n) = Σ_p (1 + c_p(n))/p with Ramanujan sums c_p; only p ∣ n contribute, so any truncation
  is trial division. **[proved]**
- r₂(Cl(−4N)) = ω(N) − 1 + [N mod 8 ∈ {0, 1, 5}], checked for N < 8000. **[known]** (genus
  theory)
- For p ∣ N, p ∤ a: p ∣ ⌊N/a⌋ ⟺ p ∣ (N mod a). **[proved]**
- The almost-primality reduction and the N^{1/3} observation of §1. **[proved]**
- **Leak lemmas from the rerun.** Each turns a class of proposals into factoring in disguise.
  The full filter is in [`ideas/rerun-merged.md`](ideas/rerun-merged.md) §6.
  - *Residue leakage.* If a procedure's output depends on (p mod r, q mod r) for N = pq, running
    it for the primes r ≤ O(n log n) gives p + q mod ∏r > N, hence p + q and the factors. So an
    identity or test indexed by guesses of p mod r needs a guess-independent passing set.
    **[proved, elementary; folklore]** (`rerun-algebraic.md` structural fact F3)
  - *Localisation.* A procedure that counts the prime factors, or divisors, of N in an arbitrary
    size window factors N by bisection. A poly-time partial hyperbola count Σ_{a≤y} ⌊x/a⌋ is an
    example. A fast Ω algorithm therefore has to be global. **[proved, elementary]**
    (`rerun-analytic.md` A3, `rerun-fourier.md` F3)
  - *Continuous leak.* For N = pq, a real invariant that is a strictly monotone function of p + q
    (given N), computable precisely enough to separate integer values of p + q, gives p + q by
    bisection and hence the factors. Coppersmith lowers the precision needed to relative
    N^{−1/4}. **[proved, elementary, for the monotone form]** (`rerun-analytic.md` A2)
  - *Known order.* If |G(𝔽_p)| = Q(p) and |G(ℤ/N)| = Q(N) for all squarefree N, with Q a fixed
    polynomial, then Q = x^k. This is why Pocklington, Lucas, ECPP and AKS certify primes only.
    **[proved, elementary]** (`rerun-algebraic.md` structural fact F4)
- **Korselt is testable, and sparse.** "N is Carmichael" says the subgroup {a : a^{N−1} = 1} is
  all of (ℤ/N)^×, so random bases decide it with one-sided error (co-RP), and Bach's bound makes
  the test deterministic under GRH. No pq and no p²q is Carmichael, so a pass certifies Ω ≥ 3,
  but only on a sparse set: below 10⁶ there are 43 Carmichael numbers and no Carmichael pq.
  **[known ingredients]** (`rerun-algebraic.md` C16)
  - *Torus analogues and Ω = 2.* For odd primes p < q not dividing d, the norm-one torus tests T(d)
    (exponent N + 1) and L(d) (exponent N − (d/N)) accept pq only if q = p + 2, and T(−3) and L(−3)
    accept every twin-prime product with p ≥ 5. The Fermat test with pass rate ≥ 1/3 accepts pq
    exactly when q = 2p − 1 or q = 3p − 2. Carmichael and Lucas–Carmichael never accept pq.
    **[proved, elementary]** (`work/growing-identity.md` Prop K)
  - *Torus liar groups.* At every pq, with ε_p = (d/p) and ε_q = (d/q), the elements of the
    norm-one torus killed by N − (d/N) form C_h × C_h with h = gcd(p − ε_p, q − ε_q), because
    pq − ε_pε_q = q(p − ε_p) + ε_p(q − ε_q). So L(d) passes at pq with probability
    h²/((p − ε_p)(q − ε_q)), the torus analogue of the Fermat-liar group (ℤ/g)² (which is the case of
    d a square), and it is full only in the twin case of Prop K, where N + 1 = (p + 1)².
    **[proved, elementary]** (`rerun-complexity.md` K2, found independently of Prop K)
  - *Census.* Nine such families, run on every odd squarefree pqr ≤ 10¹², certify 9,939 of
    1.34·10¹¹ (coverage 7.4·10⁻⁸, falling like X^{−0.75}). The enumeration matches brute force to
    10⁶, and the three-prime Carmichael column (1,000 up to 10¹²) matches Pinch's counts as quoted
    from memory. The referee recounted that column to 10⁹ (7, 12, 23, 47, 84, 172) and the Ω = 2
    counts to 10¹² (8,168 twin products, 15,153 for D3) by an independent method, with identical
    results. **[empirical]** (`work/growing-identity.md` §7; `audit/referee-2026-11-30b.md` §5)
- **Kernel certificates are factorizations.** Let H ⊇ (ℤ/N)^× be a finite abelian group with
  uniform sampling (for example the unit group of (ℤ/N)[X]/(X^r − 1)), or a norm-one torus. Let
  ψ(x) = x^E·σ(x)^{−1}·χ(x), with E ≠ 1, σ an automorphism fixing the constants and χ a computable
  character of order k. If ψ(x) = 1 with probability ε, then λ(N) divides
  k·lcm(1, …, ⌊1/ε⌋)·(E − 1), and Miller's method factors N. So Carmichael, Lucas–Carmichael, torus
  and Fermat pass-rate certificates all hand over the factors: all 4,048 certificates below 10⁹ were
  factored from the certificate alone, and Chernick numbers of up to 1,021 bits from N − 1. A kernel
  test that certified Ω ≥ 3 on a δ-fraction of balanced pqr would factor a δ/2-fraction of balanced
  semiprimes. For the introspective subgroup {x : x^N = σ_N(x)}, intersecting with the constants
  bounds the pass rate at N = pq by (k·g)²/((p − 1)(q − 1)), g = gcd(p − 1, q − 1), so it is
  exponentially small at almost every balanced semiprime, and Theorem B factors the exceptions. E = 1
  is excluded: a Jacobi-symbol test carries no exponent, and
  quadratic residuosity is not a computable kernel test. **[proved; a reduction, folklore in the
  Carmichael case]** (`work/growing-identity.md` Thm B, B′, Cor B1–B3)
- **Growing shapes read N.** In (ℤ/N)[X]/(X^r − 1), the zero tests [X^N = X^j] give N mod r; over
  the primes r ≤ 0.69n they give N by CRT. If a program may carry a constant from one ring into
  another, then in (ℤ/N)[X]/(Φ_r) the sum Σ_{i<r}(X^N·X^{r−c})^i equals r·[N ≡ c (mod r)], and one
  zero test decides any circuit on these bits. So a uniform family of growing-shape identity tests
  for SEMIPRIME exists iff SEMIPRIME ∈ P (P/poly for non-uniform families). This is checklist C3
  applied to identity programs. Conjunctions of zero tests in a single ring, the form AKS has, are
  not covered. **[proved, elementary]** (`work/growing-identity.md` Prop 0)
- **The local verdict.** For N = p·m and any identity program over (ℤ/N)[X]/(X^r − 1) with
  constants, ring operations, maps σ_k : X ↦ X^k and powers g^{P(N)}, P(x) = Σe_i x^i, the reduction
  mod p is the same program over 𝔽_p[X]/(X^r − 1) with each g^{P(N)} replaced by
  ∏_i σ_{p^i}(g)^{e_i m^i}. The cofactor enters only through exponents, and it is fully present once
  p^{ord_r p} > m (C1). **[proved, elementary; 0 mismatches on 299 random programs]**
  (`work/growing-identity.md` Lemma L)
- **Summatory differencing.** d(N) = D(N) − D(N − 1), where D(x) = #{(a, b) : ab ≤ x}. Exact D at
  two adjacent integers decides SEMIPRIME: d(N) = 3 means N = p², and d(N) = 4 means pq or p³,
  which a cube test separates. **[proved, elementary]** (`rerun-fourier.md` F3,
  `semiprime-round.md` S4, `rerun-analytic.md` A9)
- **Congruence criterion for sign families.** Let a family of CRT-local permutations have local sign
  s(p) and domain depending only on p mod M. Its composite sign ∏_{p∣N} s(p) is a function of N mod
  some M′ iff s, on the domain classes, extends to a character of the group they generate. Otherwise,
  for every M′ there are N₁ ≡ N₂ (mod M′) in the domain with opposite signs. Power maps x ↦ x^k with
  k ≡ 3 (mod 4) are congruence families iff 3 ∣ k, and then the sign is (3/N′), N′ the part of N prime
  to 3. **[proved, elementary]** (`work/permutation-sign.md` Thm 5.1, Cor 5.2)
- **N-units.** Call m an N-unit if every prime factor of m divides N. For an N-unit m > 1, the coprime base
  of {m, N} is a single integer iff m^j = N^i for some i, j ≥ 1; otherwise each of its elements gives a proper
  factor of N. So the monoid of N-units has rank ω(N) and polynomial-time membership, but any explicit element
  independent of N factors N. **[proved, elementary]** (`work/multiplication-representations.md` T2)
- **Witness-borne averages.** With A = 12 ln 2/π², the mean Euclid length over all a mod N carries the term
  −A·Σ_{d∣N} Λ(d)/d only through the non-units, by the exact identity
  mean_all(N) = (1/(N − 1))·Σ_{d∣N, d<N} φ(N/d)·mean_units(N/d); the mean over units has no such term
  (Porter's theorem; checked at N ≈ 2·10⁵). Likewise the mean of ∣Fix(g)∣ over SL₂(ℤ/N) acting on (ℤ/N)² is
  d(N), and for squarefree N everything beyond 2 + O(Σ_{p≠p′} 1/(pp′)), the value at a prime, sits on elements
  with 1 < gcd(2 − tr g, N) < N. In both, the dependence on the factorization is carried by events that hand
  over a factor by one gcd. **[proved, elementary; checked numerically]**
  (`work/multiplication-representations.md` §4.7, §4.10)
- **SEMIPRIME as one sign, on a promise.** For odd N, the layered power map σ_k(x) = g·(x/g)^k
  (g = gcd(x, N)) is a poly-time permutation of ℤ/N, and x ↦ −σ_k(x) has sign λ(N). So for odd N with
  Ω(N) ∈ {2, 3}, N is a semiprime iff that permutation is even. **[proved, elementary]**
  (`work/permutation-sign.md` Thm 3.1, Cor 3.2, Cor 3.3). This is information, not an algorithm:
  computing the sign is equivalent to computing λ(N).
- **Dickson signs in closed form.** For odd N, gcd(a, N) = 1 and k odd with gcd(k, p² − 1) = 1 for
  every p ∣ N (and p ∤ k when p² ∣ N), the permutation x ↦ D_k(x, a) of ℤ/N has sign
  ((a/N)·|T_a(ℤ/N)| / k), where |T_a(ℤ/N)| = ∏ p^{e−1}(p − (−a/p)) counts the points of x² + ay² = 1.
  For a = 1 this is the circle group and `permutation-sign.md` Thm 4.3; for a = −1 it is φ(N). Any
  multiple of the exponent of T_a(ℤ/N) factors N completely (Miller's argument), and the squarefree
  kernel of |T_a(ℤ/N)| factors balanced semiprimes after O(1) quadratic tests. **[proved, elementary;
  checked numerically]** (`work/dickson-signs.md` Thm 1.3, Thm 4.1, Prop 4.2)
- **k-free properties under powering.** Free_k(N) = Free_l(N^j) for every N iff j(k − 1) < l ≤ jk. So
  SQUAREFREE(N) = Free_k(N^{k−1}) for every k, and no fixed k is easier than squares in the worst case;
  "some prime to exactly the k-th power" is at least as hard as SQUAREFULL. CUBEFREE ⟺ N ∣ c₃(N)², with
  c₃(N) = ∏_{3∤v_p} p. Computing core N, computing c₃(N) and computing the squarefree decomposition are
  polynomial-time equivalent search problems, so SQUAREFREE ≤ CUBEFREE ≤ that search problem; whether
  CUBEFREE ≤ SQUAREFREE is open. For Ω ≤ 3: [Ω = 3] ⟺ [ω = 1, N = p³] ∨ [ω = 2, ¬SQF, CF, not a square] ∨
  [ω = 3, SQF], and on ω = 2, CF(N) ⟺ T₃(2N) ∨ T₃(N) ∨ [N = M², T₃(2M)]. **[proved, elementary; checked
  numerically]** (`work/cubefree.md` Props 1.1–1.3, 5.1)

### 3.2 Restricted-model results (keep the model attached)

| result | model | note |
|---|---|---|
| split-free generic programs are N-independent (Thm G, `unified-barrier.md`) | generic ring over ℤ/N | sketch delegating to Aggarwal–Maurer/Jager–Schwenk; also blocks N mod 3, so not ω-specific |
| count oracle simulable (Thm 5.1, `oracle-separation.md`) | generic ring | — |
| modular blindness (`gcc.md` Thm 1); full Archimedean law (`gcc-archimedean.md` Thm B) | uniform-prime/CRT model, where all residues are independent | does not transfer to bounded integers; Thm B gives weak convergence only |
| mean-blindness of ω_mid in the balance b (`gcc-archimedean.md` Thm A) | one fixed query, primes in long intervals, moduli ≤ N^{1/4−ε} | the mean only; threshold corollaries withdrawn |
| rank ≤ 1 for multiplicatively evaluated quadratic characters (`hardness.md` Thm 1, `reciprocity.md` Thm 1) | stated evaluation model, fixed coefficients | — |
| multiplier conservation law (`hardness.md` Thm 2) | query-only reductions that never see N | — |
| ℤ/N nullity readouts are uniform-or-split (`frobenius.md` Prop 4); trailing-zero nullity = min_p ν_p (`integer-rank.md` Thm 1) | those readouts | — |
| power-residue symbols are a function of N mod D (`higher-reciprocity.md`) | bounded symbol families | D grows with the family and can exceed N |
| pass-rate dichotomy (`semiprime-aks.md`) | multiplicative pass-rate tests | open gap at t = 2; QR is not known factoring-hard. For computable kernel tests on a uniformly sampled group containing the constants, or a norm-one torus, the dichotomy holds outright: pass rate ≥ 1/poly(n) factors N (§3.1, kernel certificates) |
| no multiplicative random self-reduction (`average-case.md`) | the multiplicative family | — |
| ω, Ω not k-regular (`additive-functional.md` §4) | finite automata | prior art: Coons 2010 |
| no fixed-shape identity separates Ω = k from Ω = k + 1 for k ≥ 2; a pure identity that holds for all large semiprimes holds on whole residue classes (`semiprime-identity.md` Thm 1, Cor 1) | fixed-shape programs: fixed integer matrices, N only in polynomial exponents and coefficients, outputs = zero tests mod N (mod N^κ for pure programs), Jacobi symbols of outputs and N mod M₀, under any Boolean combination | computes primality and N mod M but not the top bit of N (C15); fooling pairs differ hugely in size; mod N^κ, κ ≥ 2, for programs that are not pure is heuristic; proof re-read for this update |
| a single-point elliptic identity [P(N)]Q = O that holds for all large semiprimes forces P = 0 (`semiprime-identity.md` Prop 2) | one rational point of infinite order | the multi-output elliptic version is conditional on Lang–Trotter / Bunyakovsky-type input |
| the factorization patterns over ℚ of finitely many fixed families F_i(N, x) are constant outside a set of O(H^{1/2}) integers in [1, H], so no function of them equals [Ω(N) = 2] for all large N (`multiplication-representations.md` T1) | factorization over ℚ of fixed polynomial families | Hilbert irreducibility with S. D. Cohen's bound for thin sets; the model cannot compute N mod 3 or primality (C15) |
| no finite set of permutation-sign features, together with N mod M, separates a semiprime from some N with Ω(N) = 2 + 2t (`permutation-sign.md` Prop 6.4) | CRT-local permutation families whose local sign at p^e depends only on (p mod M, e) | families whose period grows with N (Dickson maps at k > N) are outside it; the features cannot compute the top bit of N (C15) |
| a nested conjunction of pure fixed-shape identities that accepts every large semiprime accepts every N whose prime factors avoid the identities' bad primes; for AKS identities (X + 1)^N = X^N + 1 the bad primes are 2 and the shapes, so the family is trial division (`growing-identity.md` Cor 1′, Thm A) | identities Π₁, Π₂, … fixed in advance; N runs Π₁, …, Π_{J(N)} with J nondecreasing; pure programs; conjunction of zero tests mod N^κ | AKS is not nested (it uses r(N) only); per-size families escape, and with read-out they reach P (§3.1, growing shapes) |
| introspection conjunctions ∧_{a∈A} [(X + a)^N = X^N + a] in (ℤ/N)[X]/(X^r − 1), A fixed, accept at most a (1 + 2 ln 2 + o(1))·(k·τ(r − 1)²/r)^{1/3} + o(1) fraction of pairs of k-bit primes; k^{−1/3+o(1)} at r ≈ (2k)² (`growing-identity.md` Lemma C, Thm C) | shape r depending only on the bit size; conjunctions of introspection identities only | uses Siegel–Walfisz inside its range; shapes chosen from N (AKS's rule) and shapes r ≈ n are not covered; the model accepts every prime, so it computes neither N mod 3 nor the top bit of N (C15) |
| a generic algorithm with QR, Jacobi and residuosity oracles for exponents coprime to N is simulated from N and the type of (G/G^K, J) with error q_EQ/r + Pr[E_r]; for QR the type is ω(N), so QR can be removed on ω = 2 inputs; generic residuosity sees a square factor only when the smallest 2-adic level of p − 1 sits at an even-exponent prime (never for pq against p³q) (`squarefree-qr.md` Thm 5, Cors 5.1–5.3) | generic group model: N given, elements behind handles, MUL, INV, POW, EQ, JAC, RES_k | an elimination inside the model, not a separation; passes C15 because N is explicit; E_r is the event that the run writes down a nonzero multiple of a hidden prime r ∣ φ(N) |
| with N hidden, QR and Jacobi cannot tell pq from p³q (`squarefree-qr.md` Cor 2.1) | query-only access to the functions QR_N and J_N | fails C15 (cannot compute N or its bit length); records only what the oracles know |
| with the cubic residue symbol on (ℤ[ζ₃]/N)^× and residuosity exponents coprime to 3N, the type is the 3-adic level multiset of rad N and the height min_{3∤v_p} ℓ(p) − 1; the cubic certificate never fires on cubefree N and fires on p³q iff p ≢ ±1, q ≡ ±1 (mod 9), 2/9 of random p³q, with ceiling 1/4; for a prime exponent ℓ the ceiling is 1/(ℓ + 1); with symbol orders dividing L, pq and p^{1+L}q have the same type (`cubefree.md` Thm 4.1, Cors 4.3–4.5, Prop 4.6) | generic group model GG₃ over (ℤ[ζ₃]/N)^×, and its product with GG over (ℤ/N)^× and (ℤ[ζ_ℓ]/N)^× | eliminations inside the model; the certificate is also a real-model randomized one-sided test with cost O(t·9^ω) RES₉ queries |
| the BDH lattice for N = p^r q without a hint is diagonal and carries no information; with a hint in range a sublattice of smaller covolume appears exactly when the search succeeds (`cubefree.md` Observation 2.2) | univariate BDH-type lattices spanned by N^a(P + x)^s | says nothing about other lattice constructions; checked with fpylll for r = 1, …, 6 |

**Restricted sketches from the rerun (unreviewed).** Each needs a referee before it is cited as a
theorem, and keeps its model when it is.

| sketch | model | source |
|---|---|---|
| formulas in x = log N cannot decide SEMIPRIME: 1[Ω(N) ≤ 2] changes value ≍ 2^n·log n/n times per bit window, more zeros than Khovanskii's bound allows | Pfaffian formulas of bounded chain length and polynomial degree, read by sign; any fixed o-minimal family | `rerun-wildcard.md` W3 |
| reading one Dirichlet coefficient linearly needs (number of twists) × (height) ≳ N | fixed linear combinations of Dirichlet-series values | `rerun-analytic.md` A1 |
| a root number that sees every p ∣ N has conductor ≥ rad(N), so an approximate functional equation costs ≳ √rad(N) | approximate-functional-equation methods | `rerun-analytic.md` A10 |
| sparse Fourier sampling on ℤ_N finds a factor only through a function biased mod p; algebraic recipes have bias O(d/√p), archimedean ones O(d/p) | algebraic, archimedean and exponentiation recipes | `rerun-fourier.md` F2 |
| extracting one coefficient of a modular form from aliased samples needs moduli ≳ √X | sequence-oblivious linear methods | `rerun-fourier.md` F7 |
| identities built from X ↦ X^m, N-th powers and ring operations cannot single out the right Frobenius twist | that grammar | `rerun-algebraic.md` C1 |
| "sample, project, count collisions" needs a projection that uses neither the group order nor a square test | algebraic group functors over ℤ/N | `rerun-algebraic.md` C7 with structural fact F4 |

### 3.3 Experiments

The full table, with sizes and sample counts, is in the audit (§5.3). In brief: smooth and
analytic invariants of N (`real-arith.md`), division-free and integer-lift invariants
(`integer-rank.md`), lattice-reduction shape features (`lattice-hatch4.md`), AKS-defect lift
features (`frobenius.md`), lattice-point counts (`bare-counts.md`) and several ω-oracle
transcript probes all gave AUC within a few hundredths of 0.5 on magnitude-matched products
of equal-size primes at 192–240 bits (oracle probes at 26–46 bits). The θ₃ size-leak
correction and the use of a log-size control feature are the methodological wins and should
be standard. Each null is evidence against the tested features at the tested sizes; it is
not evidence about other features, and AUC ≈ 0.5 is not a proof of independence. The
experiments were not re-run during the audit.

**Rerun round.** `work/semiprime-identity.md` screened 41 fixed-shape identities on every odd
N ≤ 30,000, plus a 37-output battery of classical tests. None separates Ω = 2 from Ω = 3. The only
apparent semiprime bias was trial division by 2, 3 and 5, and it vanished once the least prime
factor exceeded 13. On 5,000 balanced pq and 5,000 pqr from [2^40, 2^40.5), 0 of 155,000 zero
tests accepted in either class, and the six Jacobi outputs agreed within 0.007. Explicit fooling
pairs (a 63-bit Ω = 2 and a 468-bit Ω = 3) agree on 37/37 outputs, and an elliptic pair agrees on
11/11. The idea lists' scripts (`ideas/rerun-*/`, `work/semiprime-round/`) verify the identities
of §3.4 on small N. They check algebra; they are not evidence about the complexity of ω.

**Representations of multiplication (PR #51).** `work/multiplication-representations.md` ran four
small experiments. Digit polynomials of balanced semiprimes (20–36 bits) split almost only in degree 2,
at bases from about 1.5·N^{1/3} upward, which is Lehman's search (E1). Two quaternions of norm N share
their kernel mod p at the uniform rate 1/(p + 1) for each of three sampling families (observed/expected
0.98–1.01 over 7–16 moduli per family), so the quaternion route is a birthday search (E2). Fixed families
F(N, x) are reducible over ℚ for about √H of the N ≤ H = 2·10⁵ (E3). The mean Euclid length over units
mod N shows no divisor term to within 0.0021, while the mean over all residues carries it, through the
non-units (E4). Each result is about the tested families and sizes.

**Growing shapes (PR #52).** `work/growing-identity.md` ran ten growing-shape families under AKS's shape rule
(least prime r ∤ N with ord_r(N) > B), with B = ⌊log₂N⌋ (r ≈ n) and B = ⌊log₂²N⌋ (r ≈ n², AKS's size):
introspection with its Frobenius-cycle and twisted forms, a trace test, a norm-Fermat test, growing
Fermat bases and a Lucas-type torus test, with Korselt and a factor-using oracle as controls. On every
odd N in [1001, 100001] and on 4,400 random balanced 48- and 62-bit pq and pqr, none separates Ω = 2
from Ω = 3; no composite passes the introspection tests in either regime. A trace test's apparent
preference for pq was a small-N artefact that vanishes once every cofactor N/p exceeds r. A
cross-characteristic probe evaluated 1,160 local identities in 𝔽_p[X]/(X^r − 1) on every cofactor
m ≤ 2·10⁵: with classes sharing a factor with the period removed, none separates prime m from
m = q₁q₂ (max |z| = 2.7). A first run's z = 7.8 was trial division by 17, a factor of the period
101² − 1, as the fixed-shape theory predicts. Theorem 1's fooling-pair construction needs an auxiliary
prime ≡ 1 modulo numbers of 80,000 to 1.5 million bits at AKS shapes for 48- to 127-bit N, which is
where it stops. **[empirical]**

### 3.4 Factor-free characterizations (information present, extraction open)

The rerun found explicit functions of N whose values are μ(N), ω(N) mod 2, ω(N) or d(N). Each is
information present in N. By checklist C1–C4 that is never an obstruction, and it is also not
progress until someone computes one efficiently: none is known to be computable in poly(n) time.

| object | value | label | what blocks extraction |
|---|---|---|---|
| Σ_{x mod N} ((ax² + bx + c)/N), with gcd(2a·disc, N) = 1 | μ(N)·(a/N) for odd squarefree N; absolute value ≥ 3 otherwise | [proved, elementary] (`semiprime-round.md` S1, `rerun-fourier.md` F1) | N terms; expanding the Jacobi symbol through its Gauss sum returns the Ramanujan sum c_N(1) = μ(N), with no descent |
| sgn(x ↦ x^k on ℤ/N), k ≡ 3 (mod 4) odd and coprime to the exponent of (ℤ/N)^× | μ(N)·(−1/N) for odd squarefree N; x ↦ −x^k and the Rédei map R_k(x, −1) have sign μ(N) | [proved, elementary; prime case known: Wang–Wu 2019] (`rerun-wildcard.md` W1; `work/permutation-sign.md` Thm 2.1, Cor 2.2, Thm 4.1) | equivalent to μ under randomized reductions; the sign is a character of conductor 4 in k, so reciprocity has nothing to descend on, and no Jacobi-type law exists (`permutation-sign.md` Prop 6.1, Prop 6.3) |
| sign of the layered power map σ_k(x) = g·(x/g)^k, g = gcd(x, N), k as above | (−1)^{(N − d(N²))/2} = λ(N)·(−1/N) for every odd N (λ is Liouville's function); x ↦ −σ_k(x) has sign λ(N) | [proved, elementary] (`work/permutation-sign.md` Thm 3.1, Cor 3.2) | equivalent to λ under randomized reductions; the sign is d(N²) mod 4, the parity of a divisor count |
| root number of E_{jN}: y² = x³ + x² − jN, with j small and 27jN − 4 prime | (−1)^{ω(N)} up to computable factors | [empirical] (`rerun-fourier.md` F13) | local root numbers need the factors; an approximate functional equation costs ≳ √rad(N) (A10, sketch) |
| the quaternion algebra over ℚ ramified exactly at the p ∣ N | definite iff ω(N) is odd | [known] (`rerun-algebraic.md` C4, `rerun-wildcard.md` W10) | realizing it needs a total non-residue, which is a quadratic-residuosity problem |
| sgn(D_k(·, a) on ℤ/N), D_k the Dickson polynomial, prime k > N + 1 | ((a/N)·\|T_a(ℤ/N)\| / k), with T_a the conic x² + ay² = 1, for every odd N; a = 1 gives (Ψ(N)/k), Ψ(N) = ∏_{p∣N}(p − (−1/p)), on squarefree N; a = −1 gives (φ(N)/k) up to a computable sign | [proved, elementary] (`work/permutation-sign.md` Thm 4.3; `work/dickson-signs.md` Thm 1.3) | for fixed a, an oracle reveals one hidden quadratic field, and extracting it is open (`dickson-signs.md` Problem 5.1); with two values of a the oracle decides QR modulo Pell-free N, so computing these signs, even for most k, is at least as hard as QR there (Thm 3.1, Cor 3.4) |
| sgn(P ↦ [m]P on E(ℤ/N)), N squarefree and coprime to 6·disc(E), #E(𝔽_p) odd for every p ∣ N, gcd(m, #E(ℤ/N)) = 1 | (m / #E(ℤ/N)) | [proved, elementary; lemma classical, prior-art check pending] (`ideas/rerun-geometry.md` D.1, check C2) | a Jacobi symbol of the hidden group order; computing #E(ℤ/N) is factoring-equivalent (Kunihiro–Koyama, to verify); the curve can vary, and whether a sign oracle over (E, m) factors N is open |
| 1 + min_m [v₂(h(−Nm)) − ω(m)] over small m | ω(N) | [empirical] (`rerun-fourier.md` F4; `semiprime-round.md` S3 for the ω = 2 test) | exact h factors N; h mod 2^k is open (§6.4) |
| the mean over a of \|K(a, 1; N)\|⁴/N² | about 2^{ω(N)} | [empirical; heuristic variance] (`semiprime-round.md` S1) | no fast Kloosterman evaluation at composite modulus is known |
| D(N) − D(N − 1) | d(N), which is 2^ω for squarefree N | [proved, elementary] (§3.1) | the best known exact D takes about x^{1/3} steps, and a size-windowed version would factor N |
| the order of Σ_{(n,N)=1} n^{−s} at s = 0 | ω(N) | [proved, elementary] (`rerun-analytic.md` A4, `rerun-wildcard.md` W5) | continuation needs φ(N), and the leading coefficient leaks the factors |
| the coefficient of N^{−s} in ½(P(s)² + P(2s)), P the prime zeta function | 1 if Ω(N) = 2, else 0 | [proved, elementary] (`rerun-analytic.md` A5) | the series is cheap to evaluate; linear extraction of one coefficient is blocked (A1, sketch) |
| the virtual cohomological dimension of SL₂(ℤ[1/N]) | 1 + ω(N) | [known] (Borel–Serre); the generating set ⟨S, T, diag(N, N^{−1})⟩ is a [sketch] (`rerun-algebraic.md` C5) | every known computation goes through the local Bruhat–Tits trees |

The first five rows are faces of μ(N), λ(N) or ω(N) mod 2. The sixth and seventh are Jacobi symbols of
hidden integers, the conic order |T_a(ℤ/N)| and the group order #E(ℤ/N). The sixth is at least as hard as
quadratic residuosity on Pell-free N once a may vary (§1). Whether any of them can be computed efficiently is the subject
of §6.3.

---

## 4. What was withdrawn or corrected

### 4.1 Withdrawn by the audit

| claim | where | why |
|---|---|---|
| "ω is not a function of log N"; log/analytic/Fourier closed | `real-arith.md` Lemma 0, §4 | O(n) bits of log N recover N (C1) |
| residue data are ω-blind (Dirichlet); RED/IDZ hatches; "ω is hard in O⁺" | `jacobi-escape.md` Thms 2.2, 3.2, 4.1 | one residue mod 2^{n−1} recovers N, so O⁺ contains P (C2, C3); Korselt shows a conjunction over prime powers can carry count information (C14) |
| OCC and Theorem R; split-or-blind as a theorem | `unified-barrier.md` §5 | a simulator given N can run the algorithm; the hypothesis is vacuous and the conclusion would prove ω ∈ P ⇒ factoring outright (C16) |
| floor and short divisor sums are "trial division in disguise" | `real-arith.md` §2.2 | Σ_{k≤K}⌊N/k⌋ is injective in N; residues to K ≈ 0.7n determine N (C3) |
| integer lifts cannot carry ω | `integer-rank.md` Thm 2 | a canonical lift is a fixed function of N (C9) |
| rank program "closed, no fourth case" | old §3.2 | rests on the previous row and an informal argument |
| additive fork with four exclusive cells; "only the c·ω cell remains" | `additive-functional.md` Thm 2 | g ≡ 1 is a congruence weight; g = 1[p ≡ 1 mod 4] gives F(65) = 2, F(21) = 0 with 65 ≡ 21 (mod 4) (C8) |
| L is 𝒢-measurable; atoms are residue-defined; consistency gate covers "every" relation | `gcc.md` Prop 1.3; `consistency-gate.md` Lemma 1.2, Thm 1 | the residue family determines N (C4); exact division keeps primes by valuation (C10); prime and prime-power atoms are publicly testable (C12) |
| fresh Erdős–Kac samples simulate ω | `gcc.md` Thm 2; `gcc-archimedean.md` Thm C; `consistency-gate.md` Thm 3 | public-atom checks catch the sampler (C12); same Gaussian, opposite parity (C5) |
| GRH makes the large-prime bits and the modular coordinate unconditional | `gcc-archimedean.md` Cor 4.3, Thm B; `gcc.md` §2.1; old status box | the moduli used exceed the range where GRH error terms beat main terms (C6); see the audit §4 for what a bilinear argument does give |
| adaptivity "dissolved" | `adaptive-schedule.md` Thms 1, 3; Lemma 2(b) | the continuation can repeat a query across the hybrid boundary (C11); a conditioned history has modulus above N (C6) |
| general-query simulation makes the elimination "fail" | `general-queries.md` Claim 2.1 | simulation would make it hold (C17); EH conditions on data containing N (C4) |
| "ω ∈ P ⇒ SEMIPRIME ∈ P after one perfect-power peel" | `oracle-separation.md` §6 | p²q (C7) |
| O(1)-bit mutual-information cap; general-to-generic query reduction; statistical GCC | `gcc-archimedean.md` Cor 4.2; `consistency-gate.md` Cor 2; `oracle-separation.md` §4 | equal means do not bound mutual information; Cor 2 holds for non-adaptive queries only and imports the false sampler claim above; a simulator given N can run the algorithm, so the statistical GCC is vacuous (C16). Audit §2, nodes N10, N18, N27 |
| bare ω-oracle ⇏ FACTOR (the headline) | old §4.3, §7 | rests on the rows above; and even repaired it is oracle elimination, not a separation (C17) |
| "barrier map complete"; "every known classical primitive accounted for" | old §4.4, §7 | the classification theorems behind it fail; an unanchored generator landing in mapped clusters is not a completeness proof |

The previous referee rounds caught several smaller problems but missed the central
information-versus-computation error. The checklist exists so that this class of error is
tested mechanically.

### 4.2 Refuted or corrected in the rerun round

The rerun round (PRs #42–#47) refuted one conjectured lemma and found six over-broad statements
in older notes. The permutation-sign work (PR #49) corrected two classifications in the wildcard
list, and the multiplication survey (PR #51) corrected one entry of the wildcard list's faintness
ledger. Each location now carries a dated note; the sources are listed in
[`ideas/rerun-merged.md`](ideas/rerun-merged.md) §7,
[`work/permutation-sign.md`](work/permutation-sign.md) §5 and
[`work/multiplication-representations.md`](work/multiplication-representations.md) §9.

| claim | where | correction | source |
|---|---|---|---|
| signs of algebraic permutation families are Dirichlet characters in p, so the global sign is a congruence function of N | `rerun-algebraic.md` C4 | **[refuted]** for power maps. For prime k ≡ 3 (mod 4), k ≥ 7, the local sign is −χ₋₄(p), which is periodic but not a character, and the global sign μ(N)·(−1/N) is not a function of N mod M for any M (§3.4). The congruence criterion of §3.1 is the exact form, with witness pairs at fixed moduli for six families, e.g. x^7: 983 ≡ 11·13 (mod 840) with signs +1 and −1 | `rerun-wildcard.md` W1; `work/permutation-sign.md` §5 |
| Korselt-type properties are "not testable with poly(n) bases in general" | this file, previous §6.1 | testable: co-RP with random bases, deterministic under GRH by Bach's bound; true only on a sparse set (§3.1) | `rerun-algebraic.md` C16 |
| root numbers attached to N telescope to congruences | `round3.md` B5 | false: the root number of y² = x³ + x² − N carries (−1)^{ω(N)} **[empirical]** | `rerun-fourier.md` F13 |
| even exact h does not give ω | `classgroup.md` §3.2 | one discriminant does not; a multiplier family does **[empirical]**. Moot for algorithms, since exact h factors N | `rerun-fourier.md` F4 |
| a summatory function cannot give a pointwise value without the factorization | `analytic.md` Wall A | d(N) = D(N) − D(N − 1); the obstruction is the cost of computing D exactly | `rerun-fourier.md` F3, `semiprime-round.md` S4, `rerun-analytic.md` A9 |
| r₂, r₄, r₈ are cheap closed forms | `round8-unanchored.md` §9 | they are divisor sums, and r₄(N) = 8σ(N) for odd N, which factors N | `rerun-fourier.md` Part C |
| any factorization-dependent generic-ring algorithm must produce a zero divisor | `literature/known.md` §6 | over-broad: Miller–Rabin separates primes from composites without one. Thm 1 of `semiprime-identity.md` gives the correct fixed-shape statement | `semiprime-round.md` S6, `semiprime-identity.md` Thm 1 |
| x ↦ x^3 is a μ-type, non-character case | `rerun-wildcard.md` W1(c) and its script table | on its domain (p ≡ 2 mod 3) the local sign of x^3 is the character (3/p), so its composite sign is the computable (3/N′); the classification ignored the domain | `work/permutation-sign.md` Cor 5.2 |
| Dickson D₅(x, 1) has a character mod 40 as local sign, so its composite sign is computable | `rerun-wildcard.md` W1(c) and its script table | the test passed vacuously, because no product of two domain classes (p ≡ ±2 mod 5) lies in the domain. The composite sign (Ψ(N)/5) is not a congruence function: 13 and 3·7·13 are congruent mod 20 and have opposite signs | `work/permutation-sign.md` Thm 4.3, Thm 5.1 |
| Euclid-length averages over units mod N (Heilbronn–Porter) see Σ_{p∣N} log p/p, faint like N^{−1/2} | `rerun-wildcard.md` W4, faintness ledger | the unit average has no divisor term (Porter; shifts ≤ 0.0021 at N ≈ 2·10⁵). The term is in the average over all residues, and the non-units, each a factor witness, carry all of it. Witness-borne, not faint; the ledger's conclusion stands | `work/multiplication-representations.md` §4.7, E4 |

---

## 5. The oracle question, restated

**What an oracle theorem can say.** "FACTOR ∈ FP^ω ⇒ FACTOR ∈ FP" is oracle elimination: it
says a factoring algorithm that uses an ω-oracle can be made to work without it. It does not
show that factoring is hard, that counting is easier than factoring, or that RSA is safe;
it holds trivially if ω ∈ FP. An unrestricted "FACTOR ∉ FP^ω" would imply FACTOR ∉ FP and
hence P ≠ NP. So any provable statement here is either restricted to a class of reductions
(as in Boneh–Venkatesan's "Breaking RSA may not be equivalent to factoring") or conditional,
and its conclusion must stay restricted. A randomized, average-case simulation proves a
randomized, average-case statement.

**A correct, scoped statement.** If a randomized reduction makes t adaptive ω-queries on
integers of poly(n) bits and factors N with probability ε, then guessing every answer
uniformly from {0, …, m}, with m = poly(n) the largest possible value, factors N without the
oracle with probability ≥ ε·(m + 1)^{−t}; success is checkable by division. So O(1) ω-queries
never help by more than a polynomial factor, for every N. **[proved; folklore technique]**
This is the exact content of "a bare count carries little information": per query, not in
aggregate.

**A narrow model for the next round** (proposal, following the external review's template):

- *Size and distribution.* n even; p, q independent and uniform among primes in
  [2^{n/2−1}, 2^{n/2}); N = pq, conditioned on p ≠ q.
- *Query grammar.* t queries Q_i = f_i(N), where f_1, …, f_t ∈ ℤ[x] are fixed before N is
  drawn (they may depend on n only), deg f_i ≤ d = O(1), coefficients at most 2^{c·n}, and
  gcd(f_i(0), N) = 1. Non-adaptive.
- *Algorithm.* Randomized, poly(n) time, receives N and the answers ω(f_i(N)), outputs an
  integer x. *Success:* 1 < x < N and x ∣ N, with probability ≥ ε(n) over N and the coins.
- *Target theorem.* For constant success probability ε and t ≤ c·log n/log log n queries,
  oracle elimination with polynomial loss, by answer guessing. Sketch: ω_{≤y} is exact by
  trial division; by the large-factor bound ω_{>z}(f(N)) takes O(d/δ) values for z = N^δ; for
  the middle part ω_{(y,z]}(f(N)), a Turán–Kubilius variance bound puts each answer, except
  with probability ε/(2t), in a window of O(√(t/ε)·√(log log N)) values around a center
  computable from f, so guessing succeeds with probability at least (ε/2)·(log n)^{−O(t)},
  which is n^{−O(c)}. The variance bound needs pair moduli up to z², inside the
  Bombieri–Vinogradov range for p and q when δ < 1/8, so the theorem may be unconditional;
  that step must be checked against C6. Smaller ε needs exponential tails, which bring back
  the moduli z^k of C6. Honest reading: fixed bounded-degree reductions with few queries
  cannot make ω factoring-hard unless factoring is already easy. It says nothing about ω
  being easy. **[sketch]**

**Status after the rerun round.** No oracle work was done in PRs #42–#47. The model above is
still a proposal, and its target theorem is still a sketch.

---

## 6. Live directions

These are open. Reopening a direction restores uncertainty that the withdrawn proofs had not
resolved; it is not evidence that the direction will work. The rerun's 62 ideas fall into 13
mechanisms, R1–R13 ([`ideas/rerun-merged.md`](ideas/rerun-merged.md) §2). The subsections below
cite them by those labels and by the ideas' own labels (S, C, F, A, W).

### 6.1 SEMIPRIME and k-almost-primality (current focus)

The decision problem asks for one bit, not the primes and not the count. Primality was the
analogous open problem until AKS (2002), whose engine is a polynomial identity:
(X + a)^N ≡ X^N + a in (ℤ/N)[X]/(X^r − 1) for few a and small r characterizes prime powers.
The question is whether some identity, in this ring or another structure built from N,
characterizes Ω(N) = 2.

What a candidate has to handle, from §1, §3 and the checklist:

- It must separate balanced pq from products of three or more large primes, and so in effect
  certify "no prime factor below N^{1/3}" without finding one. It must also reject p²q, so a
  test built on ω or μ needs a squarefreeness test beside it (C7; R13).
- **The cofactor survives only as an exponent.** At the component of a prime p ∣ N, Frobenius
  absorbs p: (X + a)^N = (X^p + a)^m in 𝔽_p[X], with m = N/p. An identity that holds exactly for
  semiprimes has to decide "m is prime" in characteristic p, where m enters only as an
  exponent. Nothing information-theoretic forbids this, and no such test is known. Four of the
  five idea lists reached this framing independently (`rerun-merged.md` §2.2). In Hasse-type
  objects the cofactor survives differently: for H_n(λ) = Σ_k C((n − 1)/2, k)²λ^k, Lucas's theorem
  gives H_N(λ) ≡ H_p(λ)·H_m(λ) (mod p), so the cofactor is a truncation index, and for N = pq with p ≠ q,
  H_N ≡ H_p·H_q mod N (**[proved, elementary]**, `rerun-geometry.md` D.5). No fast way to compute H_N(λ) mod N
  is known; this is a structure a growing-shape model should be able to express, not a lead.
- **Fixed shape is closed** (§3.2; `semiprime-identity.md` Thm 1, **[proved, model: fixed-shape
  programs]**). No program of fixed shape separates Ω = k from Ω = k + 1 for any k ≥ 2, and a
  pure identity that holds for all large semiprimes amounts to trial division (Cor 1). AKS,
  Fermat and Lucas tests use the isolated zero at cofactor 1, and that mechanism stops at
  Ω = 1. The model computes primality and N mod M but not the top bit of N, so the theorem is
  evidence about that model only (C15).
- **Growing shape: a model, a boundary, restricted no-gos and no candidate**
  ([`work/growing-identity.md`](work/growing-identity.md)). Programs whose ring grows with N, as AKS's
  own r does, are outside Thm 1, and Thm 1's construction stops at the auxiliary prime s′, which must
  be ≡ 1 modulo numbers of 80,000 to 1.5 million bits at AKS shapes. Unrestricted, the question is
  exactly SEMIPRIME ∈ P: zero tests over the rings (ℤ/N)[X]/(X^r − 1), r ≤ 0.69n, read N by CRT
  (Prop 0, **[proved, elementary]**). So a general no-go for growing shapes would be a circuit lower
  bound for a language in NP ∩ coNP, and `rerun-algebraic.md` C2(a) is not a restricted question once
  the ring grows and read-out is allowed. Restricted no-gos: nested conjunctions of pure identities
  that accept all large semiprimes are trial division (Thm A, **[proved, model: nested
  conjunctions]**), and introspection conjunctions at a size-fixed shape r ≥ n^{1+δ} accept a
  vanishing fraction of balanced semiprimes (Thm C, **[proved, model: size-fixed shapes,
  introspection conjunctions]**). Lemma L (§3.1) is the growing-shape form of "the cofactor survives
  only as an exponent". Ten growing families gave no candidate on every odd N ≤ 100,001 and on
  random 48- and 62-bit inputs (§3.3).
  The formal ring is a separate case (`rerun-complexity.md` K4). AKS's growing r is
  derandomization: the formal identity (X + 1)^N = X^N + 1 in (ℤ/N)[X] has fixed shape and holds
  exactly for primes, and Agrawal–Biswas test any such identity in coRP with random moduli, so a
  fixed formal identity for SEMIPRIME would put it in coRP (and in P under Impagliazzo–Wigderson).
  A formal identity is decided at one prime shape above its degree, which is exponential in n, so in
  the ladder of `work/growing-identity.md` it is a per-input test (open there); written as a nested
  conjunction, its bad primes at that shape divide resultants of about N bits, so Thm A applies only
  where good primes of size about N^{1/3} are shown to survive, and nobody has shown that. Its
  local verdicts {m : Π(pm) ≡ 0 in 𝔽_p[X]} are p-automatic in m by Lucas's theorem **[sketch]**, and
  a prime number theorem for automatic sequences (Müllner) is the candidate tool for extending Thm 1
  to this model.
- **Universally quantified congruences carry one-sided count information, on a sparse set.**
  By Korselt, a composite N with N ∣ a^N − a for all a has at least three prime factors (C14).
  The property is testable: the Fermat liars form a subgroup, so random bases give a co-RP test,
  and Bach's bound makes it deterministic under GRH. But it holds only on a sparse set (below
  10⁶ there are 43 Carmichael numbers and no Carmichael pq), and analogues built from other
  tori are not automatically one-sided: the norm-one torus tests accept pq only at twin-prime
  products p(p + 2), and for d = −3 at all of them with p ≥ 5 (Prop K, §3.1). At other pq the liars
  of L(d) form C_h × C_h, so its pass rate is h²/((p − (d/p))(q − (d/q))) (§3.1). A census to
  10¹² puts the coverage of Ω = 3 by nine Korselt-type families at 7.4·10⁻⁸, falling like X^{−0.75}.
  And every certificate is a factorization (Thm B, §3.1), so certifying Ω ≥ 3 this way on a dense
  set of pqr would factor semiprimes on average. This route to SEMIPRIME is at least as hard as
  average-case semiprime factoring. *(Corrected 2026-11-30. This bullet used to say that such
  properties "are not testable with poly(n) bases in general"; see §4.2.)*
- **Guess-indexed families factor N.** If an identity's passing set depends on
  (p mod r, q mod r), running every guess over the small primes r factors N (§3.1, residue
  leakage). A useful family needs a guess-independent passing set.
- **Permutation signs read only the parity of Ω.** For odd N, the poly-time permutation
  x ↦ −σ_k(x) of ℤ/N has sign λ(N), so under the promise Ω(N) ∈ {2, 3} SEMIPRIME is one permutation
  sign, and on that class it is equivalent to λ under randomized reductions. Without the promise, no
  finite set of bounded-period sign families, together with N mod M, separates a semiprime from
  integers with Ω = 2 + 2t (**[proved, model: bounded-period sign families]**,
  `work/permutation-sign.md` Cor 3.3, Prop 6.4). Families whose period grows with N, such as Dickson
  maps at k > N, are outside that model; their signs are Jacobi symbols of hidden integers (§6.3). With
  two values of the Dickson parameter a, those signs decide QR on Pell-free N and [ω ≤ 2] on every
  squarefree N without an exceptional pair, so as an oracle they decide SEMIPRIME on those inputs. That
  places them at or above QR, which is not known to reduce to SEMIPRIME, so an algorithm for them would
  also decide QR (§1; `work/dickson-signs.md` Cor 3.3, Cor 3.4). The earlier "a harder problem than the
  target" is withdrawn: no separation of QR from SEMIPRIME is known (`audit/referee-2026-11-30b.md` §3.4).
- **Square factors and residuosity.** A SEMIPRIME test built on QR needs a squarefreeness test beside
  it on ω = 2 inputs. QR mod N, and every k-th-power residuosity with gcd(k, N) = 1, depend only on
  a mod rad N. In the generic group model they are worth only ω(N) (QR) or the 2-adic levels of the
  p − 1 (2-power residuosity), and they can be removed from generic SQUAREFREE algorithms except where
  the smallest level sits at an even-exponent prime. There quartic residuosity gives a one-sided
  certificate: [Jacobi trivial on {h : h² ∈ G⁴}] ∧ [−1 not a square] implies a square factor (and
  Ω ≥ 3). It fires on p²q exactly when p ≡ 3 and q ≡ 1 (mod 4) (**[proved]**, `work/squarefree-qr.md`
  Thm 5, Prop 6). On ω = 2 the deciding information is the conductor of the Jacobi character (Prop 4).
- **Cube factors.** A cubic certificate sees p³ in p³q exactly when p ≢ ±1 and q ≡ ±1 (mod 9), and the
  generic ceiling for cubes (1/4) is below that for squares (1/3). Relative to QR, a CUBEFREE test gives
  [Ω = 3] and [Ω ≤ 3], and on ω = 2 inputs it is equivalent to [Ω = 3], so a polynomial-time CUBEFREE test
  plus QR would decide T₃ and with it SEMIPRIME. Lower bounds on conductors certify squarefreeness but
  certify cubefreeness only for small square parts (`work/cubefree.md` §4, §5, Prop 7.1).
- Counting-type tests whose pass rate is exponentially small (Fermat-liar densities, square
  roots of 1) are unsamplable; `semiprime-aks.md` measured about 2^{−56} versus 2^{−53} at its
  size. The Fermat-liar group of pq is (ℤ/g)² with g = gcd(p − 1, q − 1), so its size is a
  perfect square; that is information, not a test. The norm-1 torus liars are C_h × C_h in the
  same way (§3.1).

Steps (a) and (b) of R2 (`rerun-merged.md` §3.4) are done, and step (c) is answered for uniformly
sampled kernels and for size-fixed shapes (`work/growing-identity.md`; scope as in
`audit/referee-2026-11-30b.md` §5). (a) The model
ladder is fixed shape, nested, per size, per input (AKS's rule) and read-out; Thm 1 extends to nested
conjunctions (Thm A), its construction fails at s′ as predicted, and with read-out the model is P
(Prop 0). (b) The census ran to 10¹², not 10⁹. Carmichael and Lucas–Carmichael never fire on Ω = 2,
p² included; the torus and pass-rate families do fire on Ω = 2, at twin-prime products and at
p(2p − 1) and p(3p − 2) (Prop K). (c) In a group containing the constants, an introspective subgroup
cannot be full at every semiprime: its constants are Fermat-liar-like, so its pass rate at pq is at
most (k·g)²/((p − 1)(q − 1)) with g = gcd(p − 1, q − 1), and where it is not small Theorem B factors N
(Cor B3). What is left of (c) is subgroups given by generators rather than sampled from a group
containing the constants, such as AKS's ⟨X + a⟩, whose fullness is an introspection conjunction
(Thm C). Open, in order: introspection conjunctions under
AKS's own shape rule, where Thm C's union bound over shapes fails; shapes r ≈ n; and the honest form
of C2(a), whether one ring of poly(n) degree can decide SEMIPRIME by a single zero test without
read-out. A proof that it cannot would be a lower bound for single-ring algebraic programs; a
positive answer would be an AKS-style identity for SEMIPRIME. Φ_k-tori and CM curves were not
censused, and an elliptic form of Thm B is not proved. The literature map of
semiprimality and almost-primality testing (Frobenius and Lucas pseudoprimes restricted to two
prime factors, the N^{1/3} reformulation) is still to do. The concrete AKS-style
characterizations in hand are the faces of μ(N) in §6.3.

### 6.2 Logarithmic, analytic and Fourier

O(n) bits of log N determine N, so the question is computational: is there an analytic
functional of N, evaluable to poly(n) precision in poly(n) time, from which Ω, ω or one
SEMIPRIME bit can be read efficiently? Known obstacles remain (Perron inversion cost, Möbius
pseudorandomness against AC⁰, the scoped empirical nulls), but none is an impossibility
result.

The rerun gave the question a sharp form. With P(s) = Σ_p p^{−s}, the Dirichlet series
½(P(s)² + P(2s)) has coefficient 1[Ω(N) = 2] at N^{−s} **[proved, elementary]**
(`rerun-analytic.md` A5), and the series is cheap to evaluate. So SEMIPRIME is one coefficient of
a computable series, and the whole difficulty is extraction. Two restricted sketches (§3.2) say
what does not extract it: fixed linear combinations of Dirichlet-series values need
(number of twists) × (height) ≳ N (A1), and Pfaffian formulas in log N of polynomial degree,
read by sign, need chain length Ω(√n) (W3). Neither covers bit-level computation on log N, which
is computation on N. Two leak rules from §3.1 shape what is worth trying: a procedure that can
be restricted to primes in a size window factors N by bisection (A3), so a fast method has to be
global; and a real invariant of pq that is monotone in p + q and can be computed accurately
enough to fix p + q to within about N^{1/4} factors N by Coppersmith (A2).

Concrete targets from the merged ranking: the composite-modulus form of the twisted
second-moment reciprocity M(h, N) = Σ_{χ mod N} χ(h)·|L(½, χ)|² (Conrey; Young; Bettin), where
one derivation sorts the divisor terms into size-like terms (which factor N; exact M(1, N) would
give φ(N)) and count-like terms (c^ω) (R4, `rerun-merged.md` §3.3); a fast evaluation of
Kloosterman sums at composite modulus, which would make the fourth-moment row of §3.4 usable;
and exact hyperbola counting with the unit twist of x² + xy − y², whose representation count is
2^ω when every p ∣ N splits (R5, `rerun-merged.md` §3.5). One older link stands:
r₂(N) = 4·Σ_{d∣N} χ₋₄(d) is the N-th Fourier coefficient of θ(z)², and for semiprimes
N ≡ 1 (mod 4) it decides whether p ≡ q ≡ 1 (mod 4) (§6.4). Which modular-form coefficients at a
single composite N are computable without factoring is a well-posed question. Part of it is answered:
for a normalized Hecke eigenform of even weight, not of CM type, a polynomial-time a(n) would factor a
density-1 set of RSA moduli, using a(pq) and a((pq)²) (Bach–Charles, arXiv:0708.1192, Thm 2.2; for τ,
under Lehmer's conjecture). **[known]** CM forms and odd weight are outside the theorem, so the bare
counts r_D(N), which come from weight-1 theta series, are covered neither way
(`work/multiplication-representations.md` §4.11). This is the Bach–Charles literature step of
`rerun-merged.md` §3.2 and the scope check of `rerun-geometry.md` G7.

### 6.3 Residues, complete sums and reciprocity

Residues at enough moduli determine N, so residue data cannot be dismissed as blind; ideas
built on residues have to be judged on whether they extract ω efficiently.

The rerun's strongest convergence is here (R1, `rerun-merged.md` §3.1). Every factor-free
quantity the project knows how to compute in poly(n) time comes from a Euclid-type descent:
Jacobi symbols, quadratic Gauss sums, Dedekind sums, power-residue symbols, floor sums. At
N = ∏p each such value factors into local factors that are Dirichlet characters in p, times
computable magnitudes. μ(N) needs the local factor −1 at every p, which is not a character. Yet
for odd squarefree N, μ(N) is now known to equal a single complete Jacobi sum and, up to
(−1/N), the sign of one explicit permutation; and, empirically, ω(N) mod 2 is a root number up
to computable factors (§3.4). Three lists, in four phrasings, conjectured the same thing: no
descent reaches a product of non-character local factors. W1 shows that the conjecture has
content, because power maps have local signs that are not characters (§4.2).

**What the permutation-sign work settled** ([`work/permutation-sign.md`](work/permutation-sign.md)).
The W1 identity holds for every valid exponent k, not only primes k > N, and extends to every odd N
through Liouville's λ(N) (§3.4). Rédei, Dickson, étale-algebra and ±1-quotient families all have
closed-form composite signs. Each one that is not a congruence function is μ, λ or the Jacobi symbol of a
hidden integer, none known to be computable without the factors. ("Every closed form needs the factors"
was withdrawn by the referee: an étale algebra of even degree gives the computable sign (D/N), and
"needs" is not a proved lower bound for any family.) The dichotomy is exact at the
level of congruences (§3.1): a sign family reduces to Jacobi symbols, that is, to a function of N mod M,
iff its local sign extends to a character of the group generated by the family's domain classes, and
otherwise no fixed modulus works. It has to be read on the domain: the local sign −χ₋₄(p) of x^3 is not
a character on all primes, but x^3 is a congruence family, because on its domain p ≡ 2 (mod 3) that
sign agrees with (3/p). Outside the congruence case, every sign examined is equivalent under randomized
reductions to μ, to λ, or to a Jacobi symbol of a hidden integer such as φ(N). Reciprocity stops at a
precise point: the power-map sign is a character of conductor 4 in k, so the k side carries nothing to
descend on, and no law P(k, N)·P(N, k) = R(N mod m, k mod m) can hold, because the swapped sign
P(N, k) of x ↦ x^N on ℤ/k is identically +1.

The congruence case has a mechanism (`ideas/rerun-geometry.md` D.2, **[proved, given Woods 2015]**). A
permutation family of [0, N) defined by one fixed Presburger formula has an inversion count that is
eventually a quasi-polynomial in N, so its sign is eventually periodic, and it can never equal μ(N) or
λ(N) up to a periodic factor. Jacobi symbols escape Presburger through the product a·x with both a and
N growing, and the Euclid descent computes them; power maps escape through x·x, and no descent is
known. The geometric analogue of the Dickson family is multiplication by m on E(ℤ/N), whose sign is
(m / #E(ℤ/N)) (§3.4). Question 6.5 is now answered as far as it goes (`work/dickson-signs.md`). Dickson
signs are Jacobi symbols of the conic orders |T_a(ℤ/N)|; two values of a decide QR on Pell-free N; and extracting a
hidden order from the signs is open. A twist argument suggests that the elliptic signs are QR-hard in
the same way **[sketch]** (`dickson-signs.md` Remark 3.5).

Two cautions travel with it:

- **It only makes sense in a model.** With arbitrary poly-time post-processing,
  "descent-computable" includes all of P: Jacobi symbols at the first 40 odd primes already
  separate every non-square odd 15-bit N (C13). The model has to limit how descent outputs are
  combined, a theorem there is in-model (C15), and it must be checked against trivial functions
  the model cannot compute.
- **Unrestricted, it is out of reach.** The "only if" half of W1's dichotomy, applied to power
  maps, says μ(N) is not poly-time computable. That implies factoring ∉ P, hence P ≠ NP. More
  exactly, μ and λ lie in UP ∩ coUP, so such a proof would show UP ∩ coUP ⊄ ZPP
  (`work/permutation-sign.md` Prop 6.2). Only an in-model version is a realistic theorem target.

Done: the literature check for the permutation identity, and the search over Dickson and Rédei
maps. The prime case of the identity is Wang–Wu (2019, Thm 1.2), and power maps on finite groups are
Hablicsek–Mantilla-Soler (2011). Neither treats ℤ/N with its zero divisors or mentions μ, so the
composite statement is folklore-level; the λ, Dickson and congruence-criterion results were not found
in the four sources read, and a wider search (checklist A.9) comes before any novelty claim. Next
steps, cheapest first: the same literature check for the conic-sum identity; the remaining searches,
all predicted null (a reciprocity relation for Σ_x ((x² + c)/N), the same for twisted Dedekind sums,
the joint kernel of power-residue symbols for e = 3, 4, 8, and reciprocity-computable invariants of
Γ₀(N) at 40–64 bits with the log₂N control); the open steps left by `work/dickson-signs.md`, namely
whether the two-parameter Dickson oracle detects square factors, where a single-parameter oracle sits
relative to QR, and the hidden-quadratic-field Problem 5.1; then the closure lemma, stated for a
rewriting-system model of descent, with the congruence criterion as its congruence-level special case.

### 6.4 Additive counts, class numbers and genus theory

F_g(N) = Σ_{p∣N} g(p) for g depending on p mod M defines a family of intermediate problems.
For g = 1[p ≡ 1 mod 4] and N = pq ≡ 1 (mod 4) with p ≠ q, F_g ∈ {0, 2} decides whether N is
a sum of two squares. Where these problems sit relative to ω, to SEMIPRIME and to factoring is
open in this project and worth a literature check (e.g. Rabin–Shallit on sums of squares). One
placement is now known. Whether every p ∣ N is ≡ 1 (mod 4) is the QR question for −1, so it lies below
QR, and comparing the Dickson signs at a = 1 and a = −1 decides it unless the set of prime factors
≡ 3 (mod 4) is Pell-exceptional, as it is for 3·7·19·31 and for the balanced 67·71·199·239
(`work/dickson-signs.md` Cor 3.3(c), corrected in `audit/referee-2026-11-30b.md` §3.2).

**The genus ladder** (R3, `rerun-merged.md` §3.2). Genus theory ties the 2-rank of Cl(D) to the
number of primes dividing D, and varying an auxiliary multiplier m removes the 4-rank (Rédei)
obstruction. Empirically, ω(N) = 1 + min_m [v₂(h(−Nm)) − ω(m)] over a few dozen small m
(`rerun-fourier.md` F4), and for the ω = 2 versus ω = 3 decision h(D) mod 2^{r+1} suffices, with
r ≤ 3 the predicted 2-rank (`semiprime-round.md` S3; it decides ω, not Ω, so it needs a
squarefreeness test beside it). **[empirical]** Exact h(D) factors D, so the question is whether
h(D) modulo a small power of 2 is easier for composite D. For prime discriminants, h(−p) mod 8
and mod 16 follow from representations of p by binary forms (Barrucand–Cohn, Williams); the
composite analogue needs representations of N, whose count is again a bare count.

The decisive calculation is a **composite Mordell congruence**. Mordell's theorem ties h(−p)
mod 4 to the half-factorial ((p − 1)/2)! mod p for primes p ≡ 3 (mod 4). For squarefree
semiprimes N < 3000, the Gauss half-factorial of N is a square root of ±1 mod N, and a
non-trivial one (so a gcd factors N) in 487 of 587 cases **[empirical]**. If h mod 4 determines
that square root, then h mod 4 is factoring-hard and the hub closes with a theorem. If not,
h(D) mod 8 becomes the cleanest single target in the project. A first search for a Euclid-type
recursion for H(x, D) = Σ_{0<a<x} (a/D) mod 8, the analogue of Dedekind reciprocity, has been run
(`ideas/rerun-geometry.md` C3). With odd D ≤ 2001, neither a one-step descent (x, D) → (D mod x, x)
carrying congruence data and the next sums, nor any function of the continued-fraction digits of D/x
mod 4 or 8, determines H(x, D) mod 8: in well-populated groups at least 1.88 of 2 bits (D prime) and
2.91 of 3 bits (D composite) stay undetermined, while the same test recovers the Jacobi symbol
exactly. **[empirical, scoped to those forms]** The next form to test is a vector-state descent that
carries several auxiliary sums and the full partial quotients, as the floor-sum recursion does.

### 6.5 Representatives, lifts and lattices

Integer invariants of canonically lifted matrices over ℤ/N (determinants, Smith and Hermite
forms, reduced bases) are not ruled out. The nulls in `integer-rank.md` and
`lattice-hatch4.md` are data for the features and sizes they tested. The rerun narrowed one
corner by a mechanism-level argument (`rerun-algebraic.md` C8): the Smith normal form of a
matrix whose entries are fixed integer polynomials in N gives only h(N) times a divisor of a
fixed resultant, and a lattice that contains N·ℤ^k reduces to Howell form over ℤ/N. Canonical
lifts with no N·ℤ^k adjoined stay open (C9).

One cheap experiment is queued (R10, `rerun-merged.md` §4, item 8): Howgrave-Graham lattices for
a divisor in a window wider than the provable bound, on balanced pqr versus pq at 60–90 bits,
with the log-size control (`semiprime-round.md` S5). W7's classifier on continued-fraction
partial quotients and Gram–Schmidt profiles is the same experiment. AUC ≈ 0.5 at δ = 0.02 would
close it.

### 6.6 Representations of multiplication

Sera asked whether some framing of multiplication itself makes Ω, SEMIPRIME or factoring fall out
([`work/multiplication-representations.md`](work/multiplication-representations.md)). The survey examined
26 representations: digits and carries, residue systems, logarithms and the Dirichlet ring, composition
(x^N = x^p ∘ x^q, whose decomposition length is Ω(N) by Ritt), operators (Shor, Bost–Connes, the primon gas),
lattices and quaternions of norm N, fixed and growing polynomial families, binomials, Euclid's algorithm,
lens spaces and knots, symbolic dynamics, SL₂(ℤ/N), N-units and genus, automata and OBDDs, carry cocycles,
interval tilings, modular forms, and exponent coordinates. In each, the factorization is present and the
cost of reading it reappears in one of six places: conversion into the representation, an object of size
about N, an exponential search, a birthday collision mod p, a signal carried only by factor witnesses, or a
model outside classical P. The one framing in which factoring falls out is Shor's, and it is quantum.

What it adds:

- **A design specification**, read off Berlekamp, AKS, Jacobi and Shor: a cheap encoding, a CRT splitting,
  a linear structure over a *field* of polynomial dimension (or a Euclidean descent), and a readout that is a
  count, not a witness. Over ℤ, nothing in the list has the last two together. Berlekamp has them over 𝔽_q[x]
  because of the constant field, the function-field point of `rerun-algebraic.md` C3, `rerun-fourier.md`
  F11 and `rerun-geometry.md` G11. The spec is a heuristic, not a model: with arbitrary post-processing, linear algebra includes all of P
  (C13).
- **Two small results** (§3.1, §3.2): fixed families over ℚ see only thin sets (T1, restricted, fails C15),
  and explicit N-units factor N (T2).
- **Three filter entries**, added to `rerun-merged.md` §6: witness-borne averages, birthday collisions among
  representations of N, and thin reducibility of fixed families.
- **The norm-form trade-off**, as an observation: two-square representations are hard to find and any two
  factor N (Euler); four-square representations are easy to find (Rabin–Shallit) and two of them share a
  factor with probability about 1/p (E2). No form examined is at both ends.

The open question, in the survey's form: is there a structure computable from N in poly(n) time, linear over
a field and of poly(n) dimension, whose dimension, rank, sign or order of vanishing determines [Ω(N) = 2]
without exhibiting a witness? Stated this way it needs a natural candidate or a restricted model. It overlaps
the growing-shape question of §6.1 and the descent question of §6.3.

---

## 7. Proposed next round

The merged ranking, with the reasons for each position, is in
[`ideas/rerun-merged.md`](ideas/rerun-merged.md) §3–§4. In order:

1. **Non-character local factors (R1, §6.3).** The permutation-sign search is done
   (`work/permutation-sign.md`): every sign family examined is a congruence function or equivalent
   to μ, λ or a hidden Jacobi symbol. Question 6.5 is answered as far as it goes
   (`work/dickson-signs.md`): two-parameter Dickson signs are QR-hard on Pell-free N, and factoring from
   them is the open hidden-field Problem 5.1. The referee checked the elliptic analogue numerically on
   small pq (`dickson-signs.md` Remark 3.5, 56 cases, no failure); it stays a sketch because an
   algorithm cannot check that every #E(𝔽_p) is odd. Next: the remaining searches predicted null, then the
   closure lemma in a rewriting-system model of descent, with the
   congruence criterion as its base case. A proof would be a restricted theorem showing that, inside
   the model, the Jacobi symbol is computable and μ is not. A counterexample would be the result the
   project is looking for.
2. **Class numbers mod 2^k (R3, §6.4).** The composite Mordell congruence: does h(−Nm) mod 4
   determine a non-trivial square root of 1 mod N? The side search for a one-step Euclid recursion
   mod 8 is done and null on the forms tested; a vector-state version is the remaining variant.
3. **Twisted second moments at composite modulus (R4, §6.2).** Redo Young's or Bettin's
   off-diagonal analysis with a Möbius decomposition over d₁, d₂ ∣ N and classify every divisor
   term as size-like or count-like; compute M(h, N) exactly for N ≈ 10³–10⁴ as a check.
4. **Growing-shape AKS identities (R2, §6.1).** The model, the nested and size-fixed cases and the
   Korselt census are done (`work/growing-identity.md`). Next: introspection conjunctions under AKS's
   own shape rule, then whether a single ring of poly(n) degree decides SEMIPRIME by one zero test
   without read-out. The independent referee is done (`audit/referee-2026-11-30b.md`): Prop 0, Lemma L
   and Thms A–C hold in their models. The formal-ring
   case (§6.1; `rerun-complexity.md` K4) is a separate, smaller question: write the automaticity
   lemma carefully and try the covering step with Müllner's theorem.
5. **Exact hyperbola counting with a unit twist (R5, §6.2).** Count hull vertices for
   x² + xy − y² in one fundamental domain of the unit action, for X ≤ 10¹², and look for
   self-similarity under the unit. The prediction is growth like X^{1/3}.

**Alongside**, each about a page: W3 and A1 written into `work/real-arith.md` as the restricted
replacement for the withdrawn Lemma 0, and short write-ups of A12, W2 and W4 (§1). **Cheap probes
with predicted nulls:** S10's squarefreeness statistics (the p²q half of any ω-based SEMIPRIME
test), S5's lattice distinguisher (§6.5), and four small searches (`rerun-merged.md` §4,
item 11). **From the complexity rerun** (`ideas/rerun-complexity.md`): a write-up of
SEMIPRIME ∈ SZK (K3) with W4; the open arrow SQUAREFREE ≤ QR, now settled in the generic group model
and open in the real model (`work/squarefree-qr.md` §10: a Weil-type theorem for QR on bounded-degree
ring expressions, the real-model reach of the 2-power hierarchy beyond 1/3, and the conductor of the
Jacobi character on ω = 2); the literature question of which weak arithmetic proves AKS
correct in relative form (K5); and a proposed checklist line A.11 for the auditor to accept or
reject (K6): before claiming that an encoding is blind to ω or Ω, ask whether N can be recovered
from it in polynomial time, because if it can, the claim implies P ≠ NP. The referee recommends
accepting it as a corollary of A.2 (`audit/referee-2026-11-30b.md` §8).

**From the cubefree thread** (`work/cubefree.md` §10): whether non-generic use of the cubic symbol tells
p³q from pq in the generic blind case ℓ(p) ≥ ℓ(q); whether CUBEFREE ≤ SQUAREFREE; a polynomial-time
distinguisher for balanced p³q against pq (best known N^{1/16}); any cheap source of Θ(log p) bits about
p to shorten the BDH hint; and the generic ceiling on p⁴q with the quartic symbol over ℤ[i].

**Carried over from the previous plan:** the narrow oracle model of §5 (prove the
guessing-plus-concentration elimination with explicit parameters, or show where it fails, with a
reviewer running C5, C6, C11, C12 and C17); placing r₂(N), the sum-of-two-squares decision and the
congruence-weighted counts of §6.4 relative to ω, SEMIPRIME and factoring, with citations; and the
literature map of §6.1.

Assignments should name a concrete question, not "the sole remaining gap", and reviewers
should be independent of the workers whose claims they check. Every new proposal should pass the
pre-reject filter in `rerun-merged.md` §6 before it is assigned.

---

*Sources: `literature/known.md`, `literature/triage.md`, every note in `work/` (each now
carries an audit banner where its claims changed), `ideas/`, `work/referee-report.md`
(superseded where it conflicts with the audit), the external review of 2026-11-30,
[`audit/AUDIT-2026-11-30.md`](audit/AUDIT-2026-11-30.md), and the rerun round:
`ideas/rerun-fourier.md` (PR #42), `ideas/semiprime-round.md` (PR #43),
`ideas/rerun-algebraic.md` (PR #44), `work/semiprime-identity.md` (PR #45),
`ideas/rerun-wildcard.md` (PR #46) and `ideas/rerun-analytic.md` (PR #47), merged in
[`ideas/rerun-merged.md`](ideas/rerun-merged.md); `work/permutation-sign.md` (PR #49);
`ideas/rerun-geometry.md` (PR #50); `work/multiplication-representations.md` (PR #51);
`work/growing-identity.md` (PR #52); `ideas/rerun-complexity.md` (PR #53);
`work/dickson-signs.md` (PR #54); the referee report on PRs #49 and #51–#54,
[`audit/referee-2026-11-30b.md`](audit/referee-2026-11-30b.md) (PR #55); `work/squarefree-qr.md`
(PR #56); and `work/cubefree.md` (PR #57).*

*On GRH: the previous synthesis recorded an announced proof of GRH for Dirichlet
L-functions (L. Alpöge with Anthropic's Claude, November 2026). The audit does not evaluate
that claim. None of the project's results depends on it, because the project's earlier uses of
GRH were outside the range where GRH error terms control the main terms (C6). The rerun adds one
use that is in range: Bach's bound, a statement about a single modulus N, makes the Carmichael
test of §3.1 deterministic. If the announced proof stands, that test is deterministic
unconditionally. The randomized test needs no hypothesis. The complexity rerun adds two more
in-range uses of the same bound: [ω ≤ k] ∈ P^QR for fixed k, and an NR test for gcd(N, φ(N)) = 1
(§1; `rerun-complexity.md` K1b, K1d, as corrected in `audit/referee-2026-11-30b.md` §4). The Dickson-sign QR test of §1 uses GRH for one modulus of size at
most 4N² at a time, and has an unconditional version with O(n²)-bit primes (`work/dickson-signs.md`
Thm 3.1).*
