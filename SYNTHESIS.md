# Counting the prime factors of N: a synthesis

*Audited 2026-11-30. This version replaces the synthesis at `e75ea97`.*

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

## Executive summary

**The question.** Can Ω(N) (prime factors with multiplicity) or ω(N) (distinct prime
factors) be computed in time polynomial in n = log₂N? Sera conjectures yes. The sharpest
first case is the decision problem **SEMIPRIME: is Ω(N) = 2?**, open as far as the project
knows, and now the project's focus together with k-almost-primality.

**Where it stands.** No algorithm has been found and no impossibility has been proved. The
project has **not** established a nearly complete barrier map, a counting-versus-factoring
separation, or a unique remaining route to the conjecture. It has produced:

- experiments with honest controls, including the discovery that a theta-function "signal"
  was a size leak (AUC 0.78 → 0.51 once size is controlled), and null results for the
  specific features, sizes and classifiers tested (§3.3);
- a few correct elementary facts: gcd(f(N), N) = gcd(f(0), N); coprime bases; a large-factor
  counting bound; the arithmetic-derivative leak (pq)′ = p + q; the downward reduction
  between almost-primality tests (§3.1);
- restricted-model results that are correct inside their models: generic ring, uniform-prime
  CRT model, fixed character families, finite automata (prior art: Coons 2010) (§3.2).

**The central error** was treating information *present* in an encoding as if that settled
whether it can be *efficiently extracted*. O(n) bits of log N recover N; a single residue
modulo 2^{n−1} recovers N; residues at about 0.7n small primes recover N. Arguments that
called such data "blind to ω" were false, and arguments that conditioned on such data were
vacuous. A second recurring error was treating matching distributions (a Gaussian limit,
equal means) as if they gave an indistinguishable simulation (§4).

**What next.** Work the SEMIPRIME and k-almost-primality decision problems directly,
including the search for an AKS-style identity (§6.1); pursue the reopened constructive
directions with the efficiency question stated correctly (§6.2–6.5); and, if the oracle line
continues, specify one narrow model completely and prove one scoped theorem in it (§5).

---

## 0. Labels

**[proved]** complete proof at the stated level. **[proved, model M]** a theorem inside
model M only; it must keep that label wherever it is used. **[empirical]** numerical
evidence within the tested features, sizes, distributions and classifiers. **[known]**
prior art. **[sketch]** an unreviewed argument. **[withdrawn]** false as stated, or not
established by its proof. **[open]**. A claim downstream of a withdrawn or gapped lemma is
itself withdrawn until repaired.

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
  **[proved, elementary; prior art not yet checked]**
- **Relation to factoring.** FACTOR ∈ P implies all of ω, Ω, μ, λ, SEMIPRIME, squarefreeness
  in P. In the other direction φ(N) and σ(N) are factoring-equivalent (Miller 1976;
  Bach–Miller–Shallit 1986). For ω, Ω, d(N), SEMIPRIME, squarefreeness and quadratic
  residuosity, **no reduction from factoring is known**; quadratic residuosity reduces *to*
  factoring, and the converse is open. **[known]** (The previous synthesis called d(N)
  factoring-equivalent; no such result is known.)
- **Complexity placement.** The factorization certifies either answer, so SEMIPRIME and each
  T_k are in NP ∩ coNP, and in BQP by Shor. **[known]**

---

## 2. The known landscape

- **In P:** gcd, modular exponentiation, the Jacobi symbol (reciprocity), AKS primality,
  perfect-power detection (Bernstein), hence prime-power detection. Polynomial squarefree
  factorization over 𝔽_q is easy via gcd(f, f′); its integer analogue is exactly what is not
  known. **[known]**
- **Not known in P:** integer squarefreeness (best unconditional N^{1/6+o(1)},
  Booker–Hiary–Keating 2015), ω, Ω, μ, λ, d, SEMIPRIME, quadratic residuosity mod composite
  N, deciding whether N is a sum of two squares. **[known]**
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
| pass-rate dichotomy (`semiprime-aks.md`) | multiplicative pass-rate tests | open gap at t = 2; QR is not known factoring-hard |
| no multiplicative random self-reduction (`average-case.md`) | the multiplicative family | — |
| ω, Ω not k-regular (`additive-functional.md` §4) | finite automata | prior art: Coons 2010 |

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

---

## 4. What was withdrawn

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
| bare ω-oracle ⇏ FACTOR (the headline) | old §4.3, §7 | rests on the rows above; and even repaired it is oracle elimination, not a separation (C17) |
| "barrier map complete"; "every known classical primitive accounted for" | old §4.4, §7 | the classification theorems behind it fail; an unanchored generator landing in mapped clusters is not a completeness proof |

The previous referee rounds caught several smaller problems but missed the central
information-versus-computation error. The checklist exists so that this class of error is
tested mechanically.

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

---

## 6. Live directions

These are open. Reopening a direction restores uncertainty that the withdrawn proofs had not
resolved; it is not evidence that the direction will work.

### 6.1 SEMIPRIME and k-almost-primality (current focus)

The decision problem asks for one bit, not the primes and not the count. Primality was the
analogous open problem until AKS (2002), whose engine is a polynomial identity:
(X + a)^N ≡ X^N + a in (ℤ/N)[X]/(X^r − 1) for few a and small r characterizes prime powers.
The question is whether some identity, in this ring or another structure built from N,
characterizes Ω(N) = 2.

What a candidate has to handle, from §1 and the checklist:

- It must separate balanced pq from products of three or more large primes, and so in effect
  certify "no prime factor below N^{1/3}" without finding one.
- For N = pq, (ℤ/N)[X]/(f) splits as 𝔽_p[X]/(f) × 𝔽_q[X]/(f); AKS uses that p acts as
  Frobenius in the first factor. For a semiprime, (X + a)^N = (X^p + a)^q in the 𝔽_p factor,
  which is not an identity the algorithm can check without p. A semiprime identity has to
  exploit something else.
- Universally quantified congruences can interact with Ω: by Korselt, a composite N with
  N ∣ a^N − a for all a has at least three prime factors (C14). Such properties are not
  testable with poly(n) bases in general, but they show the space is not "prime-symmetric
  only".
- Counting-type tests whose pass rate is exponentially small (Fermat-liar densities, square
  roots of 1) are unsamplable; `semiprime-aks.md` measured about 2^{−56} versus 2^{−53} at its
  size.

First concrete steps: (a) a literature map of semiprimality and almost-primality testing,
including Frobenius/Lucas pseudoprime theory restricted to two prime factors and the
N^{1/3} reformulation; (b) an exhaustive small-N search over structured identity families,
reporting exact truth patterns against Ω up to a stated bound with no exceptions, before any
theory.

### 6.2 Logarithmic, analytic and Fourier

O(n) bits of log N determine N, so the question is computational: is there an analytic
functional of N, evaluable to poly(n) precision in poly(n) time, from which Ω, ω or one
SEMIPRIME bit can be read efficiently? Known obstacles remain (Perron inversion cost, Möbius
pseudorandomness against AC⁰, the scoped empirical nulls), but none is an impossibility
result. One concrete link: r₂(N) = 4·Σ_{d∣N} χ₋₄(d) is the N-th Fourier coefficient of θ(z)²,
and for semiprimes N ≡ 1 (mod 4) it decides whether p ≡ q ≡ 1 (mod 4) (§6.4). Which
modular-form coefficients at a single composite N are computable without factoring is a
well-posed question.

### 6.3 Residues and congruences

Residues at enough moduli determine N, so residue data cannot be dismissed as blind; ideas
built on residues have to be judged on whether they extract ω efficiently.

### 6.4 Additive and congruence-weighted counts

F_g(N) = Σ_{p∣N} g(p) for g depending on p mod M defines a family of intermediate problems.
For g = 1[p ≡ 1 mod 4] and N = pq ≡ 1 (mod 4) with p ≠ q, F_g ∈ {0, 2} decides whether N is
a sum of two squares. Where these problems sit relative to ω, to SEMIPRIME and to factoring is
open in this project and worth a literature check (e.g. Rabin–Shallit on sums of squares).

### 6.5 Representatives and lifts

Integer invariants of canonically lifted matrices over ℤ/N (determinants, Smith and Hermite
forms, reduced bases) are not ruled out. The nulls in `integer-rank.md` and
`lattice-hatch4.md` are data for the features and sizes they tested.

---

## 7. Proposed next round

1. **SEMIPRIME identity search** (§6.1): literature map, then an exhaustive small-N search
   with exact verification. Deliverable: truth tables and any exact separators found, with
   the bound to which they were checked.
2. **One narrow oracle model, one theorem** (§5): either prove the guessing-plus-concentration
   elimination with explicit parameters, or show where it fails. Acceptance: a reviewer runs
   the checklist, especially C5, C6, C11, C12 and C17.
3. **Intermediate problems** (§6.4): place r₂(N), sum-of-two-squares decision and
   congruence-weighted counts relative to ω, SEMIPRIME and factoring, with citations.
4. **One analytic or lift-based probe with a correct question** (§6.2, §6.5): a functional
   computable in poly(n) time, tested with the size and residue controls of §3.3, and stated
   as evidence about that functional only.

Assignments should name a concrete question, not "the sole remaining gap", and reviewers
should be independent of the workers whose claims they check.

---

*Sources: `literature/known.md`, `literature/triage.md`, every note in `work/` (each now
carries an audit banner where its claims changed), `ideas/`, `work/referee-report.md`
(superseded where it conflicts with the audit), the external review of 2026-11-30, and
[`audit/AUDIT-2026-11-30.md`](audit/AUDIT-2026-11-30.md).*

*On GRH: the previous synthesis recorded an announced proof of GRH for Dirichlet
L-functions (L. Alpöge with Anthropic's Claude, November 2026). This audit does not evaluate
that claim. Nothing above depends on it, because the project's uses of GRH were outside the
range where GRH error terms control the main terms (C6).*
