# Rerun ideas, merged and ranked

*Merge of the five idea lists from the 2026-11-30 rerun round, read against the worker result and the
audit of the same day. Sources: [`semiprime-round.md`](semiprime-round.md) (PR #43, items S1–S10),
[`rerun-algebraic.md`](rerun-algebraic.md) (PR #44, candidates C1–C16 and structural facts AF1–AF5, which
that file calls F1–F5), [`rerun-fourier.md`](rerun-fourier.md) (PR #42, F1–F13),
[`rerun-analytic.md`](rerun-analytic.md) (PR #47, A1–A12), [`rerun-wildcard.md`](rerun-wildcard.md)
(PR #46, W1–W11), the worker note [`work/semiprime-identity.md`](../work/semiprime-identity.md) (PR #45;
"Thm 1", "Cor 1", "Prop 2" below) and the audit [`audit/AUDIT-2026-11-30.md`](../audit/AUDIT-2026-11-30.md)
(PR #41). Labels follow [`REVIEW_CHECKLIST.md`](../REVIEW_CHECKLIST.md).*

## Summary

- **62 candidates reduce to 13 mechanisms** (§2). Every mechanism was reached by at least two of the five
  lists, and 17 specific ideas were found independently by two or more lists working blind (§2.2). That
  shows these ideas are natural. It does not show the map is complete.
- **Nothing on any list is an algorithm.** Every live item is either a factor-free characterization (the
  information is present in N and no efficient evaluation is known) or an experiment whose predicted
  outcome is a null.
- **Top 5 for the next round** (§3):
  1. **Non-character local factors (R1).** μ(N) now has four factor-free faces: a single Jacobi sum, the
     sign of one explicit permutation, a root number, and quaternion ramification. Three lists, in four
     phrasings, conjectured the same restricted theorem about what reciprocity can compute.
  2. **Class numbers mod 2^k (R3).** ω reduces, empirically, to 2-adic valuations of a few class numbers.
     One calculation, a composite Mordell congruence, should decide whether that is factoring in disguise.
  3. **Twisted second moments at composite modulus (R4, F5).** One derivation sorts the divisor terms
     into size-like (factoring) and count-like (c^ω).
  4. **Growing-shape AKS identities (R2).** Thm 1 settled the fixed-shape case. The growing-shape case
     needs a model before it needs a search.
  5. **Exact hyperbola counting with a unit twist (R5).** Found three times (F3, S4, A9); one experiment
     on a norm form with an infinite symmetry group.
- **Settled this round** (§5): fixed-shape AKS identities (Thm 1, restricted model); S6's search and its
  audit flag; the fixed-shape parts of F10, W9 and C2(a); the "signs are Dirichlet characters" lemma of C4
  (refuted by W1).
- **Write-ups to do alongside** (§4, item 6): W3 and A1 as the restricted replacement for the withdrawn
  `real-arith.md` Lemma 0, plus A12, W2 and W4. They are cheap and they fix the record.
- **One consolidated pre-reject filter** (§6) and **eight corrections to other files** (§7). This merge adds
  a dated note at each of those locations.

## 1. Conventions

- **Prefixes.** S = `semiprime-round.md`; C and AF = `rerun-algebraic.md` candidates and structural facts;
  F = `rerun-fourier.md`; A = `rerun-analytic.md`; W = `rerun-wildcard.md`. Thm 1, Cor 1 and Prop 2 are in
  `work/semiprime-identity.md`.
- **Labels.** [proved, elementary]: a complete short proof is in the source; "re-checked" means it was
  re-derived for this merge and tested numerically. [proved, model M]: a theorem inside model M only.
  [known]: prior art. [sketch]: an unreviewed argument. [empirical]: numerical, within the stated range.
  [open]. [refuted]: a conjecture shown false.
- **Information versus extraction.** For every characterization below, the information is present: the
  quantity is a function of N. By checklist C1–C4 that is never an obstruction. It is also not progress
  until someone computes the quantity efficiently, so each entry says what blocks extraction.
- **SEMIPRIME means Ω(N) = 2.** A test built on ω or μ has to be paired with a squarefreeness test to
  reject p²q (checklist C7; R13).

## 2. The dedup map

### 2.1 Mechanisms

| # | mechanism | members | lists | status after this round |
|---|---|---|---|---|
| R1 | Non-character local factors: the faces of μ(N), and what reciprocity can reach | S1 (parity half), S7, S9, C4, F1, F11, F13, A7, A10, W1, W10 | all five | live; **#1** |
| R2 | AKS-style identities: the cofactor survives only as an exponent in another characteristic | S6, C1, C2, C12, C16, F10, W9 (and AF2–AF4) | S, C, F, W | fixed shape closed (Thm 1, restricted); growing shape live; **#4** |
| R3 | Class numbers mod 2^k and bare representation counts | S2, S3, F4 | S, F | live; **#2** |
| R4 | Moments over all characters mod N; complete sums whose magnitude carries 2^ω | F5, F6 (and the Kloosterman half of S1) | F, S | live; **#3** |
| R5 | Exact summatory counting: the hyperbola and its relatives | S4, F3, F8, A3, A9, A11 | S, F, A | live; **#5** |
| R6 | The square-class group (Z/N)^×/□ ≅ (Z/2)^ω: densities, collisions, automorphism counts | S8, C6, C7, W11 | S, C, W | specifications and framings |
| R7 | ω as an additive invariant: orders of vanishing, S-unit rank, virtual cohomological dimension | C3, C5, A4, W5 | C, A, W | long shots |
| R8 | Restricted analytic theorems: what linear, tame or sparse extraction can read | F2, F7, F12, A1, A2, A5, A6, W3 | F, A, W | write-ups |
| R9 | Orbit and constituent counting (Burnside) | C13, C15, F9, A8 | C, F, A | closed as filters |
| R10 | Lattices and Diophantine approximation | S5, C8, C11, W7 | S, C, W | one cheap experiment |
| R11 | Structures that see p only at degree p (Witt vectors, λ-rings, formal groups, Z/N²) | C9, C14 (and S's screened list) | C, S | closed mechanism |
| R12 | Complexity placement, certificates, best-known exponents | C10, A12, W2, W4, W8 | C, A, W | write-ups |
| R13 | Squarefreeness, the p²q half of Ω = 2 | S10, W6 | S, W | prior art (Booker–Hiary–Keating); one cheap probe |

Counts: 11 + 7 + 3 + 2 + 6 + 4 + 4 + 8 + 4 + 4 + 2 + 5 + 2 = 62.

### 2.2 Independent rediscoveries

| idea | found as |
|---|---|
| the cross-characteristic primality problem (the cofactor is visible only as an exponent mod p) | C2, W9, F10's "what is left", S's framing paragraph, Thm 1 §6.1 |
| one conjecture about what descents compute (§3.1) | F1's closure lemma, F11, S9, W1's sign dichotomy |
| an identity search for semiprimes, answered for fixed shape by Thm 1 | S6, C2(a), W9(b), F10(ii) |
| μ(N) as a Jacobi sum of a quadratic | S1, F1 |
| μ(N) through a total non-residue and quaternion ramification | C4, W10 |
| genus theory over auxiliary discriminants | S3, F4 |
| Salié sums factor N | F6, S1's calibration lemma |
| d(N) = D(N) − D(N − 1) | S4, F3, A9 |
| localising a count by prime size factors N | A3, S4, F3 |
| the Weil representation: 2^ω constituents, τ(N) orbits, a heavy-tailed estimator | C15, A8 |
| the coprime zeta has a zero of order ω at s = 0 | A4, W5 |
| Booker–Hiary–Keating as the squarefreeness precedent | S10, W6 |
| Prony recovers divisors from σ_{it}-type sums | A6, S's screened list |
| the function-field mirror (Berlekamp, Stickelberger) | C3, F11, W's function-field note |
| square classes generated by small primes (Bach's bound) | W11, C7, C16 |
| root numbers need conductor ≥ rad(N) | A10, F13's obstruction |
| Witt vectors and Z/N² see the cofactor only mod p | C9, S's screened list |

## 3. The top 5

### 3.1 R1. Non-character local factors: the faces of μ(N), and what reciprocity can reach

**Merged statement.** Every factor-free quantity the project can compute in poly(n) time comes from a
Euclid-type descent: Jacobi symbols, quadratic Gauss sums, Dedekind sums, power-residue symbols, floor
sums. At N = ∏p, each such value factors over the primes as a product of local factors that are Dirichlet
characters in p, times computable magnitudes. μ(N) = ∏(−1) needs the local factor −1 at every p, and that
is not a character. All five lists found factor-free objects whose value is μ(N), or (−1)^{ω(N)}, up to
computable factors. Three of them, in four phrasings, conjectured that no descent reaches such objects.

**What is established.**

- **Conic sum** [proved, elementary; re-checked] (S1, F1). For odd squarefree N and f = ax² + bx + c with
  gcd(2a·disc f, N) = 1,

    Σ_{x mod N} (f(x)/N) = μ(N)·(a/N).

  For non-squarefree N under the same conditions the sum has absolute value at least 3, so it also flags
  p²q. The proof is CRT plus the classical local evaluation Σ_{x mod p} (f(x)/p) = −(a/p), with the factor
  p^{e−1}·Σ_x (f(x)/p)^e at p^e. The sources checked 2,714 and 1,213 cases; this merge re-checked 2,163
  (N, f) pairs with N < 1200.
- **Power-map sign** [proved, elementary; re-checked; prior art unchecked] (W1). For odd squarefree N and k
  coprime to λ(N),

    sgn(x ↦ x^k on Z/N) = (−1)^{ω₁(N)·(k−1)/2},  ω₁(N) = #{p | N : p ≡ 1 (mod 4)}.

  So for k ≡ 3 (mod 4), **μ(N) = (−1/N)·sgn(x ↦ x^k)**. Proof (W1): by CRT the permutation is a product of
  local ones, and their signs multiply because every |Z/p| is odd. On F_p^× a discrete logarithm turns
  x ↦ x^k into y ↦ ky on Z/(p − 1), whose sign is +1 when p ≡ 3 (mod 4) and (−1)^{(k−1)/2} when
  p ≡ 1 (mod 4). The source checked 5,697 pairs (N, k); this merge re-derived the proof and re-checked
  6,713. A prime k > N with k ≡ 3 (mod 4) always qualifies and is easy to find with randomness, so on odd
  squarefree N, μ and this one permutation sign are equivalent under randomized poly-time reductions.
  This is a characterization, not a test.
- **Root number** [empirical] (F13). E_N: y² = x³ + x² − N has split multiplicative reduction at every
  p | N, and w(E_N)·(−1)^{ω(N)}·(−1)^{#{p | 27N−4 : p ≡ 1 mod 4}} depends only on N mod 64 (all odd
  N < 6000). Choosing a small multiplier j with 27jN − 4 prime, one root number of E_{jN} gives ω(N) mod 2
  (300/300 random N in [10⁵, 10⁷)). This refutes the prediction in `round3.md` B5 that N-attached root
  numbers telescope to congruences.
- **Quaternion ramification** [known] (C4, W10). For squarefree N, the quaternion algebra ramified exactly
  at {p | N} is definite iff ω(N) is odd. Realizing it needs a total non-residue b, one with (b/p) = −1 for
  every p | N, and then (b/N) = μ(N). Total non-residues have density 2^{−ω} but cannot be recognized
  without deciding quadratic residuosity. The reduction "μ(N) ≤ sample a total non-residue" stands; W1
  gives a second target, which is deterministic once k is fixed.
- **C4's lemma is refuted** (§5).

**Information versus extraction.** The information is present in every case. Extraction is open in
every case:

- The conic sum has N terms. Expanding the Jacobi symbol through its Gauss sum maps the sum back to the
  Ramanujan sum c_N(1) = μ(N), with no descent (F1).
- The permutation sign is the parity of an inversion count, a "degree-k Dedekind sum". Dedekind sums
  are fast because reciprocity swaps the pair (a, N); a power map has no second integer argument to swap
  with N (W1).
- The root number needs local data at each p | N, or an approximate functional equation of length about
  √rad(N) (A10, [sketch, model: AFE methods]).

**The conjecture, in four phrasings.**

- F1: the closure of {quadratic phases, linear phases, at most one Jacobi factor} under the known
  reciprocities consists of expressions whose CRT local factors are characters in p.
- F11: every functional computable by Euclid-type descent, i.e. recursions (a, N) → (N mod a, a) with sign
  rules depending on residues modulo a fixed m, is a Dirichlet character of a times characters in N.
- S9: every descent-computable function, evaluated at N, is a function of N mod M and of the Artin symbols
  of N in a fixed abelian extension.
- W1: the sign of a succinct CRT-product permutation is poly-time computable iff its local sign is a
  Dirichlet character in p.

C4's false lemma said every algebraic permutation family has character-valued local signs. W1 shows that
power maps do not, and that is what makes the conjecture a real statement rather than a tautology.

Two cautions travel with it:

- **It only makes sense in a model.** With arbitrary poly-time post-processing, "descent-computable"
  includes everything in P: forty Jacobi symbols already separate every non-square odd 15-bit N
  (checklist C13). The model has to limit how descent outputs are combined, and a theorem there is
  in-model (checklist C15). It must also be checked against trivial functions the model cannot compute.
- **Unrestricted, it is out of reach.** The "only if" half of W1's dichotomy, applied to power maps,
  says μ(N) is not poly-time computable. That implies factoring ∉ P, hence P ≠ NP. Only an in-model
  version is a realistic theorem target.

**Decisive next steps, cheapest first.**

1. Literature. Is μ(N) = (−1/N)·sgn(x ↦ x^k) stated anywhere (Lerch 1896, Frobenius 1914,
   Brunyate–Clark on Zolotarev–Frobenius)? Is the conic-sum identity stated?
2. Searches. Each takes a few hours and is predicted null:
   - S1(b): a reciprocity relation T(N, c) = ε·T(N′, c′) for T(N, c) = Σ_x ((x² + c)/N);
   - S9: the same for the twisted Dedekind sum T(a, N) = Σ_k χ_N(k)((ak/N));
   - W1(c): more permutation families (Dickson D₇, D₁₁, D₁₃ with enough primes per class, Rédei
     functions), asking whether any family with non-character local signs has a closed-form composite
     sign;
   - S7: the rank of the span of computable power-residue symbols on (Z[ζ_e]/N)^× for e = 3, 4, 8 and
     N ≤ 10⁵, asking whether the index of their joint kernel grows with ω (F11 predicts it does not);
   - A7: a size-controlled battery of reciprocity-computable invariants of elements of Γ₀(N) that can be
     written down without factoring (Rademacher Φ mod 24, Dedekind sums, periods of Δ(Nτ)/Δ(τ)), at
     40–64 bits with the log₂N control.
3. Theory. Write the descent model as a rewriting system and attempt the closure lemma in it.

*[2026-11-30: step 1 for the permutation identity and the W1(c) search are done in
`work/permutation-sign.md`. The prime case is Wang–Wu 2019 (Thm 1.2); the composite μ form was not found in
the sources read. Every family examined (Rédei, Dickson, étale algebras, ±1 quotients) has a closed-form
composite sign, and every closed form needs the factors. Theorem 5.1 there is the congruence-level case of
the closure lemma.]* *[Referee 2026-11-30b: "needs the factors" holds for the closed forms that are not congruence functions, in the sense that they are μ, λ or Jacobi symbols of hidden integers; it is not a proved lower bound, and Theorem 4.2 at even degree gives the computable (D/N) (`audit/referee-2026-11-30b.md` §2).]*

**Why first.** Reciprocity is the project's only precedent for computing factor-sensitive data without
factoring, all five lists converged here, the searches are cheap, and both outcomes are useful. A proof is
a clean restricted theorem that explains why the Jacobi symbol is easy and μ is not. A counterexample
would be the result the project is looking for. R1 is also the most concrete form of "an AKS-style
characterization in another structure": W1's identity lives in the symmetric group, and what is missing is
an efficient check, as it was for primality before AKS.

### 3.2 R3. Class numbers mod 2^k and bare representation counts

**Merged statement.** Genus theory makes the 2-rank of Cl(D) equal to the number of prime divisors of D
minus one, up to a 2-adic correction. Varying an auxiliary multiplier m removes the 4-rank (Rédei)
obstruction, so ω(N) can be read from the 2-adic valuations of a few class numbers h(−Nm). Exact h
factors N, so the question is whether h(D) modulo a small power of 2 is easier.

**What is established.**

- [known] Genus theory. Exact h(D) and the regulator R(D) factor D (Shanks; Schnorr–Lenstra; the
  infrastructure). See `work/classgroup.md`.
- [empirical] S3: accept N iff some D ∈ {−N, −ℓN, −4ℓN} (ℓ a small odd prime) has v₂(h(D)) equal to the
  2-rank predicted for ω(N) = 2. On all odd N < 1500 it accepted 293/293 pq, rejected 76/76 pqr, and
  accepted 68/68 p²q. So it decides ω, not Ω, and needs R13 beside it. The number of discriminants needed
  has a geometric tail with maximum 14. For the ω = 2 versus 3 decision it suffices to know h(D) mod
  2^{r+1}, with r ≤ 3 the predicted 2-rank.
- [empirical] F4: ω(N) = 1 + min_m [v₂(h(−Nm)) − ω(m)] over m ∈ {1} ∪ {the first 40 odd primes} with −Nm
  fundamental. ω = 2: 150/150; ω = 3: 145/148 (the other 3 needed more m).
- [known] Mordell: ((p−1)/2)! ≡ (−1)^{(h(−p)+1)/2} (mod p) for primes p ≡ 3 (mod 4), p > 3 (F4 checked
  217/217). [empirical] For squarefree semiprimes N < 3000, the Gauss half-factorial
  ∏_{x<N/2, (x,N)=1} x is a square root of ±1 mod N, and a non-trivial one (so gcd factors N) in 487/587
  cases.
- Bare counts (S2). r_D(N) = w·Σ_{d|N} χ_D(d) is 2^ω when every p | N splits and 0 when some p ‖ N is
  inert; r₃(N) = 12h(−4N) for squarefree N ≡ 1, 2 (mod 4) [known]. The trace of the Fricke involution on
  S₂(Γ₀(N)) is class-number data (F9), so it lands here too.
- This sharpens `work/classgroup.md` §3.2: one discriminant does not give ω (v₂(h) ≠ r₂ in general), but
  the multiplier family does with high probability. That is moot for algorithms, since exact h factors N;
  it moves the question to h mod 2^{O(log n)}.

**Information versus extraction.** The information is present. h(D) is an incomplete Jacobi sum of length
about |D|/2 (Dirichlet's formula), and no method much faster than N^{1/2} is known even mod 8 for
composite D. For prime discriminants, h(−p) mod 8 and mod 16 follow from representations of p by binary
forms (Barrucand–Cohn, Williams), which needs only a square root modulo a prime. The composite analogue
needs representations of N, whose count is again a bare count. Mordell ties h(−p) mod 4 to a
half-factorial, and no poly(log p) algorithm for factorials mod p is known.

**Decisive next steps.**

1. The composite Mordell congruence (F4): express the Gauss half-factorial of N, or of Nm, in terms of
   h(−Nm) mod 4 and genus data. If h mod 4 determines a non-trivial square root of 1 mod N, as the 83%
   statistic suggests, then h mod 4 is factoring-hard and the hub closes with a theorem.
2. S3(b): search for a Euclid-type recursion for H(x, D) = Σ_{0<a<x} (a/D) mod 8 under (x, D) →
   (D mod x, x)-type steps, the analogue of Dedekind reciprocity.
3. Literature: composite analogues of the Barrucand–Cohn and Williams congruences; Bach–Charles, "The
   hardness of computing an eigenform", for coefficients at a composite index; Edixhoven–Couveignes.

**Why second.** The reduction is verified and the decisive step is one calculation. If it closes, it closes
a whole hub (h mod 2^k, r_D(N), genus sums) with a factoring theorem. If it does not, h(D) mod 8 becomes
the cleanest single target in the project.

### 3.3 R4. Moments over all characters mod N, and Kloosterman magnitudes

**Merged statement.** Sums over all characters mod N are where divisor information lives: orthogonality
turns them into lattice counts with coprimality conditions. The twisted second moment
M(h, N) = Σ_{χ mod N} χ(h)·|L(½, χ)|² obeys an exact reciprocity in (h, N) (Conrey; Young; Bettin), which
is a genuine two-parameter Euclidean descent.

**What is established.**

- [known] The reciprocity law itself. [open] Its composite-modulus form with explicit divisor terms.
  Möbius inversion over d₁, d₂ | N writes M(h, N) = Σ μ(d₁)μ(d₂)·T(h, N; d₁, d₂). A term that depends on
  (d₁, d₂) through a function that takes the same value c at every prime contributes (c − 1)^ω, which is a
  count. A term like ∏(1 − 1/p) is size-like and factoring-hard: computing M(1, N) exactly would give φ(N),
  so the composite law must contain divisor-dependent terms. The question is their shape.
- [empirical; heuristic variance] S1: the mean over units a of |K(a, 1; N)|⁴/N² approaches 2^ω (pq 3.55
  to 3.82, pqr 5.23 to 6.24, p²q about 5.6 at small N). The per-sample relative variance is about 3.5^ω,
  so a few hundred evaluations would separate ω = 2 from ω = 3 if K(a, 1; N) could be evaluated quickly.
  No fast evaluation at composite modulus is known; the Kuznetsov formula is the only modular handle.
- [filter] Salié sums mod N factor N (F6, S1). |S(a, b; N)| = √N·|Σ_{y² ≡ ab} e(2y/N)| (verified for
  all odd N < 400), and one value of S(1, 1; pq) to O(n) bits gives the non-trivial square root of 1
  (143/143).

**Decisive next steps.**

1. Redo Young's or Bettin's off-diagonal analysis with the Möbius decomposition over d₁, d₂ | N, and
   classify every term as size-like or count-like.
2. Compute M(h, N) exactly (via the Hurwitz zeta function) for N ≈ 10³–10⁴ with ω = 1, 2, 3. Test
   whether the differences M(h, N) − M(h′, N), in which the size-like main term cancels, carry a c^ω
   residual.

**Why third.** One derivation decides it, it is anchored in published reciprocity, and it is the only
descent on the lists that natively sums over all characters mod N. It ranks below R3 because the
derivation is harder, and because the likely outcome (every divisor term size-like) closes less.

### 3.4 R2. AKS-style identities: fixed shape is closed, growing shape needs a model

**Merged statement.** In (Z/N)[X]/(g), at the component of a prime p | N, Frobenius absorbs p and the
cofactor m = N/p survives only as an exponent: (X + a)^N ≡ σ_p((X + a)^m) (mod p), where σ_p : X ↦ X^p
(AF2; probe P1, 36/36). An identity that holds exactly for semiprimes needs a local verdict "m is prime"
computed in characteristic p with m entering only as an exponent. This is the cross-characteristic
primality problem (XCP). Nothing information-theoretic forbids it, since m < p^d − 1 once d ≥ 2, and no
such test is known.

**What is established.**

- **Thm 1** [proved, model: fixed-shape programs]. The model has fixed integer matrices, N entering only
  through polynomial exponents P(N) and polynomial coefficients, and outputs that are zero tests mod N (or
  mod N^κ for pure programs), Jacobi symbols of output entries, and N mod M₀, combined by any Boolean
  function of finitely many outputs. For every k ≥ 2 there are infinitely many squarefree pairs N | N′
  with Ω(N) = k and Ω(N′) = k + 1 on which every output agrees.
  - **Cor 1:** a pure identity that holds for all large semiprimes holds on whole residue classes, so its
    only remaining power is trial division.
  - **Mechanism:** Skolem–Mahler–Lech zero sets are finite plus periodic. AKS, Fermat and Lucas tests use
    the isolated zero m = 1 (cofactor 1, i.e. N prime), and that mechanism provably stops at Ω = 1.
  - **Caveat (C15):** the model computes primality and N mod M but not the top bit of N, and the fooling
    pairs differ hugely in size. For mod N^κ with κ ≥ 2 and programs that are not pure, the result is
    [heuristic] (a non-Wieferich-type condition).
  - This merge re-read the proof (periodicity, Frobenius trivialization at split primes, the Chebotarev
    choices of s and s′, and the Jacobi step through quadratic reciprocity) and found no gap.
- **Prop 2** [proved]: a single-point elliptic identity [P(N)]Q = O that holds for all large semiprimes
  forces P = 0. The general elliptic version of Thm 1 is [conditional on Lang–Trotter / Bunyakovsky-type
  input].
- [empirical] No identity survived. The worker screened 41 fixed-shape identities on all odd N ≤ 30,000
  and a 37-output classical battery. The apparent semiprime bias was trial division by 2, 3 and 5, and it
  vanished once the least prime factor exceeded 13. On random balanced 40-bit pq and pqr, 0 of 155,000
  zero tests accepted in either class, and the Jacobi rates differed by at most 0.007.
- **Residue leakage** [proved, elementary; folklore] (AF3). If an identity's passing set depends on
  (p mod r, q mod r), running every guess for primes r ≤ O(n log n) gives p + q mod ∏r > N, hence p + q
  and the factors. A useful guess-indexed family needs a guess-independent passing set.
- **Known-order lemma** [proved, elementary] (AF4). If |G(F_p)| = Q(p) and |G(Z/N)| = Q(N) for all
  squarefree N, with Q a fixed polynomial, then Q = x^k. This is why Pocklington, Lucas, ECPP and AKS
  certify primes only.
- **Korselt** [known ingredients] (C16). "N is Carmichael" says a subgroup is everything, so Lagrange
  makes it testable with random bases (co-RP), and Bach's bound makes the test deterministic under GRH. No
  pq and no p²q is Carmichael, so a pass certifies Ω ≥ 3. Growing conjunctions therefore do carry
  one-sided count information (checklist C14), but only on a sparse set: up to 10⁶ there are 0 Carmichael
  pq and 43 Carmichael numbers, all with Ω ≥ 3. Mixed-character tori are not safe: the norm-1 torus test
  accepts every twin-prime product q(q + 2) (25/25, probe P9), so one-sidedness has to be proved family by
  family. This corrects SYNTHESIS §6.1, which said such properties are "not testable with poly(n) bases".
- [known] The Fermat-liar group of pq is (Z/g)² with g = gcd(p − 1, q − 1), so the liar count is a perfect
  square (C12; probe P4, 300/300). This is information only: liars have density g²/φ(N).
- [sketch] C1's commutation lemma: identities built from the automorphisms X ↦ X^m, N-th powers and ring
  operations cannot single out "the right twist" without a CRT idempotent.

**Information versus extraction.** The cofactor is fully encoded at each component. Extraction is open in
general, and closed for fixed shape inside the model above.

**Decisive next steps.**

1. Define a poly-size growing-shape model: shape parameters r = r(N) and base sets of size poly(n),
   exponents integer polynomials in N, no integer representatives fed back, no gcd outputs. Then either
   extend Thm 1 to it or find the step that fails. The periods T_s and the Chebotarev conditions grow with
   the shape, so the choice of s′ is the place to look. This is C2(a), and a lower bound there is in-model
   (C15).
2. Coverage census (C16a): count the Ω = 3 integers up to 10⁹ certified by the union of the pure Korselt
   families (G_m with N − 1, the inert torus with N + 1, Φ_k-tori, CM curves at supersingular primes),
   with a proof that each family never fires on Ω = 2, p²q included. The expected result is a density
   tending to 0; this calibrates, it does not decide.
3. Search for subgroups that are not power-map kernels (AKS-type introspective subgroups of
   (Z/N[X]/(X^r − 1))^×) whose fullness condition holds at every semiprime and fails on a dense set of
   Ω ≥ 3 integers. That is the useful direction, and no candidate exists.

**Why fourth.** It is the question Sera asked, and it now has a precise shape. But Thm 1 answered the
fixed-shape version, the growing-shape version has no candidate mechanism, and the cheapest steps are a
model definition and a census. The concrete AKS-style characterizations in hand are R1's.

### 3.5 R5. Exact hyperbola counting, with a unit twist

**Merged statement.** With D(x) = #{(a, b) ∈ Z²_{>0} : ab ≤ x}, d(N) = D(N) − D(N − 1). So exact D at two
adjacent integers decides SEMIPRIME: d(N) = 3 means N = p², and d(N) = 4 means pq or p³, which the cube
test separates. D mod 8 decides ω = 2 versus ω ≥ 3 among squarefree N. Three lists found this (F3, S4,
A9).

**What is established.**

- [proved, elementary] The identities above.
- **Localisation leak** [proved, elementary] (F3, A3). A poly-time partial count
  H(x, y) = Σ_{a ≤ y} ⌊x/a⌋ gives #{d | N : d ≤ y} = H(N, y) − H(N − 1, y), and bisection on y factors N.
  More generally (A3), any Ω-procedure that can be restricted to primes in a size window factors N. A
  fast method for D therefore has to be global.
- [known] The best known exact algorithms for D(x) take about x^{1/3} steps (the convex hull of the
  lattice points under the hyperbola). The Θ(x^{1/3}) hull-vertex count bounds hull-walking methods
  only. D mod 4 is tied to parity counts of π-type sums; Tao–Croot–Helfgott compute the parity of π(x) in
  O(x^{1/2−c}), and poly(log x) is open.
- [filter] Farey sums (F8): Σ_{x ∈ F_M} e(Nx) = Σ_{d | N, d ≤ M} d·M(M/d), with M(·) the Mertens function
  (344/344). A fast Farey transform would compute Mertens values, and the weighted version that cancels
  them is trial division.
- [filter] Winding numbers (A11): the argument principle counts the zeros of a product factor by factor.
  Divisors are coincidences of two zero sets, which a closed-form winding cannot see without localising.
- This corrects `analytic.md` Wall A ("summatory, not pointwise"): it is not an obstruction to exact
  summatory algorithms. The cost is computing D exactly.

**Decisive next step: A9's unit twist.** Replace ab ≤ x by the norm form x² + xy − y², whose units ±φ^k
form an infinite group. Its representation count r(N) = Σ_{d|N} (5/d) is 2^ω when every p | N splits and 0
when some p ‖ N is inert. The region modulo units has finite area, the unit acts as a hyperbolic element
of SL₂(Z), and the boundary arcs are images of one another. Count hull vertices in one fundamental domain
for X ≤ 10¹² and look for self-similarity under the unit, which would be a reciprocity-type recursion. The
prediction is growth like X^{1/3}, because curvature, not symmetry, drives the vertex count. Secondary
steps: the exact map between D(x) mod 8 and counts of n ≤ x by v₂(d(n)), and whether Tao–Croot–Helfgott
extends to mod 8.

**Why fifth.** It turns the log-scale hope into a lattice-point question with known sub-√x algorithms, and
the experiment is cheap. The prior is a null: S4 rates the family weak.

## 4. The rest, ranked

6. **Write-ups that fix the record.** Do these alongside the top 5; each is about a page.
   - **W3 and A1 into `work/real-arith.md`,** replacing the withdrawn Lemma 0.
     - W3 [sketch, model: Pfaffian or o-minimal formulas in x = log N, read by sign]. The indicator
       1[Ω(N) ≤ 2] changes value ≫ 2^n·log n/n times on [2^{n−1}, 2^n). The ratio to 2^n·log n/n was
       measured between 1.48 and 1.67 for n = 10–22. The lower bound follows by counting odd m in the window
       with Ω(m) ≤ 2 and Ω(m + 1) ≥ 3: m + 1 is even, so Ω(m + 1) ≤ 2 would force (m + 1)/2 to be prime,
       which is rarer. By Khovanskii's bound, a Pfaffian formula with polynomial degrees needs
       chain length Ω(√n), and any fixed o-minimal family fails for large n.
     - A1 [sketch, model: fixed linear combinations of Dirichlet-series values, twists included]:
       (number of twists) × (height) ≳ N. The Laplace side needs care.
     - Neither says anything about bit-level computation on log N, which is computation on N.
   - **A12** [proved, elementary; re-checked; novelty unchecked]. Ω(N) = Ω(N^k)/k, so approximating Ω
     within additive (log M)^{1−ε} in the worst case is as hard as computing it exactly. Also
     d(N^k) = ∏(k·a_i + 1), so a constant-factor approximation of d at powers of N gives ω exactly, and a
     factor below √2 decides SEMIPRIME (re-checked on 2,000 random N). This is a worst-case equivalence:
     an algorithm can detect perfect powers.
   - **W2** [known, elementary]. Ω, ω, μ, λ, squarefreeness and SEMIPRIME are in deterministic Õ(N^{1/6}):
     remove every prime factor up to N^{1/3} with Pollard–Strassen, then apply AKS and a square test to the
     cofactor. The best known deterministic factoring is Õ(N^{1/5}) (Harvey 2021; Harvey–Hittmeir 2022).
     The gap is between best known rigorous deterministic algorithms only; ECM and NFS erase it
     heuristically. Sharpening target: detect a prime in (N^{1/4}, N^{1/3}] faster than Õ(N^{1/6}).
   - **W4** [sketch; placement only]. For x uniform on the units, H(x) − H(x² mod N) = ω(N), so
     {N : ω(N) ≤ k} ∈ SZK for every k via Entropy Difference. No promise is needed, because ω is an
     integer. This answers the SZK half of `work/average-case.md` A2. Factor-hiding certificates already
     exist (van de Graaf–Peralta, Boyar–Friedl–Lund, Gennaro–Micciancio–Rabin, Camenisch–Michels); what
     would matter is certificate density, which amounts to a randomized algorithm.
   - **A2, A3 and AF3** go into the pre-reject filter (§6).
7. **S10's statistic list (R13).** Test every poly-time statistic of M ↦ (M/N) that uses its algebraic
   form (values at algebraically related points, reciprocity-flipped evaluations) on squarefree N versus
   p²q at 64 bits, with the size control. It is quick to kill, and it is the p²q half of any ω-based
   SEMIPRIME test. Prior art: Booker–Hiary–Keating 2015, squarefreeness through the primitivity of χ_N,
   under GRH, in conjectured subexponential time.
8. **S5's lattice distinguisher (R10).** Build Howgrave-Graham lattices for a divisor in a window wider
   than the provable bound, on balanced pqr versus pq at 60–90 bits with the log-size control. AUC ≈ 0.5 at
   δ = 0.02 kills it in an afternoon. W7's classifier on continued-fraction partial quotients and
   Gram–Schmidt profiles is the same experiment. Existing nulls: `work/lattice-hatch4.md`.
9. **C5 and the additive-invariant framings (R7).** Γ_N = ⟨S, T, diag(N, N^{−1})⟩ equals SL₂(Z[1/N])
   [sketch], which has virtual cohomological dimension 1 + ω, and diag(p, p^{−1}) has a word of length
   O(log N). Test C5's heuristic that random walks see p only at order 1/p, and survey global invariants
   that detect flat rank without exhibiting a flat. The coprime zeta Σ_{(n,N)=1} n^{−s} has a zero of
   order ω(N) at s = 0 [proved, elementary] and poly-time coefficients, but continuing it needs φ(N) (W5),
   and its leading coefficient leaks the factors (A2).
10. **W8, proof complexity (R12).** Run CDCL solvers on multiplier CNFs at 20–40 bits, refuting N = abc for
    semiprimes versus N = ab for primes. It belongs in the restricted column only, because resolution
    lower bounds would hold for primes too, and primality is in P.
11. **Small searches with predicted nulls:**
    - A6: is there a sparse combination of the P(js) and log L(js, χ) supported on {N} ∪ (known integers)?
    - F7: alias cancellation using the primality of the aliases N + jM.
    - S8: check each "weaker primitive" family for invariance under y ↦ y·r² before running anything.
    - W11: estimate the codimension of the square-relation space with no membership access.

## 5. Settled or closed this round

| item | verdict | by |
|---|---|---|
| fixed-shape AKS-style identities (S6's search, F10's search, W9(b), C2(a) at fixed size) | closed in the fixed-shape model, [proved, model] | Thm 1, Cor 1 |
| S6's audit flag on `known.md` §6 (Miller–Rabin separates primes from composites with no zero divisor) | answered: in the fixed-shape model, Ω = 1 is separable from Ω ≥ 2 through the isolated zero, and Ω = k is not separable from Ω = k + 1 for k ≥ 2 | Thm 1 §3 |
| C4's lemma: "signs of algebraic permutation families are Dirichlet characters in p, so the global sign is a congruence function of N" | **[refuted]** for power maps. For prime k ≡ 3 (mod 4), k ≥ 7, the local sign is −χ₋₄(p), which is periodic but not a character, and the global sign μ(N)·(−1/N) is not a function of N mod M for any M: a prime N ≡ 1 (mod 4) and a product N′ = q₁q₂ of primes ≡ 3 (mod 4) with N′ ≡ N (mod M) have opposite signs, and Dirichlet's theorem puts such pairs inside the domain of x ↦ x^k. The source's example: N = 13, 41, 69, 377, all ≡ 13 (mod 28), have signs −, −, +, + at k = 103. C4's probe P8 tested periodicity, which is weaker. k = 3 is a domain artefact: on N whose primes are all ≡ 2 (mod 3), the sign is χ₁₂(N), a genuine character (re-checked on 456 N). | W1; this merge |
| orbit and constituent counting (C15 = A8, F9, C13) | closed as filters: the estimators are heavy-tailed, and orbit counts are ratios of leaky multiplicative quantities | A8 |
| degree-p visibility (C9), N-adic lifting and number rings (C14), Z/N² cross terms (S's screened list) | closed mechanisms: information statements about poly-truncated objects. The exponent-N versions reduce to R2 | C9, C14 |
| residue-class certificates (C10, C11) | closed mechanisms: finding a certificate is order finding, and a semiprime-passing test that confines p and q to poly(n) classes mod s > N^{1/4} factors N (AF3) | C10, C11 |
| Smith normal form of fixed polynomial matrices, or of lattices containing N·Z^k (C8) | adds nothing in those two scopes. Canonical lifts stay open (checklist C9) | C8 |
| root numbers by approximate functional equation (F13, A10, W6) | [sketch, model: AFE methods] a root number that sees every p \| N has conductor ≥ rad(N), so the AFE costs ≳ √rad(N). The information is present (F13) | A10 |

## 6. Pre-reject filter (consolidated)

A proposal that does any of the following is factoring, trial division, or Monte Carlo below resolution.
Screen it out, or say why it escapes.

**It factors N.**
- It evaluates a Salié sum mod N, or a Fourier coefficient containing one, to O(n) bits (F6, S1).
- It evaluates a unit-restricted quadratic Gauss sum Σ_{y ∈ (Z/N)^×} e(y²/N) (S1).
- It evaluates a half-interval Wilson product (Gauss factorial) mod N (S's screened list; F4 found a
  factor for 83% of small semiprimes).
- It evaluates σ_{it}(N), or any Dirichlet polynomial supported on the divisors of N, at a few points:
  Prony recovers the support (A6, S's screened list).
- It computes exact h(D) or R(D) (S3), the trace of T_N (which gives σ(N)), r₄(N) = 8σ(N) for odd N,
  dim S_k(Γ₀(N)) (which contains ψ(N)), φ(N), σ(N) or the arithmetic derivative N′ (A2).
- It computes a real invariant of N = pq that is strictly monotone in p + q and resolvable at relative
  scale above about N^{−1/4} (A2; Coppersmith).
- It can be restricted to primes in a size window: bisection factors N (A3), and this includes partial
  hyperbola counts (F3).
- It is an identity, certificate or test whose passing set depends on p mod r (AF3; C1; C11).
- It exhibits a non-diagonal point of a finite étale scheme over Z/N, which is an idempotent (AF5).

**It is trial division or Mertens in disguise.**
- It truncates a Ramanujan expansion (`work/ramanujan-fourier.md`), or sums e(Nx) over Farey fractions of
  order M (F8).
- It builds a structure that sees p only at truncation degree p (C9).
- It samples representations of N (quaternions of norm N, say) and waits for two to agree mod p: about √p
  samples and p pairwise tests (`work/multiplication-representations.md` E2). *(Added 2026-11-30, PR #51.)*

**It is below sampling resolution.**
- It estimates an average whose informative events have density N^{−1+o(1)} (the project's sampling
  lemma). That includes orbit and cycle counts of computable permutations (F9, C15, A8), Gowers norms of
  (x/N) at known shifts, and Fermat-liar densities.
- It samples a c^ω density of a set that can be sampled but not tested, or tested but not sampled (W4's
  "conservation of hiddenness" [sketch]).
- It averages a statistic whose dependence on the factors is carried by witness events, such as Euclid
  lengths over all residues or ∣Fix(g)∣ over SL₂(ℤ/N): hitting one witness is cheaper than resolving the
  average (`work/multiplication-representations.md` §4.7, §4.10). *(Added 2026-11-30, PR #51.)*

**It falls under a restricted no-go.** These hold only in their models; keep the model attached.
- Fixed-shape identities: Thm 1 [proved, model].
- Identities α^{E(N)} = σ(α) for all α, with E computable: F10 [sketch]; the universally quantified case
  is Miller's argument (Thm 1, Remark 2.3).
- Sparse Fourier on Z_N needs a poly-time function biased mod p: F2 [sketch, model: algebraic, archimedean
  and exponentiation recipes].
- Linear extraction from Dirichlet-series values (A1), tame formulas in log N (W3), sequence-oblivious
  linear aliasing (F7), root numbers by approximate functional equation (A10): [sketches, models as
  stated].
- Generic-ring programs: Theorem G, in-model, which also blocks N mod 3 (checklist C15).
- Reducibility over ℚ of fixed families F(N, x): constant outside a thin set (T1 of
  `work/multiplication-representations.md`) [proved, model; also blocks N mod 3]. *(Added 2026-11-30, PR #51.)*

**It aims at the wrong target.**
- A worst-case approximation of Ω, or of d at perfect powers, is as hard as the exact value (A12).
- A SEMIPRIME test built on ω or μ needs a squarefreeness test beside it (checklist C7).
- A group whose order is a known polynomial in N is unipotent-like (AF4). A "sample, project, count
  collisions" proposal has to name a projection that needs neither |G| nor a square test (C7).

## 7. Corrections this merge records

This merge adds a dated note at each location below, citing the source of the correction.

| file | statement | correction | source |
|---|---|---|---|
| `ideas/rerun-algebraic.md` C4 and its top-5 entry | signs of algebraic permutation families are Dirichlet characters, so the global sign is χ(N) | refuted for power maps (§5) | W1 |
| `SYNTHESIS.md` §6.1 | Korselt-type properties are "not testable with poly(n) bases in general" | testable (co-RP; deterministic under GRH via Bach), but true only on sparse sets | C16 |
| `ideas/round3.md` B5 | N-attached root numbers telescope to congruences | false: the root number of y² = x³ + x² − N carries (−1)^{ω(N)} | F13 |
| `work/classgroup.md` §3.2 | even exact h does not give ω | one discriminant does not; the multiplier family does [empirical]; moot for algorithms | F4 |
| `ideas/analytic.md` Wall A | a summatory function cannot give a pointwise value without the factorization | d(N) = D(N) − D(N − 1); the obstruction is the cost of computing D exactly | F3, S4, A9 |
| `ideas/round8-unanchored.md` §9 | r₂, r₄, r₈ are cheap closed forms | they are divisor sums, and r₄(N) = 8σ(N) for odd N, which factors N | F, Part C |
| `literature/known.md` §6 | any factorization-dependent generic-ring algorithm must produce a zero divisor | over-broad: Miller–Rabin separates primes from composites without one. The hard-core hypothesis has to be stated; Thm 1 gives the correct fixed-shape statement | S6, Thm 1 |
| `work/average-case.md` A2 | can ω ≤ k be certified in SZK? (open) | yes, by Entropy Difference [sketch] | W4 |

`work/real-arith.md` also gets a pointer to W3 and A1 as proposed restricted replacements for Lemma 0.

## 8. Where this ranking departs from the source lists

- The analytic list's #1 and #2 (A12, A1) and the wildcard list's #2–#4 (W3, W4, W2) become write-ups
  (§4, item 6). They are correct or nearly so, and cheap, but they constrain or place problems. None opens
  a route.
- The algebraic list's C3 and C5 drop out of the top 5. C3 is explanatory. C5 is the only setting where ω
  is a characteristic-0 rank, but no global invariant is known that reads flat rank without exhibiting a
  flat.
- The Fourier list's F13 drops out as a separate item. The root number carries the information, but the
  approximate functional equation costs ≳ √rad(N) (A10) and local data need the factors. It survives as
  one of R1's faces of μ.
- The semiprime round's S5 and S7 drop out; S7 becomes one of R1's searches.
- C4 (the algebraic list's #4) is replaced by W1 as R1's anchor, since C4's lemma is false.
- R2 ranks fourth although it is Sera's question; §3.4 says why.
