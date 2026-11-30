# Rerun ideation, complexity lens: SEMIPRIME and almost-primality

> **Referee 2026-11-30b** ([referee report](../audit/referee-2026-11-30b.md) §4). K1a's identity, K1c, K2, K3's kernel sizes and K6 stand (checked). **"ω ≤ QR" is withdrawn as stated:** the algorithms of K1a and K1b decide [ω ≤ k] with 2^{O(k)}·poly(n) queries, and reading ω itself takes about 2^ω samples, superpolynomial when ω ≫ log n. For SEMIPRIME nothing changes: [ω = 2] takes O(1) queries, and SEMIPRIME ≤ QR + SQUAREFREE stands. **K1d is vacuous as worded:** every N with gcd(N, φ(N)) = 1 is squarefree. What it proves is that NR decides membership in that slice (given Bach), a one-sided squarefreeness certificate that misses pq with q ∣ p − 1. SEMIPRIME ∈ SZK remains a sketch with likely prior art.

*Idea generator, 2026-11-30. Lens: complexity theory (derandomization, SZK and interactive proofs,
proof complexity and feasible interpolation, algebraic circuits and identity testing,
quantum-to-classical dequantization). Part A was written before reading `ideas/`, `SYNTHESIS.md`
or the checklist. Parts B–E were written after. Script: `ideas/rerun-complexity/checks.py`
(standard library, about 25 s, 11/11 checks pass; output in `checks.out`). Labels follow
`REVIEW_CHECKLIST.md`. Every reduction below is an upper bound (a placement), not a separation
(checklist A.6).*

## Summary

- **Most of the lens was already used.** Seven of my twelve blind candidates are already in the
  repo, four more extend something that is, and one (bounded-arithmetic witnessing) is new. The
  main sources are W2 (deterministic Õ(N^{1/6}) counting), W4 (ω ≤ k in SZK, factor-hiding
  certificates, density), W8 (feasible interpolation), W9 (characteristic mismatch), W11
  (square-relation space), and `rerun-algebraic.md` C10 (BLS and ECPP certificates for Ω ≤ 2) and
  C12 (Fermat-liar squares). The dequantization angle was triaged out in W's short notes and in
  `rerun-fourier.md` F2. Part B gives the map.
- **New or extended (Part C):**
  - **K1, reduction map.** ω ≤ QR exactly, with randomized density 2^{1−ω}, and deterministically
    given GRH for Dirichlet L-functions modulo N (Bach's bound, a single modulus, so in range;
    unconditionally if the announced proof of that GRH stands).
    QR is **blind to multiplicity**: (Jacobi(a), QR(a)) has the same joint law on pq and p²q. So
    SEMIPRIME ≤ QR + SQUAREFREE, and the sharp open arrow is **SQUAREFREE ≤ QR?** SQUAREFREE
    reduces to N-th-power residuosity on the slice gcd(N, φ(N)) = 1, which holds for all but 19 of
    13,612 rough squarefree composites in (1.5·10⁵, 10⁶). Ω and ω reduce to d(N) through d(N^k). SEMIPRIME
    reduces to λ(N) plus Pollard–Strassen up to N^{1/4}, in Õ(N^{1/8}).
  - **K2, torus liar lemma [proved, elementary].** For N = pq and the norm-1 torus of (ℤ/N)[√D],
    the elements killed by N − (D/N) form C_h × C_h with h = gcd(p − (D/p), q − (D/q)). So a
    torus Korselt test accepts a semiprime only when p − (D/p) = q − (D/q), which forces
    |p − q| = 2 and makes N + 1 a perfect square. It never accepts p²q. **For composite N,
    "torus Korselt and N + 1 not a square" certifies Ω ≥ 3.** This explains the twin-prime
    counterexample of `rerun-algebraic.md` C16 and repairs it. Census below 10⁶ in Part D.
    *Overlap:* `work/growing-identity.md` (PR #52, merged while this note was in review) proves the
    twin-prime characterization independently as Prop K and censuses it to 10¹², and its Thm B′
    shows that every such pass hands over the factors. What K2 adds is the liar group, hence the
    pass rate, at every pq.
  - **K3, SEMIPRIME ∈ SZK directly [sketch].** |ker(x ↦ x^N)| is N·G on (ℤ/N²)^× and (N/rad N)·G on
    (ℤ/N)^×. One Entropy Difference instance with gap ω(N) + log₂(N/rad N) gives 2 on squarefree pq
    and at least 3 on every other composite that is not a prime power. Extends W4 from ω to Ω = 2.
  - **K4, the identity-testing dictionary.** SEMIPRIME ≤ PIT over ℤ/N would put it in coRP, and in
    P under the Impagliazzo–Wigderson hypothesis. AKS's growing r derandomizes a *fixed-shape formal*
    identity. Sketch: fixed-shape formal identities with affine exponents have local verdicts that
    are p-automatic in the cofactor (Lucas). So "growing shape" (R2) should mean circuits whose size
    grows with n, not evaluation rings that grow.
  - **K5, bounded-arithmetic calibration.** A correctness proof that asserts factors exist,
    formalized in S¹₂, would factor semiprimes through 2N. The same holds for AKS, so this fails the
    trivial-function test (C15) and is not a barrier. It does say what a proof has to look like:
    relative ("given a split, the test rejects"), as AKS's proof is.
  - **K6, a rule for negative claims [proved, elementary].** An unconditional "X is blind to Ω"
    theorem for an encoding X that is poly-time invertible implies SEMIPRIME ∉ P and so P ≠ NP.
    Negative results can only be restricted, conditional, or about lossy encodings. This is
    checklist A.2 stated as a theorem; I propose adding it to the checklist.
- **Next steps.** (1) Attack the open arrow SQUAREFREE ≤ QR with adaptive QR queries plus ring
  operations on pq versus p²q. (2) Turn K4's automaticity lemma into a formal-ring version of
  `semiprime-identity.md` Thm 1, using a prime number theorem for automatic sequences; PR #52's
  model ladder does not reach this case. (3) The census of Korselt-type families that SYNTHESIS
  §6.1(b) asked for is done in PR #52; K2's liar-group count could be extended to Φ_k-tori.

---

## Part A. Candidates (written before reading the repo)

Saved at 13:45 UTC, before opening `ideas/` or `SYNTHESIS.md`. Condensed here; the verdicts after
reading are in Part B.

| # | candidate | blind draft claim | draft rank |
|---|---|---|---|
| X1 | residuosity ladder | ω ∈ BPP^QR by the density 2^{1−ω} among Jacobi-(+1) units; deterministic via Bach; QR blind to multiplicity, so SEMIPRIME ≤ QR + SQF | 2 |
| X2 | SEMIPRIME ≤ PIT over ℤ/N | Agrawal–Biswas identity testing works over composite moduli, so a reduction gives coRP; AKS is the derandomized prime case; the local verdict at p sees the cofactor m only through Frobenius ∘ [m]; fixed modulus gives periodic verdict sets | 1 |
| X3 | witnessing barrier on proofs | if a weak theory proves "rejected ⇒ a 3-split exists", witnessing factors 2pq | 3 |
| X4 | fine-grained gap | SEMIPRIME in deterministic Õ(N^{1/6}) against Harvey's Õ(N^{1/5}) for factoring; λ-oracle gives Õ(N^{1/8}) | 4 |
| X5 | asymmetric certificates | BLS N − 1 with F ≥ N^{1/3}, and an elliptic point of prime order q > (N^{1/6}+1)², certify Ω ≤ 2 without factors; the Ω ≥ 3 side has no factor-free certificate | 5 |
| X6 | proof-system calibration | bounded-degree SOS/PC fail on PRIMES; only IPS is calibrated (AKS is an IPS-style identity); feasible interpolation turns short uniform proofs of UF_{2,3} into circuits | 6 |
| X7 | SZK placement | squarefreeness via kernels of x ↦ x^N on (ℤ/N²)^× and (ℤ/N)^×; SEMIPRIME ∈ SZK | 7 |
| X8 | liar-group symmetry | Fermat liars of pq form C_g × C_g, g = gcd(p−1, q−1); same for torus liars with h = gcd(p − ε_p, q − ε_q) | 8 |
| X9 | dequantization audit | DQC1 traces are fixed-point fractions gcd(a^k − 1, N)/N or Gauss sums over N, exponentially small; every quantum route is order finding or QR | 9 |
| X10 | calibration against beliefs | SEMIPRIME ∈ P would make ZK proofs of "N is a product of two primes" unnecessary | 10 |
| X11 | gap versions | Ω = 2 versus Ω ≥ K is easy once K ≳ n/log n; the hard core is balanced pqr | 11 |
| X12 | SLP / τ-conjecture | τ(B!) small for B = N^{1/3} gives SEMIPRIME ∈ P/poly, the same hypothesis family as factoring | 12 |

---

## Part B. Overlap map (written after reading the repo)

Read: `REVIEW_CHECKLIST.md`, `SYNTHESIS.md`, `ideas/rerun-wildcard.md`, the C6, C10, C12 and C16
sections of `ideas/rerun-algebraic.md`, `work/semiprime-identity.md` §0–§2 and §6, plus keyword
sweeps of `ideas/`, `work/` and `literature/` for QR oracles, Bach, witnessing and bounded
arithmetic, interpolation, identity testing, SZK, BLS/ECPP, dequantization, liars and
Shallit–Shamir.

| blind candidate | where the repo has it | verdict and increment |
|---|---|---|
| X1 residuosity ladder | W4 (density form \|J_N\|/\|QR_N\| = 2^{ω−1}); W11 (codim of the square-relation space is ω; membership is QR) | **Partly covered.** New: the placement stated as a reduction with a query count, the multiplicity blindness of QR, SQF ≤ NR on the gcd(N, φ(N)) = 1 slice, and the open arrow SQF ≤ QR. Developed as K1. |
| X2 PIT reduction | W9 and `rerun-algebraic.md` C1/C2 (characteristic mismatch, XCP); SYNTHESIS §6.1 ("the cofactor survives only as an exponent"); `semiprime-identity.md` Thm 1 (fixed shape, finite rank) | **Mechanism covered.** New: the PIT/coRP payoff, and the split of "growing shape" into growing formal identities and growing evaluation rings. Developed as K4. |
| X3 witnessing | nothing (no bounded arithmetic in the repo) | **New.** Fails C15, so a calibration, not a barrier. K5. |
| X4 fine-grained | W2, SYNTHESIS §1 | **Covered.** Small increment: the λ-oracle ladder (K1e). |
| X5 Ω ≤ 2 certificates | `rerun-algebraic.md` C10 (BLS factors the semiprime it certifies; finding an ECPP-type certificate means finding an order) | **Covered.** My blind claim "without factors" was wrong for BLS: with F ≥ N^{1/3}, checking the certificate exhibits the split of a composite N. |
| X6 proof systems | W8 (disjoint NP pair, feasible interpolation, CDCL test); `sos-degree.md` (equal SOS growth for primality and non-semiprimality) | **Covered.** The "calibrate on PRIMES first" rule is already the lesson of `sos-degree.md`. |
| X7 SZK | W4 ({ω ≤ k} ∈ SZK) | **Extended** to SQUAREFREE and SEMIPRIME by one Entropy Difference instance. K3. |
| X8 liar groups | `rerun-algebraic.md` C12 (Fermat liars (ℤ/g)², probe P4); C16 (twin-prime torus counterexample, probe P9) | **Extended.** The torus version gives an exact criterion that explains C16's counterexample and repairs it. K2. |
| X9 dequantization | W short notes (one-clean-qubit traces are gcd(a^k−1, N)/N); `rerun-fourier.md` F2 (sparse Fourier sampling); `semiprime-round.md` (QFT of the coset state of {u² = 1}) | **Covered.** Every known quantum route is order finding or a QR-type subroutine, so the classical target is K1's QR arrow. |
| X10 crypto calibration | W4 (factor-hiding certificates, balanced pq versus pqr average case) | **Covered.** |
| X11 gap versions | SYNTHESIS §1 ("Where the difficulty is") | **Covered.** |
| X12 SLP / τ | `rerun-algebraic.md` (Lipton-style straight-line programs) | **Covered.** |

The yield of new mechanisms is low. Like W9 ≈ C2 in the last round, that says these are the natural
moves of the lens, not that the map is complete.

---

## Part C. Developed ideas (after reading)

### K1. A reduction map: ω below QR, and the multiplicity gap

All arrows are polynomial-time reductions to oracles, so they are upper bounds. QR is the decision
oracle "is a a square mod N?", with no square roots returned. NR is "is a an N-th power mod N?". It
is known that QR reduces to factoring and that the converse is open (checklist C18).

**K1a. ω ≤_BPP QR. [proved, elementary; implicit in W4 and W11; probably folklore]** *[Referee 2026-11-30b: proved for [ω ≤ k] with 2^{O(k)} queries; the function ω needs about 2^ω queries this way.]* For odd N that
is not a perfect square, the Legendre vector (a/p₁, …, a/p_ω) of a uniform unit is uniform on
{±1}^ω, QR(a) means all entries are +1, and Jacobi(a/N) = ∏(a/pᵢ)^{eᵢ} is a non-trivial character
of that vector. So P(QR | Jacobi = +1) = 2^{1−ω} exactly. Sampling Jacobi-(+1) units and querying
QR distinguishes ω = 2 (rate 1/2) from ω ≥ 3 (rate ≤ 1/4) with O(1) queries. (A perfect square has
rate 2^{−ω}; a square test comes first.)

**K1b. ω ≤_P QR, given GRH for Dirichlet L-functions modulo N. [proved given Bach 1990; in
range]** *[Referee 2026-11-30b: proved for [ω ≥ k] with 2^k·O(log²N) queries; the full rank costs 2^ω per prime.]* Bach: every proper subgroup of (ℤ/N)^× misses a prime below 2 ln²N. So the primes ℓ ≤
2 ln²N coprime to N span (ℤ/N)^×/squares ≅ 𝔽₂^ω. Learn the rank incrementally: keep independent
representatives S; a new ℓ is dependent iff ℓ·∏_{s∈T} s is a square for some T ⊆ S, which costs
2^{|S|} QR queries. To decide ω ≥ 3, stop at |S| = 3, so at most 4 queries per prime and
O(log²N) in all. This is W11's codimension statement turned into a deterministic oracle algorithm.
The GRH use is Bach's explicit bound for characters modulo the single modulus N, valid for every N,
so it is in range in the sense of checklist A.4 and C6 (as in W11). If the announced proof of GRH
for Dirichlet L-functions stands, K1b and K1d hold unconditionally.
*Check:* 18,810 rough odd non-square N < 2·10⁵: rank = ω for all, the algorithm returns min(ω, 3),
at most 175 queries.

**K1c. QR is blind to multiplicity. [proved, elementary]** *[squarefree-qr 2026-11-30: the law statement stands. As worded, "no algorithm that uses QR only through independent samples (a, Jacobi(a), QR(a)) can detect a square factor" would imply SQUAREFREE ∉ BPP, because such an algorithm sees a and N and may ignore the samples (A.6, C17). What holds is elimination: exact for the pairs (Jacobi(a), QR(a)), and under QRA when a is visible. The open arrow is settled in the generic group model and open in the real model; see [`work/squarefree-qr.md`](../work/squarefree-qr.md) §5 and §8.]* The joint law of (Jacobi(a), QR(a)) for
a uniform unit depends only on ω and on whether some exponent is odd. For N = pq and N = p²q it is
(+, square) 1/4, (+, non-square) 1/4, (−, non-square) 1/2 in both cases. So no algorithm that uses
QR only through independent samples (a, Jacobi(a), QR(a)) can detect a square factor, and
**SEMIPRIME ≤ QR + SQUAREFREE** (plus a square test and AKS) is the best a QR placement can give
without a new idea. *Open arrow:* does SQUAREFREE reduce to QR when QR may be queried adaptively on
ring expressions? The blindness lemma does not cover that. *Check:* 31 (pq, p²q) pairs, exact laws
equal.

**K1d. SQUAREFREE ≤_P NR on the slice gcd(N, φ(N)) = 1. [proved given Bach]** *[Referee 2026-11-30b: vacuous as worded, since the slice consists of squarefree N; the content is that NR decides slice membership. Under the promise of the "Consequence" below, NR is never needed.]* If gcd(N, φ(N)) = 1
then x ↦ x^N permutes (ℤ/N)^× and every unit is an N-th power. Otherwise the N-th powers form a
proper subgroup and Bach gives a small prime outside it. So "every prime ℓ ≤ 2 ln²N coprime to N is
an N-th power residue" holds iff gcd(N, φ(N)) = 1, which implies squarefree. The slice misses the
squarefree N with a cross-divisibility q ∣ p − 1, where NR answers as it does for p²q. *Check:*
exact equivalence on 49,950 odd N in [101, 10⁵) and 78,354 rough odd N in (1.5·10⁵, 10⁶); among rough
squarefree composites in that range only 19 of 13,612 lie off the slice (with small factors
allowed, 10,394 of 30,919 do, almost all from 3 ∣ p − 1, which trial division removes).
Consequence: SEMIPRIME ≤ QR + NR on every input with gcd(N, φ(N)) = 1 or ω(N) ≠ 2. The residual
case is ω = 2 with gcd(N, φ(N)) > 1: pq with q ∣ p − 1 against p^a·q^b with a + b ≥ 3.

**K1e. Ω and ω ≤_P d, through powers of N. [proved, elementary; prior art unchecked, look first in
Shallit–Shamir 1985]** d(N^k) = ∏(1 + eᵢk) is a polynomial in k of degree ω with linear
coefficient Ω. Querying d(N^k) for k = 0, …, ⌊log₂N⌋ + 1 (inputs of poly(n) bits) and interpolating
gives both. This extends `rerun-analytic.md` A12. *Check:* N < 2·10⁴.

**K1f. SEMIPRIME ≤ λ + Pollard–Strassen to N^{1/4}. [proved, elementary]** Strip prime factors up
to N^{1/4}. If none, Ω ≤ 3, so λ(N) = +1 means Ω = 2 for composite N. Otherwise the count and one
AKS call decide. Time Õ(N^{1/8}) plus one λ query, against W2's Õ(N^{1/6}). With an oracle for
Ω mod m, Õ(N^{1/(2m+4)}). *Check:* exhaustive, 2 ≤ N < 10⁶.

**K1g. Batch version. [known algorithm, new framing; low value]** Bernstein's batch smooth-part
algorithm finds the prime factors up to B of t inputs in about Õ(B + tn) time. With B = N^{1/3},
SEMIPRIME is amortized poly(n) per input once t ≥ N^{1/3}; batch factoring of balanced pq needs
B = N^{1/2}.

**The map so far.**

```
FACTOR ──≥── QR ──≥── ω (K1a, K1b)          d ──≥── Ω, ω (K1e)
                         │                         │
SEMIPRIME ≤ ω + SQF ;  SQF ≤ NR on a slice (K1d) ; SEMIPRIME ≤ λ + Õ(N^{1/8}) (K1f)
open: SQF ≤ QR ?   T₃ ≤ T₂ ?   QR ≤ ω-oracle ?   FACTOR ≤ QR ? (classical)
```

The upward question T₃ ≤ T₂ (does a SEMIPRIME oracle decide 3-almost-primality?) is open at every
level; T₂ ≤ T₁ is the conjecture itself. These placements locate SEMIPRIME's squarefree part below
QR. They say nothing about whether QR, or SEMIPRIME, is in P.

### K2. Torus liars: an exact one-sidedness criterion for Korselt-type tests

*Overlap, added at merge time.* `work/growing-identity.md` (PR #52) was merged while this note was in
review. Its Proposition K proves Corollary 1 below for the Lucas torus L(d) and for T(d) (exponent
N + 1), item 4 there is the p²q case, and it notes that an accepted pq factors as √(N + 1) − 1. Its
census reaches 10¹², and its Theorem B′ shows that a torus pass hands over a multiple of the torus
exponent, from which Miller's method splits N. So Corollary 2's certificate of Ω ≥ 3 is also a
factorization. What this section adds is the liar group C_h × C_h at every pq, which gives the pass
rate h²/((p − ε_p)(q − ε_q)): the torus analogue of the Fermat-liar count behind PR #52's item 3 and
Cor B3.

**Lemma [proved, elementary].** Let N = pq with p ≠ q odd primes, D coprime to N, ε_p = (D/p),
ε_q = (D/q), and T the norm-1 torus of (ℤ/N)[√D], so T ≅ C_{p−ε_p} × C_{q−ε_q}. With
E = N − (D/N) = pq − ε_pε_q,

  pq − ε_pε_q = q(p − ε_p) + ε_p(q − ε_q),

so gcd(E, p − ε_p) = gcd(q − ε_q, p − ε_p) = h, and symmetrically at q. Hence
{α ∈ T : α^E = 1} ≅ C_h × C_h, of order h². (D a square gives 𝔾_m and the Fermat-liar group
(ℤ/g)² of C12.)

**Corollary 1 (which semiprimes pass).** The torus Korselt test "α^{N−(D/N)} = 1 for all α ∈ T"
accepts pq iff h = p − ε_p = q − ε_q. Since p ≠ q this needs ε_p ≠ ε_q and |p − q| = 2, and then
N + 1 = (p + 1)² or (q + 1)², a perfect square. For 𝔾_m it never happens, which is Korselt's "no
Carmichael pq". For p²q the torus over ℤ/p² has a cyclic p-part and p ∤ E, so the test never
passes.

**Corollary 2 (repaired one-sided test).** If an odd composite N passes the torus Korselt test for
some D coprime to N, and N + 1 is not a perfect square, then Ω(N) ≥ 3. (Primes always pass.) If
N + 1 = s², then N = (s − 1)(s + 1) is already split. This repairs the counterexample of
`rerun-algebraic.md` C16 (q inert, q + 2 split), which is exactly the case h = q + 1.

**What it is.** The passing Ω ≥ 3 integers are Lucas–Carmichael-type numbers: when D is inert at
every prime factor and ω is odd, the condition is p + 1 ∣ N + 1 for each p ∣ N, Williams's
Lucas–Carmichael condition (1977). Like Carmichael numbers they are sparse, so this is one-sided
count information on a sparse set, the "coverage problem" of C16. Testing the property is co-RP, as
for Korselt: for a uniform unit β of (ℤ/N)[√D], β/β̄ is uniform on T (Hilbert 90), and the liars
form a subgroup. Item (b) of SYNTHESIS §6.1's next steps (prove each family never fires on Ω = 2,
then census) is now done for these families by PR #52; Φ_k-tori and elliptic analogues remain.

*Checks:* brute force over 132 (pq, D) cases with pq ≤ 17·19: |T| and h² exact. All semiprimes
below 2·10⁵, eight values of D: 62 pass, all twin-type; no p²q passes. Census below 10⁶ with the
patch (D = −1, 2, 3, 5): no Ω = 2 survives; 105, 31, 29 and 21 integers with Ω = 3 still pass.

### K3. SEMIPRIME ∈ SZK by one Entropy Difference instance

**Kernel formulas [proved, elementary].** For odd N = ∏ pᵢ^{eᵢ} and G = ∏ gcd(N, pᵢ − 1), the map
x ↦ x^N has kernel of size (N/rad N)·G on (ℤ/N)^× and N·G on (ℤ/N²)^×, because each factor is cyclic
of order pᵢ^{eᵢ−1}(pᵢ − 1), respectively pᵢ^{2eᵢ−1}(pᵢ − 1). So, with x uniform on the units mod N²
and x′ uniform on the units mod N,

  H(x^N mod N²) − H(x′^N mod N) = [log φ(N) − log G] − [log φ(N) − log(N/rad N) − log G] = log₂(N/rad N),

which is 0 if N is squarefree and at least log₂3 otherwise.

**Construction [sketch, edge cases as in W4].** Let circuit A output (x₁ mod N, x₂^N mod N²) and
circuit B output (x₁² mod N, x₃^N mod N) on independent uniform units. Then
H(A) − H(B) = ω(N) + log₂(N/rad N) (W4's pair plus this one): exactly 2 on squarefree pq, and at
least 3 on every odd composite that is not a prime power and not a squarefree semiprime. Two copies
and 5 padding bits on B give the Entropy Difference promise (−1 versus ≥ +1). p² is caught by a
perfect-power test, and the 2-part of N is read off directly. So **SEMIPRIME ∈ SZK** as a
language: every input lands on one side of the promise, and swapping the two circuits gives the
complement, so no closure theorem is needed. W4 had {ω ≤ k}; this adds squarefreeness and so Ω = 2.
Prior art to check: Boyar–Friedl–Lund 1989 give a zero-knowledge proof of squarefreeness.

**What it is not.** SEMIPRIME was already in NP ∩ coNP, so this says nothing about P. Ω = k for k ≥ 3
does not follow the same way, because a p-power factor contributes log p bits of entropy, not one
bit, so Ω(N/rad N) is not read off by entropy (C7 in another form). *Check:* kernel sizes by brute
force for odd N < 180.

### K4. The identity-testing dictionary, and a formal-ring sketch of Thm 1

**Dictionary [known ingredients].**

1. A *semiprime identity* is a poly-time map N ↦ arithmetic circuit C_N over ℤ/N such that C_N is
   the zero polynomial iff Ω(N) = 2 (after the trivial cases). Agrawal–Biswas (JACM 2003) test
   polynomial identities over ℤ/n for every n by reducing modulo a random polynomial of degree
   O(log deg C_N). So a semiprime identity puts SEMIPRIME in coRP, and in P under
   Impagliazzo–Wigderson 1997 (E needs exponential-size circuits ⇒ BPP = P). Related forms:
   uniformly constructible IPS refutations (Grochow–Pitassi) of "N = abc", or an Agrawal–Saxena
   ring-endomorphism test (`rerun-algebraic.md` C6).
2. W4's lemma "dense certificates iff RP/coRP" is automatic on this route: Schwartz–Zippel and
   Agrawal–Biswas supply the density for any non-zero identity. The whole question is whether the
   identity exists.
3. A failing identity that vanishes at some prime factors of N but not others gives a factor by gcd
   of a coefficient of the reduced residue. That is harmless: a decision procedure may factor
   non-semiprimes. The leak that matters runs the other way, passing sets that depend on p mod r
   (residue leakage, F3).
4. **AKS's growing r is derandomization, not shape growth.** (X + 1)^N = X^N + 1 is one
   fixed-shape identity in the *formal* ring (ℤ/N)[X], and it holds exactly when N is prime.
   Agrawal–Biswas test it with random moduli. AKS replace the random modulus by X^r − 1 with
   r = poly(n); in that quotient a pass for the shifts a ≤ ℓ only forces a prime power, which is
   why AKS add a perfect-power test. Growing r buys determinism, not expressive power. Thm 1 of
   `semiprime-identity.md` covers rings of finite fixed rank. The formal ring has infinite rank and
   is outside it.

**Sketch: local verdicts of formal identities are automatic.** Take a fixed-shape formal program
Π(N) = Σ_k c_k ∏_ℓ f_{kℓ}(X)^{α_{kℓ}N + β_{kℓ}} with fixed f_{kℓ} ∈ ℤ[X] and affine exponents. At a
prime p ∣ N, write N = pm. Over 𝔽_p, f^E = ∏_i f(X^{p^i})^{e_i} for E = Σ e_i p^i, and constants
satisfy a^p = a. The coefficients of Π(pm) are therefore produced by a finite-state transducer
reading the base-p digits of m (carries are bounded by the degrees of the f's), and "every
coefficient vanishes" is a zero test for a sum of K digit-indexed tensor products, which a finite
automaton can track through the subspace of linear relations in 𝔽_p^K. So the verdict set
S_p = {m : Π(pm) ≡ 0 in 𝔽_p[X]} is **p-automatic**. [sketch] (Equivalently: the coefficient array
(m, t) ↦ [X^t]Π(pm) is a two-dimensional p-automatic sequence, S_p is defined from it by one
universal quantifier over t, and the Büchi–Bruyère theorem gives automaticity.) Example: for AKS's
formal identity, S_p is the set of powers of p (Lucas), so on squarefree N the identity holds only
at N = p. The Hasse polynomials of `rerun-geometry.md` D.5, with H_N ≡ H_p·H_{N/p} (mod p), are
another instance of the same Lucas mechanism.

**What would finish it [open].** A semiprime identity needs S_p to contain every large prime, for
every p, while for each squarefree pqr at least one of qr ∉ S_p, pr ∉ S_q, pq ∉ S_r holds. The
missing input is a statement that a p-automatic set containing all large primes also contains a
large supply of products qr, uniformly enough in p to find fooling triples. Müllner's prime number
theorem for automatic sequences is the natural tool. If this works, fixed-shape formal identities
cannot separate Ω = 2 from Ω = 3 either, and R2's "growing shape" means circuits whose size grows
with n (products over a ≤ poly(n), digit-indexed constructions), where F3's guess-independence
condition applies. The model keeps Thm 1's C15 caveat: it computes primality but not the top bit of
N.

**Relation to `work/growing-identity.md` (PR #52, added at merge time).** Its model ladder has no
formal-ring rung. A formal identity is decided at one prime shape above its degree, which is
exponential in n, so there it is a per-input test (M3, open). Written as a nested conjunction, its
bad primes at that shape divide resultants of about N bits, so Thm A applies only where good primes
of size about N^{1/3} are shown to survive, which is the covering question above in another form.
Its Lemma L is the quotient-ring version of the local verdict used here, and its Prop 0 (growing
shapes with read-out decide exactly the languages in P) is the identity-program form of K6.

### K5. Bounded-arithmetic calibration: what a proof of SEMIPRIME ∈ P can look like

**Statement [proved, standard witnessing].** Let Alg be a poly-time SEMIPRIME algorithm and consider
its correctness in *positive form*:

- (A) ∀N [Alg(N) = 1 → ∃p, q ≥ 2 : pq = N];
- (R) ∀N [N > 1 ∧ AKS(N) = 0 ∧ Alg(N) = 0 → ∃a, b, c ≥ 2 : abc = N].

Both are ∀∃ statements with polynomial-time matrices. By Buss's witnessing theorem (1986), if S¹₂
proves either one, a poly-time function produces the witness. From (A) that factors semiprimes
directly. From (R), apply the witness function to 2N for N = pq: Ω(2N) = 3, so Alg(2N) = 0, and
every 3-split of 2pq is {2, p, q}. Either way FACTOR on semiprimes is in FP. For T¹₂ the witness is
a PLS search (Buss–Krajíček 1994), so factoring semiprimes would be in PLS. For APC₁ (Jeřábek's
approximate counting), the analogous conclusion is randomized polynomial time; the exact witnessing
statement still needs to be checked.

**Calibration (C15): this is not a barrier.** The same argument applies to AKS: S¹₂ proving
"AKS(N) = 0 ∧ N > 1 → ∃d, 1 < d < N, d ∣ N" would factor every composite in FP. The folklore
version for Fermat's little theorem gives randomized factoring from Fermat witnesses (literature to
check: Krajíček–Pudlák 1998). PRIMES is in P,
so the obstruction says nothing specific about SEMIPRIME.

**What it does say.** In S¹₂, unless the matching factoring problem is in FP, correctness of any
factor-free test, AKS included, has to be proved in *relative form*: ∀N ∀a,b,c [abc = N ∧ a, b, c ≥ 2 → Alg(N) = 0] and
∀N ∀p,q prime [pq = N → Alg(N) = 1]. The proof consumes a factorization and never produces one.
That is the shape of AKS's proof ("let p be a prime divisor of N"), and it is the logical form of
the project's "count versus witness" intuition. **Open:** which weak theory proves AKS correct in
relative form? AKS's counting over exponentially large sets suggests approximate counting (APC₁ or
APC₂); Jeřábek's work on approximate counting and on number theory in weak arithmetic is where to
start. Whatever that theory is, it is the natural home for a SEMIPRIME proof.

### K6. A rule for negative claims: blindness of invertible encodings implies P ≠ NP

**Lemma [proved, elementary].** Let X be computable from N in polynomial time, with N recoverable
from X(N) in polynomial time (examples: n + 4 bits of log N, C1; N mod 2^{n−1} with the top bit,
C2; residues at the primes up to about 0.7n, C3). If no poly-time algorithm computes SEMI(N) from X(N),
then SEMIPRIME ∉ P, since otherwise compose the inverse with the algorithm. SEMIPRIME ∈ NP, so
SEMIPRIME ∉ P implies P ≠ NP. The same holds for "no poly-time predictor has advantage ε on a
samplable distribution", which implies average-case hardness of SEMIPRIME.

**Consequence.** An unconditional "X is blind to Ω" theorem for an efficiently invertible encoding
is at least as hard as P ≠ NP. Provable negative results must be (a) inside a named restricted model,
(b) conditional on a hardness assumption, or (c) about a lossy encoding that provably does not
determine N, after C2–C4, where information-theoretic arguments are legitimate. Encodings that
determine N but are not known to be efficiently invertible mix inversion hardness with SEMIPRIME
hardness. This is the encoding analogue of §5's "an unrestricted FACTOR ∉ FP^ω implies P ≠ NP".

**Proposed checklist line (A.11), for the auditor to accept or reject:** "Before claiming that an
encoding is blind to ω or Ω, ask whether N can be recovered from it in polynomial time. If it can,
the claim implies P ≠ NP: state it in a restricted model or as conditional."

---

## Part D. Numerics

`python3 ideas/rerun-complexity/checks.py` (standard library, about 25 s; full output in
`ideas/rerun-complexity/checks.out`): 11/11 pass. These check algebra and reductions at small
sizes; they are not evidence about the complexity of ω.

| check | claim | result |
|---|---|---|
| K1a | P(QR ∣ Jacobi = +1) = 2^{1−ω}, odd non-square N < 3000 | 1,037 N, 0 mismatches |
| K1c | (Jacobi, QR) has the same law on pq and p²q | 31/31 pairs exact |
| K1b | primes ≤ 2 ln²N give codim = ω; incremental QR algorithm returns min(ω, 3) | 18,810 rough odd non-square N < 2·10⁵; at most 175 QR queries, mean 82 |
| K1d | every small unit is an N-th power residue ⟺ gcd(N, φ(N)) = 1 | 49,950 odd N in [101, 10⁵) and 78,354 rough N in (1.5·10⁵, 10⁶); rough squarefree composites off the slice: 19/13,612 |
| K1e | d(N^k) interpolates to degree ω with linear coefficient Ω | N < 2·10⁴, 0 mismatches |
| K1f | SEMIPRIME = λ + prime factors ≤ N^{1/4} + primality | every 2 ≤ N < 10⁶ |
| K2a | \|T(ℤ/pq)\| = (p − ε_p)(q − ε_q); liars = h² | 132 (pq, D) cases, brute force |
| K2b | torus Korselt accepts pq ⟺ p − ε_p = q − ε_q; never p²q | N < 2·10⁵, 8 values of D: 62 accepted pq, all twin-type; 0 p²q |
| K2c | with "N + 1 not a square", no Ω = 2 passes, N < 10⁶ | D = −1: Ω=3 105, Ω=4 76, Ω=5 6; D = 2: 31, 8; D = 3: 29, 5; D = 5: 21, 3; Ω = 2: 0 for every D |
| K3 | \|ker x^N\| = (N/rad N)G on (ℤ/N)^×, NG on (ℤ/N²)^× | odd N < 180, brute force |

---

## Part E. Ranking after overlaps, and next steps

1. **K1, reduction map.** The open arrow SQUAREFREE ≤ QR is precise and small. Next: test whether
   adaptive QR queries on ring expressions (QR of a^N − a, of Fermat-quotient-like elements,
   of Lucas values) can see the ℤ/p² versus ℤ/p difference; predicted null, since QR only reads the
   𝔽₂^ω quotient. Literature: Shallit–Shamir 1985 for K1e; the QR-versus-factoring literature for
   K1a/K1b as folklore.
2. **K4, formal-ring Thm 1.** Write the automaticity lemma carefully, then try the covering step
   with Müllner's theorem. A small screen of formal binomial identities on odd squarefree N with
   Ω ∈ {2, 3} would calibrate. PR #52's ladder does not cover this rung.
3. **K6, checklist rule.** One line for the auditor to accept or reject.
4. **K3, SEMIPRIME ∈ SZK.** A placement; write it up with W4.
5. **K2, torus liar groups.** Proved and short, but the twin-prime criterion and the census are
   PR #52's (Prop K, §7), and its Thm B′ makes every pass a factorization. The pass-rate formula is
   the increment. Next, if anyone wants it: the same liar-group count for Φ_k-tori.
6. **K5, bounded-arithmetic calibration.** A literature question: which theory proves AKS in
   relative form.

## Flags for other threads

The SYNTHESIS items below are applied in the same PR as this note.

- `rerun-algebraic.md` C16 and SYNTHESIS §6.1: the twin-prime counterexample is exactly the case
  h = p − ε_p = q − ε_q of K2, and "N + 1 not a square" removes it. Quadratic norm-1 torus
  Korselt tests are one-sided on composites after that patch (also PR #52, Prop K).
- SYNTHESIS §1 (complexity placement): add ω ≤ QR (exact density; deterministic given Dirichlet-GRH
  via Bach), QR's blindness to multiplicity, and SEMIPRIME ∈ SZK.
- Auditor: proposed checklist line A.11 (K6).
