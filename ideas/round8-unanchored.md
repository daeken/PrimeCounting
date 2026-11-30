# Round 8 — Unanchored idea generation

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Ideas landing in previously mapped clusters is not evidence that the barrier map is complete; that claim is withdrawn.

**Mandate (from PI):** From scratch, propose 10 unusual approaches to computing ω(N)
(distinct prime factors) or Ω(N) (with multiplicity) in poly(log N) time — or to proving
it impossible. Written *before* reading `ideas/`, `work/`, or `SYNTHESIS.md`, deliberately
to avoid groupthink. Novelty cross-check against the team's docs is appended in a second
pass (see the "Cross-check" section at the bottom).

Bias requested: log-N and Fourier viewpoints especially welcome. Bold / weird /
cross-disciplinary encouraged.

Notation: ω(N) = # distinct primes, Ω(N) = # primes with multiplicity. Target is
poly(log N) = polynomial in the bit-length.

---

## The honest starting frame (my own, pre-literature)

Two facts anchor everything and I state them up front so each idea can be judged against them:

- **The 2^ω identity.** For odd N, the number of solutions of x² ≡ 1 (mod N) is exactly
  2^{ω(N)}. So ω is literally `log₂` of a point-count on a variety mod N. *Counting* the
  solutions = ω; *exhibiting* a nontrivial solution = a factor (gcd(x−1,N)). The entire
  problem is whether a count can be had without a witness.
- **The log-N relation.** log N = Σ aᵢ log pᵢ. Ω = Σ aᵢ, ω = # distinct terms. The prime
  logs form an exponentially large dictionary, so any transform that needs to *name* the pᵢ
  is dead on arrival.

Good ideas must either (a) extract a count/parity without a witness, or (b) prove that's
impossible. I'll aim several ideas squarely at each.

---

## 1. Attack the parity bit first (Liouville / Möbius as the 1-bit sub-problem)

**Mechanism.** Don't try to compute ω directly; compute ω mod 2 — i.e. the Liouville/Möbius
sign λ(N) = (−1)^{Ω(N)}, and for squarefree N, μ(N) = (−1)^{ω(N)}. One bit. If we can get
*any* single bit of the count in poly time, we have a foothold the full-count arguments lack.
Then iterate: ω mod 2, ω mod 3 (needs a cube-root-of-unity weighting Σ_{x³≡1}), etc., and
CRT the residues of ω itself (ω ≤ log₂N, so O(log log N) small moduli pin it exactly).

**Why it might work / why it's attractive.** It converts "compute an integer" into "compute a
sequence of cheap bits," each of which is a *global sign* rather than a magnitude — the kind of
object Fourier/analytic tools are actually good at. And it reframes the whole problem: the
smallest unsolved instance is "is Ω(N) even?"

**Obstacle it must beat.** Pointwise λ(N) in poly time is a famous open problem; a poly
algorithm for it would itself be a sensation. The barrier is that λ is "random-looking"
(Sarnak/Chowla-flavored). But note: those are *average/correlation* statements. Pointwise λ
has no known hardness *reduction* — so this is a legitimate, sharp sub-target, not a solved
negative.

**Decisive test.** Is there a reduction `λ ∈ P ⇒ FACTOR ∈ P`? If yes, parity is as hard as
factoring and this route is pinned to the main conjecture. If no reduction exists, parity is a
genuinely softer target worth direct attack.

---

## 2. Count square-roots of unity without finding one (the 2^ω point-count)

**Mechanism.** ω(N) = log₂ #{x mod N : x²=1} (odd N). Seek a poly-time *counting* routine for
this specific variety that provably never outputs a solution. Candidate engine: a p-adic /
character-sum count, #{x:x²=1} = Σ_{x mod N} (1/N)Σ_k e(k(x²−1)/N) = (1/N)Σ_k e(−k/N) G(k,N),
where G(k,N) = Σ_x e(kx²/N) is a quadratic Gauss sum. The Gauss sum has a *closed multiplicative
form* — maybe the count can be assembled from Gauss-sum data that is individually cheap.

**Why it might work.** This is the purest possible instance of "count vs. witness." If any
natural object separates the two, this is where. And it's explicitly Fourier: the count is a
sum of Gauss sums, which are the Fourier transform of the quadratic form.

**Obstacle it must beat.** The Gauss sum G(k,N) itself depends on the Jacobi symbol structure
and (for the full evaluation) effectively on N's factorization; the closed form |G|=√N for
odd N is magnitude-only and ω-blind. The real question: does the *collection* {G(k,N)}_k carry
ω beyond its rank-1 magnitude content? Must beat the "reciprocity/character sums are rank-1"
wall.

---

## 3. Topology of the divisor lattice (ω as a combinatorial dimension)

**Mechanism.** The divisor poset of N is a product of ω chains (lengths a₁,…,a_ω); for
squarefree N it's exactly the Boolean lattice / ω-dimensional hypercube. So ω is a *dimension*:
the number of atoms (minimal nontrivial divisors = the primes), the rank of the top element,
the number of coatoms. Topological/combinatorial invariants of this poset — its Euler
characteristic (= μ(N)), its order complex's Betti numbers, the number of maximal chains
(= the multinomial Ω!/∏aᵢ!) — all encode ω/Ω. Seek an algebraic shortcut that computes one of
these invariants *without enumerating the poset* (which would require factoring).

**Why it might work.** Invariants like Euler characteristic are often computable from a global
operator (a boundary map, a zeta function of the poset) whose *trace/determinant* might have a
closed form in N. The number of maximal chains Ω!/∏aᵢ! is a clean target: if we knew it and Ω,
we'd nearly have the aᵢ pattern.

**Obstacle it must beat.** Building the boundary operator presupposes knowing the atoms (the
primes). The whole trick must be a determinant/trace formula over Z/N that reproduces the
invariant without the explicit poset. Must beat the generic-ring blindness (operators built
only from N's residue data are CRT-uniform).

---

## 4. Integer relations among logarithms via lattice reduction (count = # nonzero coords)

**Mechanism.** Form the vector (log N, log 2, log 3, log 5, …, log p_k) and run LLL/PSLQ to
find the integer relation log N − Σ aᵢ log pᵢ = 0. Ω = Σaᵢ over the recovered relation, ω = #
nonzero aᵢ. More ambitiously: we don't need the relation, only its *support size* — maybe the
*shape* of the reduced lattice basis (successive minima, orthogonality defect) encodes how many
primes participate, without recovering which.

**Why it might work.** LLL is the one textbook poly-time primitive that provably escapes the
generic-ring model (it reads real magnitudes nonlinearly). Sera's log-N interest lands exactly
here. If any "count without names" exists classically, a lattice invariant is a prime suspect.

**Obstacle it must beat.** The prime dictionary is exponentially long, so you can only include
small primes — recovering the *smooth* part only. For the hard core (two large primes) the
relevant log p are not in any poly-size basis. The lattice shape would have to encode "two large
unknown primes participate" purely from log N, which is a single real number = magnitude. Must
beat the "log N is just magnitude, ω≠F(log N)" wall. (I suspect the team has tried lattice
shape; flagging for cross-check.)

---

## 5. The shape of the multiplicative group from order-statistics (classical Shor shadow)

**Mechanism.** (Z/N)* ≅ ∏ cyclic groups; the number of invariant factors and the 2-rank are
rigid functions of ω. Shor extracts a period; but maybe a *coarser* invariant — the number of
distinct 2-adic valuations among orders of random elements, or the multiplicity structure of
the order distribution — equals ω and is samplable without the full period. Concretely: sample
random a, you can't compute ord(a) classically, but you *can* test a^m=1 for chosen m; binary
properties like "is there an element of order exactly 2^j" probe the 2-part of the group =
2-rank = ω data.

**Why it might work.** It targets the structural invariant (rank) directly rather than the
factorization, and rank is exactly ω via the 2^ω identity. "Is there an element of order 2^j?"
is a decision that might be answerable by a character sum.

**Obstacle it must beat.** Testing a^m=1 is cheap, but determining the *multiplicity* of a
given order without the group structure seems to reduce to the same point-counts as idea 2.
Must beat generic-ring blindness again — and probably collapses into idea 2's wall.

---

## 6. Ramanujan–Fourier expansion of ω (Fourier *on the integers themselves*)

**Mechanism.** Many arithmetic functions have Ramanujan expansions f(n) = Σ_q c_f(q) c_q(n),
where c_q(n) = Σ_{(a,q)=1} e(an/q) is the Ramanujan sum — and c_q(n) is *cheap to evaluate at a
single n* (it's μ and gcd data: c_q(n) = μ(q/gcd(q,n))·φ(q)/φ(q/gcd(q,n))). ω has such an
expansion. If it (or a smoothed/truncated version) converges fast enough that O(poly(log N))
terms give ω(N) exactly (ω is an integer, so we only need error < 1/2), we win.

**Why it might work.** This is genuinely "Fourier analysis of the integers" — Sera's stated
interest — and each basis function is individually computable in poly time at a single N. The
only question is the *number of terms*.

**Obstacle it must beat.** c_q(n) needs gcd(q,n), and for the expansion to see a large prime p|N
you need a term with q a multiple of p — i.e. q as large as p. So the truncation length is
governed by the largest prime, exponential in general. Must beat the "you can't name the primes"
wall. The interesting sub-question: is there a *re-summation* (a clever reordering/kernel) that
achieves exact ω with poly-many *aggregated* terms? That's the only escape and it's where effort
should go.

---

## 7. Eigenvalue multiplicities of a circulant / Cayley graph on Z/N (Fourier = DFT spectrum)

**Mechanism.** Circulant matrices on Z/N have eigenvalues that are exactly the DFT of their
first row — so "spectrum of a Z/N circulant" *is* Fourier analysis. Build a natural graph on
Z/N (e.g. the "coprimality graph" x~y iff gcd(x−y,N)=1, or the unitary Cayley graph) whose
spectrum has multiplicities governed by CRT, hence by ω. The unitary Cayley graph of Z/N has
eigenvalues given by Ramanujan sums c_{N/d}(k) and its *number of distinct eigenvalues* /
spectral multiplicities are multiplicative functions tied to ω. Seek an invariant (e.g. number
of distinct eigenvalues, or the multiplicity of eigenvalue 0) computable without diagonalizing.

**Why it might work.** Spectral invariants (trace of powers = closed walks, computable as
A^k entries which for circulants are convolutions) are sometimes available without the full
spectrum, via generating functions in N. Connects graph theory + Fourier + CRT.

**Obstacle it must beat.** Traces tr(A^k) are themselves multiplicative functions of N that
reduce to the same per-prime data; extracting "number of distinct eigenvalues" (an ω-sensitive
count) from traces needs resolving multiplicities, which is Newton's-identities-expensive and
again presupposes the factorization. Must beat generic/analytic blindness. But the "number of
distinct eigenvalues" framing is unusual enough to merit a direct numerical probe.

---

## 8. Trace/determinant representation of the divisor Dirichlet polynomial (physics partition fn)

**Mechanism.** Define the finite Dirichlet polynomial Z_N(s) = Σ_{d|N} d^{-s} = ∏_{pᵃ‖N}
(1−p^{-(a+1)s})/(1−p^{-s}). Then Ω, ω appear in log-derivatives and pole/zero counts of Z_N(s)
as a function of s: e.g. the number of factors (= ω) is the number of "resonances." Think of it
as a partition function Z(β) with Ω particles. The move: find a *matrix* M(N) of poly(log N) size
whose characteristic polynomial / spectral zeta equals Z_N(s), so that ω = (number of distinct
"energy levels") is read from M without the product form. Statistical-mechanics flavor: ω = number
of non-interacting modes.

**Why it might work.** If such a small matrix exists, its invariants (rank, number of distinct
eigenvalues, trace of resolvent) give ω/Ω by linear algebra in poly time. Determinantal/trace
formulas sometimes exist where product formulas are expensive.

**Obstacle it must beat.** The product form ∏_{pᵃ‖N} is the factorization; building M(N) that
reproduces it without the primes is exactly the open miracle. Any honest construction of M from N's
residues will be CRT-uniform (ω-blind). Must beat generic-ring blindness. Probably collapses, but
the "spectral zeta of a small matrix" target is concrete enough to attempt an explicit
construction and watch it fail (instructive).

---

## 9. Fast multiplicative-form coefficients (Hecke / modular) read backwards

> **Correction 2026-11-30** ([`rerun-fourier.md`](rerun-fourier.md) Part C; [`rerun-merged.md`](rerun-merged.md) §7). r₂, r₄ and r₈ are divisor sums, not cheap closed forms: r₄(N) = 8σ(N) for odd N, and computing σ(N) factors N.

**Mechanism.** Hecke eigenvalue a_N of a modular form is multiplicative: a_N = ∏ a_{pᵃ}, and the
number of Euler factors is ω. For some forms, a_N is computable quickly (point-counts on CM
curves, class numbers, θ-series coefficients like r_k(N) = # representations as k squares). r_2(N)
= 4Σ_{d|N} χ₄(d), r_4, r_8 are *cheap closed forms* that count representations and whose values
encode the splitting type of each prime. The move: pick a family of cheap multiplicative functions
f₁,…,f_m (various r_k, σ_s, Jacobi-twisted sums) and *jointly invert* them to read off ω via the
multiplicative structure, treating {f_i(N)} as measurements of a sparse "factor spectrum."

**Why it might work.** It's a *compressed-sensing* framing: ω is the sparsity (number of nonzero
components) of N's factor spectrum, and cheap multiplicative functions are linear-ish measurements.
Sparse recovery might estimate the *count* (sparsity) even when recovering the support (factors) is
hard — count-without-witness again, but via many cheap oracles instead of one.

**Obstacle it must beat.** Each f_i(N) is itself multiplicative = a product over the same unknown
primes, so the "measurements" are not linear in the factor-indicator and don't separate count from
identity in any obvious basis. Must beat the "every cheap multiplicative measurement is
prime-symmetric / rank-collapses" wall. The open crack: is there a *non-multiplicative* cheap f
whose value scales ~ c·ω (additive in the primes) rather than ∏ (multiplicative)? That additive-
not-multiplicative functional is the real prize. (Strongly suspect the team has circled this;
flag for cross-check.)

---

## 10. Impossibility via a bare-count-to-factor reduction — or a barrier proving none exists

**Mechanism (two-sided).** (a) *Reduction attempt:* show an ω-oracle (or Ω-oracle) implies
factoring, by querying ω on algebraically perturbed inputs — ω(N), ω(N·m) for chosen m, ω(N²),
ω(Nk±1) — and using the responses to binary-search a factor or detect when a query "merges" two
of N's primes with a planted one. If this works, ω∈P ⇒ FACTOR∈P and the conjecture inherits
factoring's status. (b) *Barrier attempt:* prove no such reduction exists and no cheap formula
exists, by showing every poly algorithm over Z/N that doesn't produce a factor is CRT-uniform
across N's primes (hence blind to ω) — a "split-or-blind" dichotomy. Formalize the model (ring
ops + residues + reciprocity + real log) and show each primitive is prime-symmetric.

**Why it might work.** This is the load-bearing question: is a *bare count* of prime factors
genuinely easier than factoring? Known factoring-enabling oracles (φ, σ, λ, order,
point-counts) all reveal *multiplicative structure*; a bare count may not. If no reduction
exists, "ω∈P" is not absurd and worth the whole program; if a reduction exists, the program is
pinned to factoring.

**Obstacle it must beat.** The reduction direction must find a query pattern that breaks
prime-symmetry (every symmetric combination of ω-values is itself ω-blind to *which* prime). The
barrier direction must handle *adaptive, N-dependent* moduli — the one case where CRT-uniformity
isn't obvious. (I expect the team has built exactly this barrier; this idea is really "where is
the single remaining gap in it, and can the reduction direction exploit that gap?")

---

## Bonus / weird (half-ideas, lower confidence)

- **ω as an automatic/regular sequence?** If ω(N) were k-automatic (computable by a finite
  automaton reading base-k digits of N), it'd be poly. It provably is *not* k-automatic
  (too much growth/irregularity) — which is itself a clean *lower-bound* flavor worth stating as
  a barrier: ω is not a finite-state function of the digits. Sharpen: what digit-complexity class
  *does* ω live in, and does membership in it force poly-time out?
- **Non-standard numeration (primorial base).** Write N in primorial base (digits against
  2,6,30,210,…). Does ω show as a digit pattern? Almost certainly collapses to congruence data
  (N mod primorial = low digits), but the primorial base is natively factor-aware so worth a
  5-minute look.
- **Detect-divisibility-by-Fourier, stated as the clean obstacle.** [p|N] = (1/p)Σ_{j<p}
  e(jN/p) is an *exact, cheap* divisibility test per prime p — so ω = Σ_p [p|N] is an exact
  Fourier formula. The *only* reason it's not poly is you must range p over all primes ≤ N. This
  crisply localizes the entire difficulty: **the Fourier detector is free; the enumeration is
  the whole problem.** Any Fourier approach must smuggle in "which frequencies to test" — state
  this as the governing constraint on all Fourier ideas (2, 6, 7).

---

---

# Cross-check against SYNTHESIS.md and literature/triage.md (pass 2)

Read `SYNTHESIS.md` and `literature/triage.md` only after writing the above. This is a
mature project with a near-complete barrier map (the "split-or-blind" dichotomy, the
two-tier model 𝒪, the three-hatch characterization, and the conditional "bare ω-oracle
⇏ FACTOR" theorem). As expected for round 8, **most of what I generated independently is
already on the map** — which is itself a useful convergence signal. Honest verdicts below.
Barrier names: **TG** = Theorem G / generic-ring blindness (SYNTHESIS §3.1); **SB** =
split-or-blind (§3); **H4** = the open "hatch-4" question (§5, §6.3); **GRH/OCC** = the
analytic/adaptive gaps in §4.3/§6.

| # | Idea | Verdict | Where it's covered / barrier to beat |
|---|---|---|---|
| 1 | Parity bit (Liouville/Möbius) first | **COVERED** | triage analytic 7 / algebraic D1 / fourier 10; SYNTHESIS §2 (Green AC⁰, Sarnak/Chowla). My sharpening "is λ∈P ⇒ FACTOR?" is exactly triage §3.4's noted open arrow (μ/λ-parity ⇒ FACTOR is *open*, same gap as the count oracle). Not new. |
| 2 | Count √1 without a witness (Gauss sums) | **COVERED** | triage cluster 1 / algebraic A2; SYNTHESIS §3.2 "2^ω/√1-count" — bare count is Nᵒ⁽¹⁾, sampling no-go **[proved]**; Gauss-sum assembly = fourier 1/analytic 6, divisor-sum collapse. |
| 3 | **Divisor-lattice combinatorial topology** | **NEW AVATAR → collapses (I give the argument)** | Not in corpus as poset-homology. But every invariant of the divisor poset is one of: #atoms = ω (= the thing we can't compute; atoms = primes), Euler char = μ(N) = parity (covered, idea 1), or #maximal-chains = Ω!/∏aᵢ! (needs the full exponent shape = factorization). No operator on ℤ/N reproduces the poset without naming the primes ⇒ **TG**. Clean collapse; worth recording as a closed avatar, not worth a worker. |
| 4 | LLL on log N / lattice shape | **COVERED (recently, hard)** | triage analytic 2 / algebraic B1 (smooth-part only); **and round-7 C1 lattice-shape was tested and collapsed, PR #31** (held-out AUC 0.50–0.54, 0 factor-producing runs). Fully closed, both scalar-relation and basis-shape variants. |
| 5 | Multiplicative-group shape from order-stats | **COVERED** | triage fourier 7 (declassicalized Shor) / algebraic A3 (informative order sample = Miller–Rabin witness = factor). Collapses into idea 2's wall. |
| 6 | Ramanujan–Fourier expansion of ω | **COVERED (proved closed)** | SYNTHESIS §3.2 — exact expansion ω(N)=Σ_p (1/p)(1+c_p(N)) is supported *exactly on primes*; any truncation = trial division **[proved]**. My "re-summation kernel" escape is the thing that proof rules out. (Heavy-autocorrelation variant fourier 12 was the last PARTIAL here; the ramanujan-fourier note closed it.) |
| 7 | Circulant/Cayley-graph eigenvalue multiplicities | **COVERED** | triage fourier 3 (unitary Cayley graph, moment-2 = φ) / fourier 14. Spectrum = divisor structure = φ/factoring. |
| 8 | **Spectral-zeta small matrix for Z_N(s)** | **NEW AVATAR → collapses (I give the argument)** | A concrete instance of the rank program (analytic 10), not yet written. But a poly-size M(N) with char-poly = ∏(1−p⁻⁽ᵃ⁺¹⁾ˢ)/(1−p⁻ˢ) would have **eigenvalues = the primes** (to the −s); building M = knowing the primes = factoring, or building M from N's residues ⇒ CRT-blind ⇒ **TG**. (Distinct from the already-killed Igusa/local-zeta, round-7 C9.) Clean collapse; record, don't staff. |
| 9 | Many cheap multiplicative fns as compressed sensing | **COVERED; sub-question = the live frontier** | triage fourier 11 + `compressed-sensing.md` (sparsity prior fails, 3-way obstruction). My sharpened sub-question — *is there a cheap **non-multiplicative** functional scaling ~ c·ω (additive in the primes), not ∏?* — is **exactly the open H4 crack** (`semiprime-aks.md` §6; the "c·ω not cᵒᵐᵉᵍᵃ" target). Independent rediscovery of the frontier, not a new answer. |
| 10 | Bare-count⇏factor reduction / SB barrier | **COVERED (headline result)** | This *is* SYNTHESIS §3 + §4.3. My polynomial-query reduction attempt is killed by the §4.3 coprimality dichotomy (every polynomial query collapses to one wall). The part that stays open — **general (non-polynomial) integer-query adversaries** — my idea did *not* reach, so no new traction there. |
| B‑i | **ω in the automatic / k-regular sequence hierarchy** | **GENUINELY NEW FRAMING (modest; diagnostic)** | Not in the corpus. The project's complexity-placement instruments are the Boolean/Walsh spectrum and Green's AC⁰ bound (SYNTHESIS §2, §6.3). The **finite-state** model — is ω(N) a k-regular sequence (Allouche–Shallit) in base-k digits of N? — is a *different* lower-bound model. Caveat: the trivial reading (ω unbounded ⇒ not k-*automatic*) is vacuous; the content is k-*regularity* (unbounded is allowed) and whether a finite-state lower bound is sharper or independent of AC⁰. A diagnostic, **not** an algorithm. The one direction here with no prior art in-project. |
| B‑ii | Primorial-base digits | **COVERED** | Low digits = N mod primorial = congruence (RED hatch); round-7 C5 (digit/carry stats) killed on sight. |
| B‑iii | "Fourier divisibility detector is free; enumeration is the whole problem" | **COVERED (clean restatement of a proved wall)** | = the ramanujan-fourier support-on-primes result stated as the governing constraint on all Fourier ideas. Pedagogically useful, not new. |

## What this round actually contributes

Nothing here breaches the barrier — and that's the honest finding for a round-8 unanchored
pass: **an outsider, reasoning from scratch, lands on the same ~10 clusters the project has
already mapped, which independently validates the map's completeness.** Concretely:

1. **Two new *avatars* that I can close on inspection** (ideas 3 and 8: divisor-lattice
   topology, spectral-zeta small matrix). Both reduce to Theorem G by a one-line argument
   given above — eigenvalues/atoms *are* the primes. Worth one sentence each in
   `known.md`'s closed-avatar list so a future round doesn't re-propose them; **not** worth
   a worker.

2. **One genuinely new framing** (B-i: ω in the **automatic / k-regular sequence**
   hierarchy). It's a *diagnostic*, not an algorithm, and its trivial form is vacuous — but
   the k-regularity question (and whether a finite-state transducer lower bound for ω/λ is
   sharper or orthogonal to Green's AC⁰ bound) is a complexity-placement instrument the
   project hasn't used. Low-cost to investigate; upside is a clean lower-bound lemma, not P.

3. **Two independent confirmations of the live frontier** from fresh angles: idea 9's
   "non-multiplicative, additive-in-primes, c·ω-scaling functional" re-derives the open H4
   crack (`semiprime-aks.md` §6) from a compressed-sensing direction; idea 1's "λ∈P ⇒
   FACTOR?" re-derives the open parity arrow (triage §3.4). Neither is new, but converging
   on the same two open arrows from unrelated starting points is a weak signal they're the
   right targets.

**Bottom line:** the frontier named by the existing docs is unmoved and, on this evidence,
correctly located. The single not-previously-tried thread worth a cheap look is **B-i**
(finite-state / k-regular placement of ω); everything else is a new label on a closed door.
