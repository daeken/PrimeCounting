# Cube factors and fixed prime powers: is p^k ∣ N easier to see when k > 2?

Thread "Look at determining cubefree properties", 2026-11-30. Sera's question: *it feels easier to find
distinctive patterns in numbers with a prime factor to a power above 2, and a test for any one such power
would be interesting.* The coordinator's brief: is CUBEFREE easier than SQUAREFREE relative to QR, quartic
and cubic residuosity and permutation signs; is there a cubic analogue of the quartic certificate of
[`squarefree-qr.md`](squarefree-qr.md) (PR #56); does either problem reduce to the other; what does
CUBEFREE give for Ω ≤ 3; and, anchored on Boneh–Durfee–Howgrave-Graham (1999), where the lattice method for
N = p^r q breaks for fixed r and whether a decision version survives. Labels follow `SYNTHESIS.md` §0.
`python3 audit/counterexamples.py` passed 14/14 before anything here was labeled, and §9 goes through
[`REVIEW_CHECKLIST.md`](../REVIEW_CHECKLIST.md).

Reproduction: [`cubefree/checks.py`](cubefree/checks.py) (standard library, 17/17 checks in about 30 s;
output in [`cubefree/checks.out`](cubefree/checks.out)) and [`cubefree/bdh_lattice.py`](cubefree/bdh_lattice.py)
(needs `fpylll`; about 75 s; output in [`cubefree/bdh_lattice.out`](cubefree/bdh_lattice.out)).

> **Bottom line.**
>
> 1. **In the worst case no fixed power is easier than squares.** N is squarefree iff N^{k−1} is k-free,
>    so a polynomial-time test for "some p^k ∣ N", for any single fixed k ≥ 2, would put SQUAREFREE in P.
>    Testing for a prime to exactly the k-th power is at least as hard as testing whether N is squarefull
>    (Prop 1.1) **[proved, elementary]**.
> 2. **For exponential algorithms the intuition is right: the exponent drops like 1/(4k).** All p with
>    p^k ∣ N are found deterministically in time N^{1/(4k)+o(1)} (Harvey–Hittmeir 2022): squares N^{1/8},
>    cubes N^{1/12}. Balanced p^k q costs N^{1/(k+1)²}, and the method becomes polynomial when k grows like
>    log p (BDH). For fixed k the lattice must be handed the top 1/(k+1) of p's bits. Our lattice runs match
>    the predicted bound to within one bit for k = 1, …, 6. Without that hint the BDH lattice is diagonal,
>    and its decision signal (a sublattice of smaller covolume) appears only at the right hint. So inside
>    this lattice family the decision costs as much as the search (§2) **[known; checked; restricted to BDH
>    lattices]**.
> 3. **The cube information is cheaply present and not known to be extractable.** The cubic residue symbol
>    (·/N)₃ on (ℤ[ζ]/N)^× is computable without factoring. Its conductor is c₃(N) = ∏_{3∤v_p(N)} p, and N is
>    cubefree iff N ∣ c₃(N)². On (ℤ/N)^× the symbol is identically 1. Computing c₃(N) is the squarefree
>    decomposition problem again (Thm 3.1, Prop 1.3) **[proved, elementary]**.
> 4. **A cubic certificate, the analogue of the quartic one.** Let A₃ say that the cubic symbol is trivial
>    on {h : h³ is a ninth power}, and B₃ that ζ is a cube. Then A₃ ∧ ¬B₃ certifies a cube factor. It never
>    fires on cubefree N, and it fires on p³q exactly when p ≢ ±1 and q ≡ ±1 (mod 9), which is 2/9 of random
>    p³q. The 3-power hierarchy reaches 1/4, which is the ceiling for generic cubic residuosity (§4)
>    **[proved, model GG₃; randomized, one-sided]**.
> 5. **In the residuosity models cubes are less visible than squares.** For a prime ℓ the generic ceiling
>    on p^ℓ q is 1/(ℓ+1): 1/3 for squares, 1/4 for cubes, 1/6 for fifth powers. An exponent with several
>    small prime factors is the most visible: 1/2 for p⁶q. With any finite family of symbols of orders
>    dividing L, pq and p^{1+L}q have the same type, so neither SQUAREFREE nor CUBEFREE is decided
>    generically. QR and quartic residuosity are blind to p³ against p (PR #56), and cubic symbols are
>    blind to p⁴ against p **[proved, model GG]**. Permutation signs see exponents only mod 2, and no
>    "cubic sign" exists (§6).
> 6. **Ω ≤ 3.** Relative to QR, [Ω = 3] and [Ω ≤ 3] reduce to CUBEFREE. On ω = 2 inputs CUBEFREE reduces
>    back to [Ω = 3], one level above PR #56's "SEMIPRIME ≡ SQUAREFREE on ω = 2" (Prop 5.1)
>    **[proved, elementary]**.
> 7. **The analytic route that works for squares does not carry over.** Squarefreeness says that one
>    conductor is as large as possible (c₂(N) = N), which Booker–Hiary–Keating certify under GRH.
>    Cubefreeness is c₃(N)² = N·c₂(N). After trial division to y, a lower bound on c₃ certifies it only
>    for cubefree N whose square part is below y³, so covering every p²q needs y ≥ N^{1/7} (Prop 7.1)
>    **[proved, elementary]**. Mulder's class-group algorithm computes the squarefree decomposition in
>    heuristic subexponential time, and that decides CUBEFREE too.
>
> **On the intuition.** It holds for size-based methods. A larger exponent makes p^k a larger divisor of
> N, and lattice methods feed on size. It fails for congruence-based methods: residue symbols and signs
> see v_p only modulo a fixed ℓ, and that does not grow with the exponent. It fails in the worst case for
> every single fixed exponent. Still open: CUBEFREE ≤ SQUAREFREE; the real-model case where the cubed
> prime's 3-adic level is at least the other primes' levels; and whether anything tells balanced p³q from
> pq in polynomial time (§10).

## Notation and models

- N = ∏ p^{v_p} and n = log₂N. rad N = ∏_{p∣N} p. For m ≥ 2, c_m(N) = ∏_{m∤v_p} p and
  F_m(N) = ∏ p^{v_p mod m}. So c₂(N) = core N, the product of the primes with odd exponent.
- Free_k(N) = [v_p < k for every p]. Free₂ is SQUAREFREE (SQF), Free₃ is CUBEFREE (CF).
  Exact_k(N) = [some v_p = k]. SQUAREFULL(N) = [every v_p ≥ 2]. T_k(N) = [Ω(N) = k].
- ζ = e^{2πi/3}. It is written ζ, not ω, because ω(N) is the number of distinct prime factors. ℤ[ζ] is the
  ring of Eisenstein integers, a Euclidean domain; α ∈ ℤ[ζ] is *primary* if α ≡ 2 (mod 3) (Ireland–Rosen
  ch. 9). For gcd(N, 3) = 1, G = (ℤ[ζ]/N)^× and J(α) = (α/N)₃ is the cubic Jacobi symbol: the product of
  the cubic residue symbols (α/𝔭)₃ over the prime ideals 𝔭 ∣ N, with multiplicity.
- **3-adic level.** For a prime p ≠ 3 and 𝔭 ∣ p in ℤ[ζ], ℓ(p) = v₃(N𝔭 − 1). That is v₃(p − 1) for
  p ≡ 1 (mod 3) and v₃(p² − 1) = v₃(p + 1) for p ≡ 2 (mod 3). Also ℓ(p) ≥ 2 iff p ≡ ±1 (mod 9). For a
  prime ℓ′ and f the order of p mod ℓ′, the ℓ′-level is v_{ℓ′}(p^f − 1); for ℓ′ = 2 this is v₂(p − 1), the
  level of PR #56.
- **Models.** R (real): a randomized polynomial-time algorithm gets N and may query an oracle on anything
  it computes. GG₃(𝒦) (generic group): defined in §4. BDH: the lattice family of §2. Every oracle statement
  is an upper bound or an elimination inside a stated model, never a separation (checklist A.6, C17).

## 1. Reductions: every fixed power is at least as hard as squares

**Proposition 1.1 (powering)** [proved, elementary]. Let k, l ≥ 2 and j ≥ 1.

(a) Free_k(N) = Free_l(N^j) for every N iff j(k − 1) < l ≤ jk. In particular SQF(N) = Free_k(N^{k−1})
for every k ≥ 2, and SQF(N) = CF(N²).

(b) A power map takes Free_k to Free_l iff ⌈l/k⌉ ≤ ⌊(l − 1)/(k − 1)⌋. This holds for every
l ≥ (k − 1)² + 1, and never for l < k. SQUAREFREE reaches every l. CUBEFREE reaches every l ≥ 3 except
l = 4. Free₄ misses l = 5, 6, 9. No power map goes from CUBEFREE to SQUAREFREE.

(c) Exact_k(N^k) = ¬SQUAREFULL(N).

*Proof.* v_p(N^j) = j·v_p, and j·v ≤ l − 1 iff v ≤ ⌊(l − 1)/j⌋, so the two predicates agree on every
N iff ⌊(l − 1)/j⌋ = k − 1. Every exponent v ≥ 1 occurs, so the condition is also necessary. (b) solves (a)
for j. (c): k·v = k iff v = 1. ∎ *Checked:* R1, R3, and R2 (every (k, l, j) with k ≤ 6, l ≤ 12, j ≤ 6 that
exponents up to 11 can test, on all N < 20,000: the 28 predicted triples hold and the 285 others fail).

So a polynomial-time test for p^k ∣ N, for any one fixed k, decides SQUAREFREE in polynomial time, and
no such algorithm is known (Gu–Martin 2018: "we do not know any polynomial-time algorithm for testing
squarefreeness"; Booker–Hiary–Keating 2015; listed as open by Adleman–McCurley 1994 according to
Lowry-Duda 2025, not checked against the original). A test for "some prime to exactly the k-th power" is
at least as hard as SQUAREFULL, which is not known to be in P either. Booker–Hiary–Keating prove, under
GRH, that particular RSA challenge numbers are not squarefull. Promise problems such as "balanced p³q
or balanced pq?" are not covered: powering does not preserve the promise, and no reduction from SQUAREFREE
to them is known. The reductions are worst-case equivalences and say nothing about which instances are
hard (compare the A12 approximation remark in `SYNTHESIS.md` §1).

**Proposition 1.2 (criteria)** [proved, elementary].
CF(N) ⟺ F₃(N) = N ⟺ N ∣ c₃(N)² ⟺ N·c₂(N) = c₃(N)². In general N·c₂(N)/c₃(N)² = ∏ p^{δ(v_p)} with
δ(v) = v + [v odd] − 2[3 ∤ v]. So δ(1) = δ(2) = 0, δ(v) ≥ 2 for v ≥ 3, and c₃(N)² ≤ N·c₂(N) always.
More generally, Free_k(N) ⟺ N ∣ c_m(N)^{k−1} for every m ≥ k.

*Proof.* Compare exponents prime by prime: v ≤ 2·[3 ∤ v] iff v ∈ {1, 2}. δ(3) = 4, δ(4) = 2, and
δ(v) ≥ v − 2 ≥ 2 for v ≥ 4. For the last claim with v ≤ k − 1 < m, m ∤ v and the bound k − 1 ≥ v holds.
With v ≥ k the right side has exponent 0 or k − 1, both below v. ∎ *Checked:* R4, R5.

**Proposition 1.3 (the search problems coincide)** [proved, elementary]. These search problems are
polynomial-time equivalent: compute c₂(N) = core N; compute c₃(N); compute the squarefree decomposition
N = ∏_i m_i^i (m_i squarefree and pairwise coprime). Each one decides SQF, CF and every Free_k.

*Proof.* The decomposition gives c₂ and c₃ directly. From c₂: N = c₂·s², and recursing on s reads the
exponents in binary. From c₃: c₃(M·c₃(M)) is the product of the p with v_p ≡ 1 (mod 3), since such v_p
become v_p + 1 ≡ 2 and the others become ≡ 0. The rest of c₃(M) has v_p ≡ 2. Dividing these out leaves a
cube, and recursing on its cube root reads the exponents in base 3. Either recursion has at most log₂N
levels. A coprime-base refinement of the layers (Bach–Driscoll–Shallit) gives the decomposition. ∎
*Checked:* R6 runs both recursions with oracles played from the factors, on every N < 20,000.

So SQF ≤ CF ≤ (the common search problem), and neither arrow is known to reverse. Mulder (arXiv 2308.06130,
2023) computes the squarefree decomposition in heuristic expected time L_N[1/2] using class groups, under
conjectural assumptions (his Assumptions 3.4). With Prop 1.3, a logarithmic number of calls decides
CUBEFREE in the same heuristic time. Nothing better is known for CUBEFREE than for SQUAREFREE.

## 2. Exponential algorithms, and where the lattice method breaks

**Best known algorithms** (deterministic, up to N^{o(1)} factors) **[known]**.

| k | Pollard–Strassen | Harvey–Hittmeir: all p with p^k ∣ N | balanced p^k q (BDH) | Hales–Hiary: k-free proof |
|---|---|---|---|---|
| 2 | N^{1/6} | N^{1/8} | N^{1/9} | N^{1/4} |
| 3 | N^{1/8} | N^{1/12} | N^{1/16} | N^{1/5} |
| 4 | N^{1/10} | N^{1/16} | N^{1/25} | N^{1/6} |
| k | N^{1/(2(k+1))} | N^{1/(4k)} | N^{1/(k+1)²} | N^{1/(k+2)} |

- Pollard–Strassen finds all prime factors up to B in B^{1/2+o(1)}. Take B = N^{1/(k+1)} and let M be the
  cofactor left after removing them. If p^k ∣ M, then p > B and M/p^k < N/B^k = B, while every prime factor
  of M exceeds B; so M is a power of p. Hence Pollard–Strassen up to N^{1/(k+1)}, followed by a
  perfect-power test on M, decides Free_k.
- Harvey–Hittmeir, *A deterministic algorithm for finding r-power divisors*, Res. Number Theory 8 (2022),
  no. 94 (ANTS XV; arXiv 2202.12401), Thm 1.1: given N and r ≤ lg N, list every p with p^r ∣ N in time
  O(N^{1/(4r)}(lg N)^{10+ε}/r³). The abstract states squarefreeness in O(N^{1/8+ε}) and calls
  Pollard–Strassen's N^{1/6+ε} the previous best rigorous bound. The worst case is p ≈ N^{1/(2r)},
  q ≈ N^{1/2}, because the cost is N^{θ(1−θ)/r} with θ = log(p^r)/log N. Remark 3.5 gives N^{1/(r+1)²} for
  balanced p and q. Their attempt to bring in the ideas of the N^{1/5} factoring algorithm was "so far
  unsuccessful". Gao–Feng–Hu–Pan (arXiv 2512.19076, Dec 2025) improve only the logarithmic factors.
- Boneh–Durfee–Howgrave-Graham, *Factoring N = p^r q for large r*, CRYPTO '99, LNCS 1666: polynomial time
  when r is close to log p, and faster than ECM when r is close to √(log p). Coron–Faugère–Renault–Zeitoun,
  CT-RSA 2016 (ePrint 2015/071): N = p^r q^s in polynomial time when r or s is at least (log p)³.
- Hales–Hiary (arXiv 2209.15586), Thm 3.1: a Lehman-type algorithm that returns a factor or proves N is
  r-power free in N^{1/(r+2)+o(1)}. It is included as the only explicitly decision-form algorithm we
  found, and it is slower.

CUBEFREE therefore has a better known exponent than SQUAREFREE (1/12 against 1/8), although SQF(N) = CF(N²).
There is no contradiction: running the N^{1/12} algorithm on N² costs N^{1/6}.

### 2.1 Where BDH breaks for fixed r

Given a hint P with |p − P| < X, the polynomial f(x) = (P + x)^r has the root x₀ = p − P modulo p^r, a
divisor of N of size N^β with β = r·log p / log N. Coppersmith's method in the form of Howgrave-Graham
and May finds every root with |x₀| ≤ N^{β²/r}. For balanced p and q, β = r/(r + 1) and
X = N^{r/(r+1)²} = p^{r/(r+1)}. The lattice recovers the low r/(r + 1) of p's bits, so the top 1/(r + 1)
must be guessed. That is p^{1/(r+1)} = N^{1/(r+1)²} hints. Without a hint the root we need is p itself, of
size N^{1/(r+1)}, which exceeds N^{r/(r+1)²} by exactly that factor. The search is polynomial only when the
hint has O(log n) bits, i.e. when r is about log p / log n or more.

**Experiment 2.1** [checked]. `bdh_lattice.py` builds the lattice spanned by
g_s(x) = N^{max(0, m−⌊s/r⌋)}(P + x)^s, s < n. This is BDH's basis N^{m−k}x^i f(x)^k up to a unimodular
change of basis. It reduces the lattice with fpylll and finds the integer roots of the first vector modulo
a prime Q > 2X, so x₀ is never used. p and q are 64-bit primes and N = p^r q. Three trials per point; u is
the largest number of unknown low bits recovered in every trial.

| r | m | dim n | u found | u predicted (m, n) | u asymptotic | hint bits | hint/b | 1/(r+1) |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 20 | 29 | 30 | 32.0 | 35 | 0.547 | 0.500 |
| 2 | 8 | 25 | 38 | 39 | 42.7 | 26 | 0.406 | 0.333 |
| 3 | 7 | 30 | 42 | 43 | 48.0 | 22 | 0.344 | 0.250 |
| 4 | 6 | 34 | 44 | 45 | 51.2 | 20 | 0.312 | 0.200 |
| 5 | 6 | 38 | 45 | 46 | 53.3 | 19 | 0.297 | 0.167 |
| 6 | 5 | 38 | 45 | 46 | 54.9 | 19 | 0.297 | 0.143 |

The prediction is the Howgrave-Graham condition det(L)^{1/n} < p^{rm}/√n with the LLL factor ignored.
The measured u sits one bit below it in every row. At fixed dimension the finite-(m, n) bound,
about r(m − 1)/((r + 1)m − 1) of p's bits, approaches r/(r + 1) slowly. The asymptotic hint fraction
1/(r + 1) needs dimension growing like (r + 1)m.

### 2.2 Is there a decision version without the hint?

**Observation 2.2** [proved, elementary; restricted to BDH-type lattices]. (a) With no hint (P = 0) the
basis is diag(N^{max(0, m−⌊s/r⌋)}X^s). LLL returns it unchanged, and its vectors are the polynomials
N^a x^s, whose only root is 0. The hint-free lattice therefore carries no information about p.
(b) With a hint in range there is a decision signal. The lattice polynomials that vanish at x₀ over ℤ
form a sublattice L₀ of rank n − 1 with det(L₀) ≤ det(L)·√n/p^{rm}. Hence det(L₀)^{1/(n−1)} <
det(L)^{1/n} whenever det(L)^{1/n}·√n < p^{rm}, which is the condition that makes the method work.

*Proof of (b).* g ↦ g(x₀)/p^{rm} is an integer-valued linear functional φ on L. Written on coefficient
vectors of g(xX) it is v ↦ ⟨v, w⟩/p^{rm} with w_i = (x₀/X)^i, so ‖w‖ ≤ √n. For a primitive dual vector y,
det(L ∩ y^⊥) = det(L)·‖y‖, and φ is c times a primitive one with c ≥ 1, so det(L₀) ≤ det(L)·√n/p^{rm}.
Let D = det(L)^{1/n}. Then det(L₀)^{1/(n−1)} ≤ D·(D√n/p^{rm})^{1/(n−1)}, which is below D iff D√n < p^{rm}. ∎

*Checked:* r = 3, b = 64, n = 22, eight trials. log₂‖b₁‖ − log₂ det(L)^{1/n} is −0.70 (range −1.01 to
−0.54) with the correct hint, +0.38 with a wrong hint on the same N, and +0.32 on random N. The separation
is 0.62 bits. The signal appears exactly where the search succeeds, so inside this family deciding
p^r ∣ N costs as much as finding p. A hint-free method would need a known polynomial with a root, modulo
p^r or another large divisor, inside Coppersmith's range N^{β²/deg}. The polynomial x^r, with root p,
misses that range by the factor N^{1/(r+1)²}. This is a statement about one lattice family and nothing
more (A.3).

## 3. What the cubic residue symbol knows

The cubic symbol J(α) = (α/N)₃ is computed without factoring N by Euclid's algorithm in ℤ[ζ], cubic
reciprocity for primary arguments, and the supplements for ζ and 1 − ζ. Damgård–Frandsen (BRICS RS-03-8,
2003) do it in O(n²) bit operations. [`cubefree/eis.py`](cubefree/eis.py) implements the textbook version,
and S1 checks it against the factorization-based definition on 11,997 small cases and 200 cases with N up
to about 100 bits, with no mismatch.

**Rational arguments see nothing** [proved, elementary]. For a ∈ ℤ coprime to N, (a/N)₃ = 1. For a split
p = 𝔭𝔭̄, (a/𝔭̄)₃ is the complex conjugate of (a/𝔭)₃, so their product is 1. For an inert p,
a^{(p²−1)/3} = (a^{p−1})^{(p+1)/3} = 1. So the cubic symbol carries nothing on (ℤ/N)^×. Everything it knows
lives on (ℤ[ζ]/N)^×, a ring that also contains √−3 mod N.

**Theorem 3.1 (conductor)** [proved, elementary]. J is a character of G = (ℤ[ζ]/N)^× of order dividing 3.
On the 𝔭-component it is χ_𝔭^{v_p}, with χ_𝔭 = (·/𝔭)₃ of order exactly 3. Consequently J factors through
(ℤ[ζ]/M)^× for a divisor M ∣ N iff c₃(N) ∣ M. Its conductor among rational divisors of N is c₃(N), and by
Prop 1.2 the function J determines whether N is cubefree.

*Proof.* The symbol is multiplicative in the modulus, and χ_𝔭^v is trivial iff 3 ∣ v. If p ∣ N, p ∤ M
and 3 ∤ v_p, then by CRT some x ≡ 1 (mod M) has χ_𝔭(x) ≠ 1, so J is non-trivial on {x ≡ 1 (mod M)}. ∎
*Checked:* S2 (brute force over all 105 N < 160 prime to 3) and S3. On 20 prime pairs the cubic symbol tells
pq from p³q, which the Jacobi symbol cannot (PR #56 Thm 2), and it agrees on pq and p⁴q.

**Proposition 3.2 (the hidden pure cubic field)** [proved, classical]. Let ℓ ≡ 1 (mod 3) be a prime not
dividing 3N, and π a primary prime of norm ℓ. By cubic reciprocity J(π) = (N/π)₃, and (N/π)₃ = 1 iff N is
a cube mod ℓ, iff ℓ splits completely in ℚ(∛N). The field ℚ(∛N) depends only on the cube class of N. For
N = ab²c³ with a, b squarefree and coprime, its discriminant is −27(ab)² or −3(ab)² (Dedekind), and
ab = c₃(N) because N is prime to 3. So c₃(N) is the conductor of a hidden pure cubic field, the analogue of PR #56's
hidden quadratic field ℚ(√±core N). *Checked:* S4, 1010 random (N, ℓ) pairs with no failure.

**Information against extraction (A.2).** At a fixed small ℓ, J(π_ℓ) is a function of N mod ℓ and needs no
symbol at all (C13). The information about c₃(N) is in J's values at arguments of size comparable to N.
There, as a function, J determines c₃(N) and hence CUBEFREE. Reading c₃(N) off from point evaluations is
the search problem of Prop 1.3, and no method for it is known. The same holds for the Jacobi symbol and
core N.

## 4. The generic group model: what cubic residuosity can certify

**Model GG₃(𝒦).** This is the model of PR #56 §5 with G = (ℤ[ζ]/N)^× for N prime to 3. The algorithm gets
N in binary and handles to group elements, with ONE, SAMPLE, MUL, INV, POW and EQ. JAC₃(h) returns J(h),
and RES_k(h) = [h ∈ G^k] for k ∈ 𝒦. Put K = lcm(𝒦 ∪ {3}) and assume gcd(K, N) = 1. The product model
adds PR #56's group (ℤ/N)^× with its Jacobi symbol, and (ℤ[ζ_ℓ]/N)^× with the ℓ-th power residue symbol
for other primes ℓ. Those symbols are polynomial-time for fixed ℓ (de Boer–Pagano, ISSAC 2017).

**Theorem 4.1 (generic simulation)** [proved, model GG₃]. PR #56 Thm 5 holds verbatim. Its proof uses only
that G is finite abelian, that each character oracle is trivial on G^K (here because 3 ∣ K), and that
RES_k has k ∣ K. Every algorithm's view is simulated from N and the type τ(N), the isomorphism class of
(A_N = G/G^K, J̄), with error q_EQ/r + Pr[E_r], for any prime r with r ∣ |G| and r ∤ K. (Take r ∤ N. For
non-squarefree N, r = p divides |G|, and N itself is a multiple of it.) In the product model the type is
the tuple of the components' types.

**Lemma 4.2 (orbits of elements of order ℓ, ℓ an odd prime)** [proved, elementary]. In
B = ⊕_i ℤ/ℓ^{n_i}, every element of order ℓ is x = Σ_{i∈S} a_i ℓ^{n_i−1}g_i with units a_i. Its height is
min_{i∈S}(n_i − 1), and two elements of order ℓ lie in the same Aut(B)-orbit iff they have the same height.

*Proof.* Rescaling each g_i by a_i^{−1} is an automorphism, which reduces to a_i = 1. Then PR #56 Lemma 5.0
applies with 2 replaced by ℓ: for i₀ attaining the minimum, g_{i₀} ↦ g_{i₀} + Σ_{i∈S, i≠i₀} ℓ^{n_i−n_{i₀}}g_i
is an automorphism taking ℓ^{n_{i₀}−1}g_{i₀} to x. ∎

**Corollary 4.3 (type)** [proved, model GG₃]. A_N ≅ ⊕_{𝔭∣N} ℤ/gcd(K, N𝔭 − 1), one summand per prime ideal.
The 1-units (1 + 𝔭)/(1 + 𝔭^v) form a p-group and die in the quotient, since p ∤ K. On the 3-primary parts,
J̄ = Σ_{3∤v_p} v_p·χ_𝔭. So for N not a cube, τ(N) is determined by the multiset {gcd(K, N𝔭 − 1)}, which
depends only on rad N, and by

  ht(J̄) = min_{p : 3∤v_p} ℓ_K(p) − 1, where ℓ_K(p) = min(v₃(K), ℓ(p)).

*Checked:* C3 (brute force at K = 9 over all 59 N < 90 prime to 3).

**Corollary 4.4 (what generic residuosity sees of cube factors)** [proved, model GG₃]. Let N not be a cube.
Then τ(N) = τ(rad N) iff min_{3∤v_p} ℓ_K(p) = min_p ℓ_K(p). Consequently:

(a) If no exponent is divisible by 3 (pq, p²q, p⁴q, p⁵q, …), the types coincide. Cubic residuosity is
blind to squares and to fourth powers. It says nothing about SQUAREFREE, and nothing about CUBEFREE on
{pq, p⁴q}.

(b) For N = p^a q^b with 3 ∣ a and 3 ∤ b, the types differ iff ℓ_K(p) < ℓ_K(q).

(c) For each type t of a squarefree number with ω = 2, the inputs of type t include non-cubefree ones,
such as p³q with ℓ(p) ≥ ℓ(q). On that class the GG₃ oracles can be deleted at cost q_EQ/r + Pr[E_r],
because the simulator's advice is the constant t. This is an elimination inside the model, not a
separation (A.6).

**Corollary 4.5 (no finite family of symbols decides)** [proved, model GG, product version]. Fix
finitely many prime symbol orders ℓ with product L, and residuosity exponents K coprime to N. For any primes
p ≠ q not dividing 3KL, the inputs pq and p^{1+L}q have the same type: the same radical, and every
exponent prime to every ℓ. Their views are within statistical distance 2(q_EQ/r + Pr[E_r]) of each other.
So no generic algorithm with these oracles decides SQUAREFREE, CUBEFREE or Free_k for k ≤ 1 + L on those
pairs, beyond that error.

**Proposition 4.6 (the cubic certificate)** [proved, elementary; randomized, one-sided]. Let N be prime to
3 and not a cube. Put H₃ = {h ∈ G : h³ ∈ G⁹}, A₃ = [J(h) = 1 for every h ∈ H₃] and B₃ = [ζ ∈ G³].

(a) A₃ holds iff every p with 3 ∤ v_p is ≡ ±1 (mod 9). B₃ holds iff every p ∣ N is ≡ ±1 (mod 9).

(b) If A₃ ∧ ¬B₃, some p ≢ ±1 (mod 9) has 3 ∣ v_p, so p³ ∣ N. Then N is not cubefree, and since N is not a
cube, Ω(N) ≥ 4.

(c) On N = p³q with p ≠ q, both prime to 3, it fires iff p ≢ ±1 and q ≡ ±1 (mod 9). For independent
random primes this has probability tending to (2/3)(1/3) = 2/9.

*Test.* B₃ is one RES₃ query at the constant ζ. For A₃, keep a uniform unit h if RES₉(h³) holds. The
acceptance rate is 3^{−#{𝔭∣N : ℓ(𝔭) ≥ 2}} ≥ 9^{−ω(N)}. If J is non-trivial on H₃, each kept sample exposes it
with probability 2/3, so t samples leave one-sided error 3^{−t}, at a cost of O(t·9^{ω(N)}) RES₉ queries.

*Proof.* Membership in G^k for k prime to N is decided at each 𝔭 (Hensel, as in PR #56 Thm 1), and
G/G⁹ ≅ ⊕_𝔭 C_𝔭 with C_𝔭 = ℤ/gcd(9, N𝔭 − 1). H₃ is the preimage of the 3-torsion ⊕ C_𝔭[3]. If
C_𝔭 = ℤ/9, then C_𝔭[3] = 3ℤ/9, on which a character of order 3 is trivial. If C_𝔭 = ℤ/3, then χ_𝔭 is
non-trivial on C_𝔭[3] = C_𝔭, and χ_𝔭^{v_p} is trivial iff 3 ∣ v_p. B₃: ζ is a cube in 𝔽_𝔭^× iff
9 ∣ N𝔭 − 1. For (b): in a cubefree N every v_p ∈ {1, 2} is prime to 3, so A₃ forces every level to be ≥ 2,
which is B₃. For (c), the density uses Dirichlet's theorem for the fixed modulus 9, which is in range
(A.4). ∎ *Checked:* C1 is exhaustive over N < 60,000 prime to 3 with ω ≥ 2. The certificate fires on none of
the 28,448 cubefree N and on 507 of the 5,404 others, and the p³q rule holds in 1105/1105 cases. C2 plays the
oracles from the factors with sampling. It agrees with the level rule on all 737 N < 1500, 15 of which fire.
With 20-bit primes it fires on 0 of 300 pq, 0 of 300 p²q and 72 of 300 p³q (expected 67 ± 7), and agrees
with the rule on 900/900.

**The 3^j version** [proved, elementary; randomized]. Fix j ≥ 2. m* = min_p ℓ_j(p) comes from the constant:
ζ ∈ G^{3^i} iff every level is ≥ i + 1, so m* = 1 + #{1 ≤ i ≤ j − 1 : ζ ∈ G^{3^i}}. The height h is the
largest i with J trivial on {x : x^{3^i} ∈ G^{3^j}}, tested by sampling as above. The certificate fires iff
h ≥ m*. It never fires on cubefree N, and on p³q it fires iff ℓ_j(p) < ℓ_j(q). For independent random
primes the probability tends to Σ_{i=1}^{j−1} (2/3)·3^{1−i}·3^{−i} = (1 − 9^{1−j})/4: 2/9 at j = 2 and 1/4 in
the limit. By Cor 4.4 that is the ceiling for generic cubic residuosity with exponents coprime to N. A
generic algorithm can read m* without the constant ζ from the densities
Pr[x ∈ G^{3^i}] = 3^{−Σ_𝔭 min(i, ℓ(𝔭))}, at 3^{O(jω)} samples.

**Other primes and composite exponents** [proved, model GG; densities by Dirichlet's theorem for fixed
moduli]. For a prime ℓ, with the ℓ-th power symbol on (ℤ[ζ_ℓ]/N)^×, levels satisfy
Pr[level ≥ i + 1] = ℓ^{−i}. The ℓ-power hierarchy fires on p^ℓ q with probability tending to
Σ_{i≥1} (1 − 1/ℓ)ℓ^{1−i}·ℓ^{−i} = 1/(ℓ + 1): 1/3 for ℓ = 2 (PR #56), 1/4, 1/6, 1/8. For an exponent k
whose prime divisors form a set S, one certificate per ℓ ∈ S fires with probability tending to
1 − ∏_{ℓ∈S} ℓ/(ℓ + 1), because levels at different ℓ are asymptotically independent. That is 1/2 for k = 6
and 7/12 for k = 30, and it tends to 1 along k = lcm(1, …, m), slowly, like 1 − c/log m. Prime-power symbol
orders, such as the quartic symbol for k = 4, may add more and are not computed here. *Checked:* C4
(ℓ = 2, 3, 5) and C5 (k = 6 and 30), 20,000 random pairs of 28-bit primes each.

**What this says about the question.** In this model visibility grows with the number of distinct small
primes dividing the exponent, not with the exponent's size. A cube is seen less often than a square
(1/4 against 1/3). The blind case for cubes mirrors PR #56's case p ≡ 1 (mod 4): the cubed prime's 3-adic
level is at least the other primes' levels, for example p ≡ ±1 and q ≢ ±1 (mod 9) in p³q.

## 5. Ω ≤ 3 and CUBEFREE

**Proposition 5.1** [proved, elementary]. For N ≥ 2,

  T₃(N) ⟺ [ω = 1 and N = p³] ∨ [ω = 2 and ¬SQF(N) and CF(N) and N is not a square] ∨ [ω = 3 and SQF(N)],

and on inputs with ω(N) = 2,

  CF(N) ⟺ T₃(2N) ∨ T₃(N) ∨ [N = M² and T₃(2M)].

*Proof.* With ω = 2 and exponents (a, b): T₃ means {a, b} = {1, 2}, which is "CF, not SQF, not (2, 2)".
For the second line, CF means (a, b) ∈ {1, 2}². (1, 1) gives Ω(2N) = 3, (1, 2) and (2, 1) give Ω(N) = 3, and
(2, 2) gives N = (pq)² with Ω(2pq) = 3. A non-cubefree input has Ω ≥ 4, so T₃(2N) and T₃(N) fail; if it is a
square M², then M has an exponent ≥ 2 and Ω(M) ≥ 3, so T₃(2M) fails. ∎ *Checked:* O1 on every N < 200,000.

With [ω ≤ k] ≤ QR at 2^{O(k)} queries (`SYNTHESIS.md` §1) and SQF(N) = CF(N²), this gives T₃, [Ω ≤ 3] and
SEMIPRIME in BPP^{QR, CUBEFREE}. On ω = 2 inputs CUBEFREE reduces to T₃ with three queries. Relative to QR,
CUBEFREE on two-prime inputs is the same problem as "three prime factors with multiplicity", one level
above PR #56's SEMIPRIME ≡ SQUAREFREE on ω = 2. A CUBEFREE test cannot be easier than the square-factor half
of SEMIPRIME, since SQF ≤ CF.

## 6. Permutation signs see exponents mod 2

**Observation 6.1** [proved, elementary]. For N ≥ 2 the abelianization of S_N is C₂, so every homomorphism
from S_N to an abelian group factors through the sign. There is no "cubic sign" of a permutation. Every
sign family in `permutation-sign.md` and `dickson-signs.md` has a closed form that depends on the exponents
only through parity (μ, λ, Jacobi symbols of hidden integers). *Checked:* P1. Dickson signs on p³m equal
those on pm in 36/36 cases, because |T_a(ℤ/p³)| = p²·|T_a(𝔽_p)| and (p²/k) = 1. Layered power-map signs
λ(N)·(−1/N) agree on p³m and p₁p₂p₃m with p_i ≡ p (mod 4). So sign oracles cannot tell p³q from pq, in the
same sense as QR. Cube information would have to come from statistics of permutations that are not
homomorphisms, such as cycle counts mod 3. Those are not examined here.

## 7. Analytic and class-group routes

**Proposition 7.1 (conductor lower bounds and cubefreeness)** [proved, elementary].
(a) For m ≥ 2 and N prime to m, the m-th power residue character (·/N)_m on (ℤ[ζ_m]/N)^× has conductor
c_m(N) = ∏_{m∤v_p} p among rational divisors of N, by the proof of Thm 3.1. So c_m(N) ≤ rad N ≤ N, with c_m(N) = N
iff N is squarefree.
(b) CF(N) ⟺ c₃(N)² ≥ N·c₂(N) (Prop 1.2, since ≤ always holds). Suppose N has no prime factor ≤ y. A
non-cubefree N then has c₃(N) ≤ N/y³, because some p > y has v_p ≥ 3 and N/c₃(N) keeps at least p³. A
cubefree N has c₃(N) = rad N = N/s, where s = ∏_{v_p=2} p is its square part. So the lower bound
c₃(N) > N/y³ certifies cubefreeness exactly when s < y³. For N = p²q with p, q > y the square part p can
be as large as √(N/y), so covering all of them needs y ≥ N^{1/7}, i.e. trial division to N^{1/7}. The
quadratic analogue c₂(N) > N/y² covers every squarefree N for every y, because then c₂(N) = N. The trial
division alone costs N^{1/14+o(1)} by Pollard–Strassen, so this route is not subexponential. Whether it
could beat N^{1/12} depends on a GRH certificate for cubic Hecke characters at a margin that can be a
constant factor, which we have not examined [open].

Booker–Hiary–Keating (Duke Math. J. 164, 2015) assume GRH for quadratic Dirichlet L-functions and output a
square factor or a proof of squarefreeness, in conjectured time exp((log N)^{2/3+o(1)}) (their Conj 3.1;
subexponentiality is not proved, even under GRH). With d = (−1)^{(N−1)/2}N = Δℓ², N is squarefree iff d is
a fundamental discriminant, i.e. iff the conductor |Δ| of χ_d equals |d|, and in effect the certificate
proves that the conductor is not a proper divisor |d|/ℓ² (our reading of their §1.2 and Prop 2.3). By (b),
the same kind of lower bound applied to cubic characters certifies cubefreeness only for small square
parts unless the trial division is polynomial in N. A certificate for every cubefree N along these lines
would need an upper bound on core N as well [sketch, about the method's shape].
If the announced proof of GRH for Dirichlet L-functions stands, BHK's certificates become unconditional
while their running time stays conjectural. This note does not evaluate that claim.

Mulder's class-group algorithm (§1) decides CUBEFREE in heuristic L_N[1/2] time through Prop 1.3. Gu–Martin
(arXiv 1709.02411) characterize squarefreeness by A(k, N) = G(k, N), counts of automorphic representations
and their "generic" formula, and need the factorization to compute A. Nothing in their paper treats cubes.

## 8. Prior art and novelty

Searched: Harvey–Hittmeir and their ANTS XV slides, Gao–Feng–Hu–Pan, Oznovich–Volk (arXiv 2506.07668:
elements of high order; r-power divisors that are 1 mod s), Hales–Hiary, BDH, CFRZ, Booker–Hiary–Keating,
Mulder, Gu–Martin, Shparlinski (2003: squarefreeness is not in AC⁰-type circuit classes), Damgård–Frandsen,
Buchmann–Lenstra (1994, on Chistov's ring-of-integers result) and Landau (1988, square parts). None of them
treats cubefreeness beyond the case r = 3 of general r-th power divisor algorithms. None states the
cubic certificate, the generic ceilings 1/(ℓ + 1), or Prop 5.1, and we found no prior statement of them. Novelty
is unchecked beyond these searches (A.9). Prop 1.1 is folklore in spirit, like the project's
T_k(2^{k−j}N) = T_j(N). Prop 3.2 and the pure-cubic discriminant are classical. `ideas/round2.md` C9 asked
whether "squarefull/powerful structure is classically more visible than squarefree". For residue
symbols the answer here is no; for lattices it is yes, by size.

## 9. Checklist notes

- **A.1.** Every claim names its model: R, GG₃ or its product version, or BDH lattices. Densities are for
  independent uniform primes in dyadic intervals, as p, q → ∞.
- **A.2.** §3 separates information (J determines c₃(N), hence CUBEFREE) from extraction (equivalent to the
  squarefree decomposition, with no method known). Observation 2.2 is about information inside one lattice
  family.
- **A.3, C15.** The GG₃ results keep their label. N is explicit in the model, so N mod 3 and the top bit of N
  are computable there and the trivial-function test passes. Observation 2.2 is restricted to BDH-type
  lattices.
- **A.4, C6.** Dirichlet's theorem is used only for fixed moduli 9, 3^j, ℓ^j and lcm(…) of them, which is in
  range.
- **A.5, C11, C12.** Thm 4.1 is a coupling with an explicit error, not a distributional match.
- **A.6, C17.** Cor 4.4(c) and 4.5 are eliminations inside the model. Nothing here is a separation.
- **A.8.** Prop 1.1's "iff" was tested on all exponents up to 11, including the degenerate j = 1 and
  l = k. Prop 5.1's case split covers ω = 1, 2, 3 and ≥ 4, squares, and N = 2^a·(odd).
- **C13.** The fixed-ℓ symbols of Prop 3.2 are functions of N mod ℓ, and the text says so.
- **C16.** Thm 4.1's simulator receives N but answers oracle queries from the type, not by running the
  oracle.

## 10. Open questions

1. **Real model, cube in the blind case.** Does non-generic use of the cubic symbol (constants, addition,
   integer operations on N) tell p³q from pq when ℓ(p) ≥ ℓ(q)? This mirrors PR #56 §10 for squares.
2. **CUBEFREE ≤ SQUAREFREE?** Is there a reduction, or a natural model separating the two decision problems?
   Both sit below the common search problem (Prop 1.3).
3. **Balanced p³q against pq.** Is there a polynomial-time distinguisher for this promise problem? It is not
   SQUAREFREE-hard by powering. The best known method is BDH at N^{1/16}.
4. **Symbols and lattices together.** The cubic certificate reveals O(1) bits (p mod 9), so on its own it
   cannot shorten a b/(r + 1)-bit hint [heuristic]. Is there any cheap source of Θ(b) bits about p?
5. **Prime-power symbol orders.** Compute the generic ceiling on p⁴q with the quartic symbol over ℤ[i],
   whose 2-adic levels differ from those over ℤ.

## Reproduction

```
python3 audit/counterexamples.py           # 14/14
python3 work/cubefree/checks.py            # 17/17, about 30 s (standard library)
python3 work/cubefree/checks.py --quick    # smaller ranges, about 15 s
python3 work/cubefree/bdh_lattice.py       # needs fpylll (pip install fpylll cysignals), about 75 s
```

Checks: R1–R6 (reductions, criteria, the two oracle recursions), S1–S4 (the cubic symbol, its conductor,
pq against p³q and p⁴q, and the Kummer link), C1–C5 (the certificate from factors and with sampled oracles,
the height formula by brute force, and the densities), O1 (Prop 5.1) and P1 (signs). The lattice script
prints the table of §2.1 and the decision-signal measurement of §2.2.
