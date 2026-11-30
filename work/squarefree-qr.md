# SQUAREFREE and quadratic residuosity: a generic no-go, a quartic certificate, and what stays open

Thread "Decide if SQUAREFREE reduces to QR", 2026-11-30. This note takes up the open arrow of
[`ideas/rerun-complexity.md`](../ideas/rerun-complexity.md) K1c: does SQUAREFREE (and so SEMIPRIME without
a squarefree promise) reduce to a quadratic-residuosity oracle modulo N, or to QR plus other cheap
oracles? It uses the premises as corrected by the referee
([`audit/referee-2026-11-30b.md`](../audit/referee-2026-11-30b.md) §3–§4): QR decides [ω ≤ k] with
2^{O(k)} queries (the unrestricted "ω ≤ QR" is withdrawn), the Dickson QR test holds on Pell-free N only,
and K1d is a statement about membership in the slice gcd(N, φ(N)) = 1. Labels follow `SYNTHESIS.md` §0.
Before labeling anything `[proved]`, `python3 audit/counterexamples.py` was run (14/14), and §11 goes
through `REVIEW_CHECKLIST.md`. The script [`squarefree-qr/checks.py`](squarefree-qr/checks.py) (standard
library only) passes 16/16 in about 52 s; its output is in
[`squarefree-qr/checks.out`](squarefree-qr/checks.out).

> **Bottom line.** Whether SQUAREFREE reduces to QR in the real model (N given, QR asked about any
> integers the algorithm computes) stays **open**. Four things are now settled.
>
> 1. **QR cannot see multiplicity directly.** QR mod N, and k-th-power residuosity for every k coprime
>    to N, depend only on a mod rad N (Thm 1, a Hensel lemma for oracles). As functions on ℤ, QR and the
>    Jacobi symbol carry exactly the pair (rad N, core N), so pq and p³q have identical oracles (Thm 2).
>    N-th-power residuosity is not radical-invariant.
> 2. **In the generic group model QR is worth ω(N) and nothing more.** With N given and group elements
>    behind handles, any algorithm using QR, the Jacobi symbol and any residuosity exponents coprime to N
>    is simulated in polynomial time from N and the isomorphism type of (G/G^K, Jacobi), up to
>    q_EQ/r + Pr[E_r] (Thm 5). For QR that type is ω(N), so on ω = 2 inputs a QR oracle can be deleted
>    from every generic algorithm: it does not help tell pq from p²q or p³q. This is oracle elimination
>    inside a model, not a separation.
> 3. **Quartic residuosity does see some square factors.** Let A = [Jacobi is trivial on
>    {h : h² is a fourth power}] and B = [−1 is a square]. Then A ∧ ¬B certifies a square factor. It
>    never fires on squarefree N and fires on p²q exactly when p ≡ 3 and q ≡ 1 (mod 4), a quarter of
>    random p²q (Prop 6). The 2-power hierarchy reaches 1/3, and Thm 5 shows that generic residuosity
>    with exponents coprime to N reaches no further: it sees a square factor only when the smallest
>    2-adic level of p − 1 sits at an even-exponent prime.
> 4. **Relative to QR, SEMIPRIME is SQUAREFREE on ω = 2 inputs** (Prop 4). There the deciding information
>    is the conductor of the free Jacobi character, the hidden quadratic field ℚ(√±core N). On p³q-type
>    inputs, QR's answers are literally those for pq.
>
> So a reduction SQUAREFREE ≤ QR, if one exists, must use non-generic structure: integer constants,
> addition, or integer operations on N that are not ring operations mod N. Polynomial expressions in N
> alone do not help, since F(N) ≡ F(0) (mod N).

## Notation and models

- N is odd and n = log₂N. G = (ℤ/N)^×. For N = ∏ p^{e_p}: rad N = ∏_{p∣N} p, and
  core N = ∏_{e_p odd} p (so N/core N is a perfect square). Perfect squares and prime powers are detected
  in polynomial time, so the interesting inputs have ω ≥ 2 and are not squares.
- **Oracles.** QR_N(a) is ⊥ if gcd(a, N) > 1, and otherwise [a ∈ G²]. RES_k(a) = [a ∈ G^k] for units a;
  QR4 = RES_4 and NR = RES_N. J_N(a) is the Jacobi symbol, computable in polynomial time, and is given
  to every model for free.
- For a finite set 𝒦 of exponents put K = lcm(𝒦 ∪ {2}). For odd p put ℓ_K(p) = min(v₂(K), v₂(p − 1)),
  the **2-adic level** of p. When K = 2^j, write ℓ_j(p).
- **Models.**
  - **R (real).** A randomized polynomial-time algorithm receives N and may ask the oracle about any
    integer it computes. "SQUAREFREE ≤ QR" means SQUAREFREE ∈ BPP^QR in this model.
  - **GG(𝒦) (generic group).** Defined in §5. N is given, and group elements sit behind handles.
  - **QO (query-only).** The algorithm sees the functions QR_N and J_N on ℤ but not N.
  - **S (sample).** The algorithm receives N and i.i.d. samples (a, QR_N(a)), with a a uniform unit.
- Every oracle statement below is either an upper bound (a reduction) or an elimination ("the oracle
  can be removed from algorithms of a stated kind"). None is a separation (checklist A.6, C17).

## Summary

| # | statement | label | check |
|---|---|---|---|
| 1 | Hensel lemma for oracles: in a finite ℤ/N-algebra, for gcd(k, N) = 1, a unit is a k-th power iff its image modulo the nilradical is one. For ℤ/N: QR_N(a) = QR_{rad N}(a mod rad N). Fails for NR | [proved, elementary] | S1, S2, S2′ |
| 2 | J_N alone, the pair (QR_N, J_N) and the pair (rad N, core N) determine each other. pq and p³q have identical QR and Jacobi functions | [proved, elementary] | S3, S4a, S5 |
| 2.1 | With N hidden, no number of QR or Jacobi queries tells pq from p³q | [proved, model QO; RESTRICTED: fails C15] | S3 |
| 3 | The free Jacobi function already carries squarefreeness: its period is rad N, and \|Gauss sum\| is √N or 0; c_N(1) = μ(N); QR's Fourier coefficient at frequency 1 vanishes iff N is not squarefree. Classical estimation needs about N samples | [known, and proved, elementary; information only] | S4a–S4c |
| 4 | ω = 2: QR is the joint kernel of any two of the three quadratic characters, and N is squarefree iff cond(J) = N. Relative to QR, SEMIPRIME is SQUAREFREE on ω = 2 | [proved, elementary] | S5 |
| 5 | Generic algorithms with QR, Jacobi and residuosity oracles are simulated from (N, type of (G/G^K, J)) with error q_EQ/r + Pr[E_r] | [proved, model GG] | S8, S12b (exact laws) |
| 5.1 | For QR the type is (ω(N), [N is a square]), so QR can be removed from generic algorithms on ω = 2 inputs | [proved, model GG] | S8 |
| 5.2 | For exponents coprime to N the type is the multiset {gcd(K, p − 1)} plus the height of J, min over odd-exponent p of ℓ_K(p), minus 1 | [proved, model GG] | S12a |
| 5.3 | Generic coprime residuosity separates N from rad N iff the smallest level is attained only at even-exponent primes. Never for pq versus p³q; for p²q iff ℓ(p) < ℓ(q) | [proved, model GG] | S12b |
| 6 | Quartic certificate A ∧ ¬B: never fires on squarefree N; fires on p²q iff p ≡ 3, q ≡ 1 (mod 4), density 1/4. The 2^j version has density (1 − 4^{1−j})/3 | [proved, elementary; randomized, one-sided error 2^{−t}] | S11a, S11b |
| 7.1 | λ′(N) = lcm(p − 1) is radical-invariant, yet decides SQUAREFREE off a cross-divisibility set | [proved, elementary; calibration, λ′ is factoring-strength] | S7 |
| 7.2 | NR on powers of one element is a divisibility oracle for a hidden o(x) dividing L, with L ∣ N; L = 1 iff gcd(N, φ(N)) = 1 | [proved, elementary] | S6 |
| 7.3 | QR at the modulus N² sees only "N is a perfect square" on the non-units N·u | [proved, elementary] | S9 |
| 8 | Sample model: the pair (J(a), QR(a)) is exactly ω-blind. With a visible and ω = 2, samples are simulable from N under QRA. This corrects the wording of K1c | [proved; second part conditional on QRA] | — |
| 9 | Cheap small-argument statistics of the three characters show no fingerprint of the composite conductor at 40 and 72 bits | [empirical, null] | S10a, S10b |

## 1. Residuosity factors through the radical

**Theorem 1 (Hensel lemma for residuosity oracles)** [proved, elementary]. Let R be a finite commutative
ℤ/N-algebra with nilradical 𝔫, and let k ≥ 1 with gcd(k, N) = 1. An element u ∈ R is a unit iff its image
ū ∈ R/𝔫 is, and a unit u is a k-th power of a unit iff ū is. For R = ℤ/N, where R/𝔫 = ℤ/rad N, this
gives QR_N(a) = QR_{rad N}(a mod rad N) for every integer a, and the same for every RES_k with
gcd(k, N) = 1.

*Proof.* R is a product of finite local rings R_i with maximal ideals 𝔪_i and residue characteristics
p_i ∣ N, and 𝔫 = ∏ 𝔪_i. Since 𝔪_i is nilpotent, 1 + 𝔪_i consists of units, so u is a unit iff ū is.
The kernel of R_i^× → (R_i/𝔪_i)^× is 1 + 𝔪_i, a group of order |𝔪_i|, which is a power of p_i. As
p_i ∤ k, the map z ↦ z^k is a bijection of 1 + 𝔪_i. If ū = v̄^k, lift v̄ to a unit v. Then u·v^{−k} lies in
1 + 𝔫 = ∏(1 + 𝔪_i), so it equals z^k with z ∈ 1 + 𝔫, and u = (vz)^k. The converse is reduction mod 𝔫. ∎

*Checked:* S1 checks QR_N(a) = QR_{rad N}(a mod rad N) for every a and all 599 odd N < 1200 (114 not
squarefree). S2 checks the k-th-power statement in (ℤ/N)[x]/(f) for five families of monic f and
k ∈ {2, …, 6} coprime to N: 124 cases with N non-squarefree, N < 110, and no mismatch.

**NR is different** [proved, elementary]. If p² ∣ N, then u = 1 + N/p is ≡ 1 (mod rad N) but is not an
N-th power mod N. Write e = v_p(N) ≥ 2. Then (ℤ/p^e)^× ≅ C_{p−1} × C_{p^{e−1}}, and since p^{e−1} ∣ N,
every N-th power has trivial C_{p^{e−1}} component. But u ≡ 1 + p^{e−1}·(N/p^e) (mod p^e) is a
non-trivial element of 1 + pℤ/p^eℤ, the C_{p^{e−1}} factor. S2′ confirms this for all 38 non-squarefree
odd N < 400.

**Remark 1.1 (scope).** Theorem 1 says that QR's *answers* depend only on a mod rad N. It does not say
that QR is useless for SQUAREFREE in the real model, because the algorithm chooses a from N.
Remark 7.1 gives a radical-invariant quantity that decides squarefreeness on a large slice once it is
fed back into arithmetic mod N. K1c's sampled blindness is the special case where a is uniform.

## 2. What the oracle functions know

**Theorem 2** [proved, elementary]. Let N > 1 be odd.

(a) J_N(a) = (a/core N) if gcd(a, N) = 1, and 0 otherwise. QR_N(a) = QR_{rad N}(a mod rad N).

(b) The minimal period of J_N, and of QR_N, is rad N. The conductor of J_N restricted to the units is
core N.

(c) Hence the function J_N, the pair of functions (QR_N, J_N) and the pair (rad N, core N) determine each
other. As functions, QR adds no information to the free Jacobi symbol.

*Proof.* (a) For a unit a, (a/p)^{e_p} is (a/p) for odd e_p and 1 for even e_p. The second part is
Theorem 1. (b) rad N is a period of both. If t is a period and some p ∣ N does not divide t, choose j with
1 + jt ≡ 0 (mod p). Then J_N(1 + jt) = 0 ≠ 1 = J_N(1), a contradiction; the same argument works for
QR_N, using ⊥. On units, J_N is the character (·/core N), a product of Legendre symbols at distinct
primes, which is primitive with conductor core N. (c) follows from (a) and (b). ∎

N = p³q and N′ = pq have rad = core = pq, so their QR and Jacobi functions agree on every integer
(S3, 20/20 prime pairs). N = p²q has core q, and its Jacobi function differs from that of pq (20/20).

**Corollary 2.1 (query-only model)** [proved, model QO; RESTRICTED]. An algorithm that sees only the
functions QR_N and J_N, and not N, cannot tell pq from p³q, whatever its number of queries or its
running time. *This model fails the trivial-function test C15.* In it one cannot compute N, its bit
length, or even N mod 5 (p³q ≡ 4pq (mod 5) when p ≡ ±2 (mod 5)). The corollary says nothing about
SQUAREFREE with N given; it only records what the oracles know.

## 3. Squarefreeness is already present in free functions

**Proposition 3.** Let N > 1 be odd.

(a) The minimal period of a ↦ (a/N) is rad N, so N is squarefree iff that period is N (Thm 2).
**[proved, elementary]**

(b) |Σ_{a mod N} (a/N)·e(a/N)| is √N if N is squarefree and 0 otherwise. **[known]** The character
(·/N) mod N is induced from the primitive character χ* = (·/core N), and the Gauss sum of an induced
character is μ(N/core N)·χ*(N/core N)·τ(χ*) (Montgomery–Vaughan, *Multiplicative Number Theory I*,
Thm 9.10, from memory). N/core N is a square, and it exceeds 1 unless N is squarefree.

(c) Σ_{gcd(a,N)=1} e(a/N) = c_N(1) = μ(N), a Ramanujan sum. **[known]**

(d) Σ_{a ∈ G²} e(a/N) = 0 iff N is not squarefree. **[proved, elementary]** If N is not squarefree, the
indicator of G² has period rad N < N (Thm 1), so its Fourier coefficient at frequency 1 vanishes. If N is
squarefree, write 1/N = Σ_p u_p/p. By CRT the sum factors as ∏_p Σ_{b ∈ 𝔽_p^{×2}} e(u_p b/p)
= ∏_p (−1 + (u_p/p)·g_p)/2, where g_p is the quadratic Gauss sum with |g_p| = √p, so no factor vanishes.

*Checked:* S4a (period, 599 odd N < 1200), S4b (Gauss sum, 599 odd N < 1200), S4c (QR coefficient,
224 odd composite N < 700).

These are information, not algorithms (A.2). Evaluating any of these sums classically takes about N
terms. Estimating the frequency-1 coefficient by sampling also takes about N samples, since after
normalization the coefficient has size about N^{−1/2}. Quantumly the information is extractable: Li,
Peng, Du and Suter give an efficient quantum algorithm for the square-free decomposition built on the
quantum Fourier transform of the Jacobi symbol (*Sci. Rep.* 2 (2012) 260; arXiv:1108.5848). So the
obstacle is classical extraction, not missing information. (Shor's algorithm factors N anyway.)

## 4. Two distinct primes: the marked triple

**Proposition 4** [proved, elementary]. Let N = p^a q^b be odd, p ≠ q, and not a square. Let
χ_p = (·/p), χ_q = (·/q) and χ_pq = χ_pχ_q be the three non-trivial characters of G/G² ≅ (ℤ/2)².

(a) On units, J_N is one of χ_p, χ_q, χ_pq, and cond(J_N) = core N ∈ {p, q, pq}. N is squarefree iff
cond(J_N) = N.

(b) For any two distinct ψ, ψ′ among the three characters, QR_N(a) = [ψ(a) = ψ′(a) = 1] on units.
Automorphisms of G/G² permute the three characters arbitrarily, so the abstract data (G/G², QR, J) of
p²q is isomorphic to that of a squarefree pq. Declare χ_p and χ_pq to be the "prime" characters; then
J = χ_q is their product, which is the squarefree pattern (a "fake split" N = p·(pq)). What separates the
two cases is the marking, that is, which character has which conductor, and the group structure cannot
see it.

(c) Relative to QR: SEMIPRIME(N) = [N = p² for a prime p] ∨ ([ω(N) = 2] ∧ SQUAREFREE(N)), and
[ω(N) = 2] takes O(1) QR queries for odd non-square N (K1a, as corrected by the referee). Conversely, on
ω = 2 inputs SQUAREFREE is SEMIPRIME. So under BPP^QR reductions, SEMIPRIME and SQUAREFREE restricted to
ω = 2 are the same problem.

(d) The non-squarefree ω = 2 inputs split into two cases. In case (A) exactly one exponent is even, so J
is χ_p or χ_q, an "atomic" character whose conductor is a proper factor of N. In case (B) both exponents
are odd and a + b ≥ 4, so QR_N and J_N are the same functions as QR_pq and J_pq (Thm 2), and a
reduction can act on (B) only through how it builds its queries from N.

The quadratic field cut out by J_N is ℚ(√(±core N)), with the sign chosen so that ±core N ≡ 1 (mod 4).
So on ω = 2, SQUAREFREE asks whether that hidden field has discriminant ±N. This is the same kind of
question as `dickson-signs.md` Problem 5.1, posed here for the free Jacobi character.

*Checked:* S5 computes the conductors of the three characters and of J for 23 moduli p^a q^b, and checks
the fake-split identity on all six p²q in range.

## 5. The generic group model

**Model GG(𝒦).** The algorithm 𝒜 receives N in binary. It keeps a table of handles, each standing for an
element of G that 𝒜 never sees. Each of the following counts as one query.

- ONE() and SAMPLE() create a handle for 1, or for a fresh uniform element of G.
- MUL(h, h′), INV(h) and POW(h, e), for an integer e that 𝒜 writes down, create a handle.
- EQ(h, h′) says whether the two elements are equal.
- JAC(h) returns J_N of the element, and RES_k(h), for k ∈ 𝒦, says whether it lies in G^k.

𝒜 may compute anything from N and from the answers. It has no access to integer representatives, no
addition, and no constants other than 1. If handles are replaced by Shoup-style random labels, every pair
of computed elements is compared implicitly; then replace q_EQ by m(m − 1)/2 below. *C15:* because N is
explicit, GG algorithms compute every polynomial-time function of N (N mod 3, the top bit). The model
restricts only how G is accessed.

Each handle's element is x^c = ∏ x_i^{c_i}, where x_1, x_2, … are the sampled elements and c is an
integer vector that 𝒜 can track.

**Type.** Let π_K: G → A_N = G/G^K. J is trivial on G², which contains G^K, so it induces
J̄: A_N → {±1}. The type τ_𝒦(N) is the isomorphism class of the pair (A_N, J̄), where (A, χ) ≅ (A′, χ′)
means that some group isomorphism σ: A → A′ has χ′∘σ = χ. It is described by cyclic orders d_i with
A ≅ ⊕ ℤ/d_i, together with the values of the character on generators.

**Theorem 5 (generic simulation)** [proved, model GG]. Let 𝒜 make m queries, and let r be a prime with
r ∣ φ(N) and r ∤ K. There is a simulator S that receives N and a description of τ_𝒦(N), runs 𝒜 with no
oracle, and outputs a view of 𝒜 (its coins and the answers) whose distribution is within statistical
distance

  q_EQ/r + Pr[E_r]

of 𝒜's real view. Here q_EQ ≤ m is the number of EQ queries, and E_r is the event that, in the simulated
run, 𝒜 calls EQ on handles with exponent vectors c ≠ c′ but c ≡ c′ (mod r). S runs in time polynomial in
n, m and the length of the description, plus the time of 𝒜.

*Proof.* Fix (A₀, χ₀) in the class τ_𝒦(N). S runs 𝒜, keeps the exponent vector of every handle, draws
a_1, a_2, … uniform in A₀ for the samples, and answers JAC(h) with χ₀(a^c), RES_k(h) with [a^c ∈ A₀^k],
and EQ(h, h′) with [c = c′].

Couple this with the real run through an isomorphism σ: A_N → A₀ with χ₀∘σ = J̄, setting
a_i = σ(π_K(x_i)). These a_i are independent and uniform, because π_K is a surjective homomorphism. Then
JAC answers agree: J(x^c) = J̄(π_K(x)^c) = χ₀(a^c). RES answers agree: k ∣ K gives G^K ⊆ G^k, so
x^c ∈ G^k iff π_K(x^c) ∈ A_N^k iff a^c ∈ A₀^k. EQ answers agree when c = c′. So the two runs coincide
until the first EQ query with c ≠ c′ and x^{c−c′} = 1.

Let ψ: G → ℤ/r be a surjective homomorphism, which exists because r ∣ |G|. Every prime factor of |A_N|
divides K, so gcd(r, |A_N|) = 1, and x ↦ (π_K(x), ψ(x)) maps G onto A_N × ℤ/r. Hence (ψ(x_i))_i is
uniform on (ℤ/r)^m and independent of (a_i) and of 𝒜's coins. Before the first divergence, the run, and
with it the difference d = c − c′ of the current query, is a function of (a, coins). If d ≢ 0 (mod r),
then x^d = 1 forces Σ d_i ψ(x_i) = 0, which has probability 1/r given (a, coins). A union bound over the
EQ queries gives q_EQ/r. The remaining case, d ≠ 0 with d ≡ 0 (mod r), is E_r; the runs coincide up to
that query, so E_r is an event of the simulated run. ∎

**What E_r is.** On E_r the simulated run has written down a nonzero multiple of the hidden prime r (any
nonzero coordinate of d). The term is not vacuous: the Fermat exponent N − 1 is such a multiple whenever
r ∣ N − 1. Its probability is not bounded unconditionally here. Choosing r ∤ N rules out the trivial
multiples N·e. If p − 1 = r·s for some p ∣ N with s smooth, a nonzero multiple of r is exactly what
Pollard's p − 1 method needs to find p. So E_r should be likely only on inputs with smooth structure
that factoring methods exploit directly [heuristic].

**Non-vacuity (C16).** S receives N but cannot simply run 𝒜 with real answers, because 𝒜 calls an oracle
that is not known to be computable from N in polynomial time; S answers from τ. Theorem 5 holds for every
𝒦, including NR, but its corollaries need gcd(K, N) = 1. For 𝒦 = {N} the type contains p^{e−1}
(Prop 7.2), and the elimination below fails.

**Lemma 5.0 (orbits of elements of order 2)** [proved, elementary]. Let B = ⊕_i ℤ/2^{n_i} with all
n_i ≥ 1 and standard generators g_i. Every element of order 2 has the form
x = Σ_{i∈S} 2^{n_i−1}g_i with S nonempty. Its height ht(x) = max{h : x ∈ 2^hB} equals
min_{i∈S}(n_i − 1), and two elements of order 2 lie in the same Aut(B)-orbit iff they have the same
height.

*Proof.* Componentwise, 2^{n_i−1}g_i ∈ 2^h(ℤ/2^{n_i}) iff h ≤ n_i − 1, which gives the height formula,
and height is invariant under automorphisms. For the converse, let i₀ ∈ S attain the minimum. Set
y = Σ_{i∈S, i≠i₀} 2^{n_i−n_{i₀}}g_i, and let φ fix every g_i with i ≠ i₀ and send g_{i₀} to g_{i₀} + y.
This is well defined, because the order of g_{i₀} + y divides 2^{n_{i₀}}, and the map sending g_{i₀} to
g_{i₀} − y is its inverse. Moreover φ(2^{n_{i₀}−1}g_{i₀}) = x. So x lies in the orbit of
2^{n_{i₀}−1}g_{i₀}, and basis elements of equal order are exchanged by permuting summands. ∎

The type (A_N, J̄) is therefore determined by the isomorphism class of A_N and by the height of J̄ in
the 2-primary part of A_N^∨ ≅ A_N. Aut(A_N) acts on A_N^∨ through all of Aut(A_N^∨), and Aut of a
finite abelian group is the product of the Aut groups of its primary parts.

**Corollary 5.1 (QR alone)** [proved, model GG]. For 𝒦 = {2}, A_N ≅ (ℤ/2)^{ω(N)}. Every non-zero J̄ has
height 0, and J̄ = 0 iff N is a perfect square. So the type is (ω(N), [N is a square]), and a GG(QR)
algorithm is simulated from (N, ω(N)) with error q_EQ/r + Pr[E_r]. In particular, on inputs promised to
have ω(N) = 2 and not to be squares, the QR oracle can be deleted from any generic algorithm at that
cost. A GG(QR) algorithm that decides SQUAREFREE on those inputs becomes an oracle-free algorithm with
the same success probability, up to q_EQ/r + Pr[E_r]. Generically, QR is worth at most ω(N), and reading
ω this way costs about 2^ω queries, as the referee notes for K1a.

**Corollary 5.2 (residuosity exponents coprime to N)** [proved, model GG]. If gcd(K, N) = 1, then
A_N ≅ ⊕_{p∣N} ℤ/gcd(K, p − 1) and J̄ = Σ_{e_p odd} χ_p, where χ_p is the character of order 2 on the
p-th summand. So for N not a square (otherwise J̄ = 0), τ_𝒦(N) is determined by the multiset
{gcd(K, p − 1) : p ∣ N} and by

  ht(J̄) = min_{p : e_p odd} ℓ_K(p) − 1.

The multiset depends only on rad N. The exponents enter only through which primes have odd exponent, and
only through the smallest level among those primes.

*Proof.* (ℤ/p^e)^× is cyclic of order p^{e−1}(p − 1), and since p ∤ K,
gcd(K, p^{e−1}(p − 1)) = gcd(K, p − 1); the quotient of a cyclic group of order M by its K-th powers is
cyclic of order gcd(K, M). On the p-component, J restricts to (·/p)^{e_p}. The height then follows from
Lemma 5.0 applied to the 2-part ⊕ ℤ/2^{ℓ_K(p)}. ∎ *Checked:* S12a, with K = 8, for all 488 odd non-square
N < 1500 with ω ≥ 2: the largest i such that J is trivial on {h : h^{2^i} ∈ G^8} equals
min over odd-exponent p of ℓ_3(p), minus 1.

**Corollary 5.3 (what generic residuosity sees of square factors)** [proved, model GG]. Let
gcd(K, N) = 1 and let N not be a square. Compare N with the squarefree number rad N, which has the same
multiset. Then τ_𝒦(N) = τ_𝒦(rad N) iff min_{e_p odd} ℓ_K(p) = min_p ℓ_K(p). Consequently:

(a) If every exponent is odd (pq against p³q, p³q³, …), the types coincide for every 𝒦 coprime to N.

(b) For N = p^a q^b with a even and b odd, the types differ iff ℓ_K(p) < ℓ_K(q). For independent random
primes this has probability (1 − 4^{1−v₂(K)})/3 < 1/3 (computed in §6).

(c) Call a type *squarefree* if some squarefree N with ω = 2 has it; these are the types whose height
is the smallest level minus 1. For each squarefree type t, the class of ω = 2 inputs of type t contains
both squarefree and non-squarefree N (p³q has the type of pq), and on that class the GG(𝒦) oracles can
be deleted at cost q_EQ/r + Pr[E_r], because the simulator's advice is the constant t. On every other
input the type itself certifies a square factor; §6 shows how to compute it.

*Checked:* S8 gives the exact transcript law of a fixed adaptive GG(QR) program on pq, p²q, pq² and p³q;
it is identical for all four shapes, for 6 of 6 prime pairs (the program has no EQ query, so the
simulation is exact). S12b does the same for a program using QR, QR4 and J: the laws for p²q and pq are
equal in 4 of 4 cases with ℓ₂(p) ≥ ℓ₂(q), and different in 3 of 3 cases with ℓ₂(p) < ℓ₂(q).

**Technique and calibration.** Simulating generic algorithms in groups of hidden order by ruling out
accidental equalities is standard (Shoup, EUROCRYPT 1997; Damgård–Koprowski, EUROCRYPT 2002, for groups
of unknown order; Maurer 2005; all cited from memory). The Jacobi symbol is supplied as an oracle on
purpose. In the generic *ring* model, computing the Jacobi symbol is equivalent to factoring, and so is
solving QR (Jager–Schwenk, ASIACRYPT 2009 and *J. Cryptology*; abstract checked). The authors themselves
call that a negative result about the model, because the Jacobi symbol is easy. It is a C15-type
artifact, and this model avoids it.

## 6. A quartic certificate for square factors

**Proposition 6** [proved, elementary; randomized]. Let N be odd and not a square, and let
H₂ = {h ∈ G : h² ∈ G⁴}. Put A = [J_N(h) = 1 for every h ∈ H₂] and B = [−1 ∈ G²] = QR_N(−1).

(a) A holds iff every p with odd exponent is ≡ 1 (mod 4). B holds iff every p ∣ N is ≡ 1 (mod 4).

(b) If A ∧ ¬B holds, then some p ≡ 3 (mod 4) has even exponent. So N is not squarefree, and Ω(N) ≥ 3.

(c) On N = p²q with p ≠ q, A ∧ ¬B holds iff p ≡ 3 and q ≡ 1 (mod 4). For p and q independent uniform
primes in [X, 2X], this has probability tending to 1/4.

*Test.* B takes one QR query. For A, draw t elements of H₂ by rejection sampling (a uniform unit h is kept
if QR4(h²) = 1; the acceptance rate is 2^{−#{p ∣ N : p ≡ 1 (mod 4)}}) and check J on each. If A fails, J is
a non-trivial character on H₂, so each sample exposes it with probability 1/2. The certificate is
therefore one-sided. When it fires, N has a square factor, except with probability 2^{−t}, and it fires
on a squarefree N only with probability at most 2^{−t}. The cost is O(t·2^ω) QR4 queries plus one QR
query.

*Proof.* By Theorem 1 (k = 2 and k = 4 are coprime to N), membership in G² and in G⁴ is decided prime by
prime, and G/G⁴ ≅ ⊕_{p∣N} C_p with C_p = ℤ/gcd(4, p − 1). H₂ is the preimage of the 2-torsion
⊕_p C_p[2]. On the p-component, J restricts to χ_p^{e_p}, where χ_p(x) = (−1)^x on C_p. If p ≡ 1 (mod 4),
then C_p = ℤ/4 and C_p[2] = 2ℤ/4, on which χ_p is trivial. If p ≡ 3 (mod 4), then C_p = C_p[2] = ℤ/2, on
which χ_p is not trivial. So J is trivial on H₂ iff no odd-exponent prime is ≡ 3 (mod 4). B is the
Legendre condition (−1/p) = 1 at every p. For (b): if N is squarefree, every exponent is odd, so A implies
B. For (c): use (a), and the prime number theorem in arithmetic progressions modulo the fixed modulus 4
for the density (in range, A.4). ∎

**The 2^j version** [proved, elementary; randomized]. Fix j ≥ 2 and write ℓ = ℓ_j. Let
m* = min_{p∣N} ℓ(p) and h = min_{e_p odd} ℓ(p) − 1, the height of J (Cor 5.2). In the real model m* comes
from constants: −1 ∈ G^{2^i} iff every p has v₂(p − 1) ≥ i + 1, so
m* = 1 + #{1 ≤ i ≤ j − 1 : −1 ∈ G^{2^i}}. The height h is the largest i such that J is trivial on
{x : x^{2^i} ∈ G^{2^j}}, which is tested by sampling as above. The certificate fires iff h ≥ m*.

It never fires on squarefree N, where h = m* − 1. On N = p²q it fires iff ℓ(p) < ℓ(q). For independent
random primes, Pr[ℓ(p) = i] → 2^{−i} for i < j and Pr[ℓ(q) > i] → 2^{−i}, so the firing probability tends
to Σ_{i=1}^{j−1} 4^{−i} = (1 − 4^{1−j})/3: 1/4 at j = 2, 5/16 at j = 3, and 1/3 in the limit. A generic
algorithm can read m* without the constant −1, from the densities
Pr[x ∈ G^{2^i}] = 2^{−Σ_p min(i, ℓ(p))}, at a cost of 2^{O(jω)} samples. By Corollary 5.3, these
certificates are all that generic residuosity with exponents coprime to N can give.

*Checked:* S11a is exhaustive over odd N < 2500 with ω ≥ 2: A and B match (a) for every N, the
certificate never fires on a squarefree N, and it fires on 56 of the 210 non-squarefree N. S11b uses
60-bit inputs and plays the oracles from the factors: the certificate fires on 0 of 400 balanced pq and
on 112 of 400 random p²q (expected 100 ± 9), matching (c) on every input.

Being 3 (mod 4) is exactly what makes a square prime visible here. When the squared prime p is ≡ 1
(mod 4), and more generally when ℓ(p) ≥ ℓ(q), no generic residuosity certificate exists (Cor 5.3). That
case is the real-model question.

## 7. Calibrations

**Remark 7.1 (λ′: radical-invariant, yet informative)** [proved, elementary; calibration].
λ′(N) = lcm_{p∣N}(p − 1) depends only on rad N, as QR does. If N is squarefree, λ(N) = λ′(N), so
x^{λ′(N)} = 1 for every unit. If p² ∣ N and p ∤ λ′(N), the cyclic factor C_{p^{e−1}} of (ℤ/p^e)^× is not
killed, and x^{λ′(N)} ≠ 1 for at least a fraction 1 − 1/p of the units. So, given λ′(N), SQUAREFREE is
decided (randomized, one-sided) on every N without a cross-divisibility p² ∣ N, p ∣ λ′(N). S7 checks
this on all 1396 odd N < 3000 in that slice; 100 N lie off it. The lesson: radical invariance of an
oracle's answers is not a barrier when the answers are integers fed back into arithmetic mod N. This is
calibration only. On squarefree N, λ′ = λ, and λ factors N by Miller's method, so a λ′ oracle is
factoring-strength there. Landau (*Information and Computation*, 1988; zbMATH 0661.10007) studies this
function and conjectures that the square part θ(N) = ∏ p^{e−1} does not reduce to λ′. S7 is consistent
with that, since it decides only θ(N) = 1, and only off the cross-divisibility set.

**Proposition 7.2 (NR on powers is a divisibility oracle)** [proved, elementary]. Let o(x) be the order of
x in G/G^N. Then x^k ∈ G^N iff o(x) ∣ k. Since G/G^N ≅ ⊕_{p^e∥N} ℤ/(p^{e−1}·gcd(N, p − 1)), o(x) divides
L = lcm_p p^{e−1}·gcd(N, p − 1), L ∣ N, and L = 1 iff gcd(N, φ(N)) = 1. So NR, asked about powers of one
element, answers "does the hidden divisor o(x) of N divide k?". For non-squarefree N the factor p^{e−1}
is visible (Theorem 1 fails for k = N). For p²q with gcd(N, (p − 1)(q − 1)) = 1, a random x has o(x) = p
with probability 1 − 1/p. This matches the referee's reading of K1d: NR decides membership in the slice
gcd(N, φ(N)) = 1 (given Bach), and a "yes" certifies squarefreeness. Extracting o(x) itself from
divisibility queries would factor N, and no method for that is known (information present, extraction
open). *Checked:* S6, all 225 odd composite N < 700.

**Remark 7.3 (QR at the modulus N²)** [proved, elementary]. For a unit u mod N, N·u is a square mod N²
only if N is a perfect square: from x² = N(u + Nt), every v_p(N) = v_p(x²) is even. So QR at N² on the
non-units N·u sees only perfect squares (S9, all 79 odd N < 160). Moving to the modulus N² does not by
itself expose p² ∣ N through QR.

## 8. The sample model, and the wording of K1c

K1c states that the law of (J(a), QR(a)) for a uniform unit a is the same on pq and p²q, and the referee
confirms it. That is exact, and in the present terms it is Corollary 5.1 for a single generic query. K1c
then says: "no algorithm that uses QR only through independent samples (a, Jacobi(a), QR(a)) can detect a
square factor". *As worded, this would imply SQUAREFREE ∉ BPP (A.6, C17):* an algorithm can ignore the
samples, and it sees a and N. What holds is the following.

- **Without a** [proved, exact]. Samples of (J(a), QR(a)) have a law determined by ω(N) and by whether N
  is a square. So they can be deleted from any algorithm, given ω(N).
- **With a visible, ω = 2** [proved, conditional on QRA; standard hybrid argument]. Assume that, given N
  and one J = +1 non-residue z, uniform squares are computationally indistinguishable from uniform
  elements of zG² (the quadratic residuosity assumption of Goldwasser and Micali, extended to moduli
  p^a q^b). Then the following simulator, which needs only N, produces samples computationally
  indistinguishable from real ones. With
  probability 1/2 it outputs a uniform unit with J = −1 and label 0. With probability 1/4 it outputs a
  uniform square with label 1. With probability 1/4 it outputs a uniform unit with J = +1 and label 0.
  The hybrid argument uses z to produce the real J = +1 non-residues. So sample-model algorithms can be
  deleted under QRA. This is again elimination, not a separation.

A note to this effect is added to K1c in `ideas/rerun-complexity.md` in the same PR.

## 9. A probe of cheap statistics (scoped null)

In the real model, QR and J at small integers give the values of all three characters of Prop 4 on
[1, X], up to swapping the two unmarked ones, with O(X) queries. QR(a·b₀), for a fixed b₀ with
J(b₀) = −1, says whether the unmarked characters agree at a and at b₀. If the character with composite
conductor looked different on short intervals, that would mark it. The probe plays the oracles from known
factors. It asks how often J's statistic is the largest or smallest of the three, for each of three
statistics: the least prime non-residue, |Σ_{a≤X} χ(a)|/√X, and the lag-1 autocorrelation over [1, X].
It compares pq with p²q at X = 4000, using 150 moduli per class at about 40 bits (S10a; p²q primes of
13 bits, so conductors near 2X) and 200 moduli per class at about 72 bits (S10b; all conductors ≫ X). All
twelve differences are within 1.5 standard errors (`checks.out`). "J smallest" for the least non-residue
is 0 in both classes by construction: J = χ₁χ₂ cannot have a smaller least non-residue than both χ₁ and
χ₂.

**[empirical, null]** within these statistics, sizes and sample counts. This is the expected behavior of
characters whose conductor is far above X.

## 10. Verdict and next steps

**SQUAREFREE ≤ QR: open in the real model.** The coordinator's question also asked about Ω and about
SEMIPRIME without a squarefree promise. Relative to QR, both reduce to SQUAREFREE on ω = 2 inputs
(Prop 4(c)), so they have the same status. In the generic group model the answer is no, in the
elimination sense, for QR together with any residuosity exponents coprime to N, except on the
min-level-discrepancy inputs, where a one-sided certificate exists (Thm 5, Cor 5.3, Prop 6). A
real-model reduction would have to use one of the following.

1. **Constants and addition.** These mean QR asked about ring expressions f(a) in sampled elements. When
   f has bounded degree and coefficients independent of N, Weil's bound should make the joint law of the
   answers depend only on ω and on how f factors mod each p ∣ N, up to O(deg·2^{O(ω)}/√p_min). How f
   factors mod p is a property of p, the same in p²q and pq. So such queries could see a square factor
   only through coefficients that factor differently modulo a prime with even exponent [sketch, not
   reviewed].
2. **Polynomial expressions in N.** These cannot help: QR(F(N)) = QR(F(0)), since F(N) ≡ F(0) (mod N)
   (checklist §C).
3. **Integer operations on N that are not ring operations mod N** (floor of roots, bits, sizes).
   Nothing is known. Heuristically, QR of such quantities behaves like QR of random residues.

**Next steps**, cheapest first:

1. Prove item 1 for bounded-degree ring expressions with coefficients independent of N. That turns K1c's
   "predicted null" into a theorem in a stated model; then ask what N-dependent coefficients can add,
   given item 2.
2. The real-model reach of the 2-power hierarchy beyond 1/3: constants other than −1 (QR4 at small
   primes reads quartic symbols). The generic ceiling does not cover constants.
3. The conductor of J on ω = 2. Any classical way to decide whether the Jacobi character mod N is
   primitive settles SEMIPRIME relative to QR. Compare `dickson-signs.md` Problem 5.1.
4. Prior art (A.9) for Prop 6, Cor 5.2 and the 1/3 ceiling, and the Adleman–McCurley open-problem lists
   for squarefreeness.

## 11. Checklist notes

- **A.1 (exact statements).** GG(𝒦) is defined operation by operation, with the error term
  q_EQ/r + Pr[E_r] and the prime r named. The densities in Prop 6 name the input distribution: independent
  uniform primes in [X, 2X], X → ∞.
- **A.2 (information is not computation).** Thm 2, Cor 2.1 and Prop 3 are information statements and are
  labeled so. Thm 5 is computational: the simulator runs in polynomial time.
- **A.3 and C15 (restricted models).** QO fails C15 and is labeled RESTRICTED. GG passes C15, because N is
  explicit. Every GG result carries "model GG" here and in SYNTHESIS.
- **A.4 (ranges).** The only analytic input is the prime number theorem in arithmetic progressions modulo
  a fixed 2^j, used for the densities 1/4 and (1 − 4^{1−j})/3. No GRH is used. K1a's O(1)-query
  [ω = 2] decision is randomized.
- **A.5, C11, C12 (simulation).** Thm 5 is a coupling with an explicit bound, not a match of
  distributions. The simulator runs 𝒜 itself, so 𝒜's own public checks (primality, perfect powers) are
  reproduced exactly.
- **A.6, C17 (elimination versus separation).** Cors 5.1 and 5.3 and §8 are eliminations. The K1c
  sentence is flagged (§8).
- **A.7 (dependencies).** K1a is used only in its corrected form ([ω = 2] with O(1) queries). K1d is used
  only as slice membership. Pell-freeness is not used.
- **A.8 (classifications).** The type classification rests on Lemma 5.0, proved for all elements of
  order 2, together with the product decomposition of Aut. The degenerate cases are handled separately:
  N a square (J̄ = 0) and ω = 1 (prime powers, polynomial time).
- **A.9 (prior art).** See §12. Novelty of Prop 6, Cor 5.2 and the 1/3 ceiling is not checked.
- **C7 (Ω versus ω).** SEMIPRIME stays Ω = 2 throughout. Prop 4(c) is stated on ω = 2 with the p² case
  separate.
- **C16 (simulator given N).** Discussed after Thm 5: the simulator must answer oracle queries without
  the oracle, and the corollaries fail for NR.

## 12. Prior art

- The generic-simulation technique: Shoup (EUROCRYPT 1997); Damgård and Koprowski (EUROCRYPT 2002),
  for groups of unknown order; Maurer (2005). All cited from memory.
- Jager and Schwenk, "On the analysis of cryptographic assumptions in the generic ring model"
  (ASIACRYPT 2009; *J. Cryptology*). In the generic ring model, computing the Jacobi symbol and solving QR
  are each equivalent to factoring (abstract checked). See also their eprint 2008/482: subset-membership
  problems, including QR, are generically equivalent to factoring.
- Li, Peng, Du and Suter, *Sci. Rep.* 2 (2012) 260, arXiv:1108.5848: an efficient quantum algorithm for
  the square-free decomposition (title and listing checked).
- Landau, "Some remarks on computing the square parts of integers", *Information and Computation*
  (1988), zbMATH 0661.10007. From the review: θ reduces to φ and to λ; λ′ reduces to λ; λ reduces to θ
  together with λ′; and it is conjectured that θ does not reduce to λ′.
- Gauss sums of induced characters: Montgomery and Vaughan, Thm 9.10 (from memory). Ramanujan sums:
  standard.
- The unit-group decomposition behind Theorem 1 is standard commutative algebra. Its use as an oracle
  statement makes the K1c observation exact.

## 13. Reproduction

```
python3 work/squarefree-qr/checks.py           # 16/16 checks, about 52 s (S10 is informational)
python3 work/squarefree-qr/checks.py --quick   # smaller ranges, about 45 s
python3 audit/counterexamples.py               # 14/14
```
