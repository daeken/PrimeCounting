# Alternative representations of multiplication

> **Referee 2026-11-30b** ([referee report](../audit/referee-2026-11-30b.md) §6). T1 (restricted, as labelled), T2 and the E4 identity stand; T2 and E4 were re-checked numerically. One wording is withdrawn: lens-space homotopy is not "quadratic residuosity mod N" in general. It reduces to QR, equals QR when −1 is a square mod N, and for Blum semiprimes (p ≡ q ≡ 3 mod 4) one Jacobi symbol decides it, because ±(squares) is then the Jacobi-(+1) class. The Bach–Charles statement was not re-checked.

*2026-11-30. Sera asked: "look for alternative representations for multiplication itself. It may come to
nothing, but there may be some way of framing multiplication such that prime counting, semiprime
determination, or even factoring just fall out naturally." This note collects 26 representations, asks of
each what factoring, Ω(N) and SEMIPRIME become and where the cost goes, and runs four small experiments.
The idea list was written before reading `ideas/`, `work/` or `SYNTHESIS.md` (Appendix A, timestamped);
overlaps were checked afterwards (§8). Labels follow [`REVIEW_CHECKLIST.md`](../REVIEW_CHECKLIST.md);
`python3 audit/counterexamples.py` passes 14/14 on this branch. Scripts and outputs are in
[`multiplication-representations/`](multiplication-representations/).*

---

## 0. Result

**No representation in the list makes Ω(N), SEMIPRIME or factoring fall out classically.** In each of the
26, the factorization is present in the new representation, and the cost of reading it out reappears in one
of six places (§2): converting N into the representation, an object of size about N, an exponential search,
a birthday collision mod p, a signal carried only by factor witnesses, or a model outside classical P. The
one framing in which factoring falls out is Shor's: multiplication by a as a unitary on ℂ^N, whose period
splits N. It is quantum, and its classical cost is the dimension N.

What the survey does give:

1. **A design specification** (§1), read off the four places where a hard-looking problem did fall out
   (Berlekamp, AKS, Jacobi, Shor): a cheap encoding, a CRT splitting, a linear structure over a *field* of
   polynomial dimension (or a Euclidean descent), and a readout that is a count rather than a witness. None
   of the 26 has the last two together over ℤ. Berlekamp has them over 𝔽_q[x] because 𝔽_q is a field on
   which Frobenius acts linearly, and ℤ has no such constant field. This is a heuristic for where to look,
   not a theorem: with arbitrary post-processing, "linear algebra over a field" includes all of P (C13).
2. **Two small results** (§6). T1: no Boolean combination of factorization patterns over ℚ of fixed
   polynomial families F(N, x) agrees with [Ω(N) = 2] on all large N, by Hilbert irreducibility. It is a
   restricted statement that also rules out N mod 3, so it fails the trivial-function test (C15). T2: the
   monoid of N-units has rank ω(N), and any explicit N-unit that is not multiplicatively dependent on N
   factors N in polynomial time. The rank is a count, and every witness of rank ≥ 2 is a factor.
3. **Four experiments** (§5).
   - E1: digit polynomials of balanced semiprimes split only for bases near N^{1/3} or above (median first
     splitting base 1.5–1.8·N^{1/3}), which is Lehman's O(N^{1/3}) method in another form.
   - E2: two random quaternions of norm N share their kernel mod p at the uniform rate 1/(p + 1) for every
     sampling family tried (observed/expected 0.997, 0.980 and 1.002 on balanced moduli, and 1.007, 1.003
     and 1.010 on 16 unbalanced moduli per family). So a quaternion factorization of N is a birthday search.
   - E3: reducibility of fixed families occurs on sets of size about √H, as T1 predicts.
   - E4: the Heilbronn–Porter average of Euclid's algorithm over units a mod N has no divisor term (shifts
     of at most 0.0021, where a divisor term would give 0.023–0.58). The divisor term Σ_{d∣N} Λ(d)/d is in
     the average over all a, and the non-units carry it entirely, each of which hands over a factor by one
     gcd.
4. **One correction**, to the faintness ledger of `ideas/rerun-wildcard.md` W4 (§9), which put the divisor
   term in the unit average.
5. **A literature item closed.** Bach–Charles's theorem, which `ideas/semiprime-round.md` S2 and
   `ideas/rerun-merged.md` §3.2 asked to be read, covers non-CM eigenforms of even weight only (§4.11).
   The bare-count coefficients r_D(N), from weight-1 theta series, are outside it.

---

## 1. What "falling out" has meant: a design specification

| construction | representation | why it is cheap | what is read off |
|---|---|---|---|
| Berlekamp (factor f ∈ 𝔽_q[x], squarefree) | R = 𝔽_q[x]/(f) as an 𝔽_q-space of dimension deg f | R ≅ ∏ 𝔽_q[x]/(f_i) by CRT; Frobenius g ↦ g^q is 𝔽_q-linear | dim ker(Frob − 1) = number of irreducible factors: a count, read by Gaussian elimination |
| AKS (is N prime?) | (ℤ/N)[X]/(X^r − 1), r = poly(n) | identities checked by repeated squaring | yes or no; the mechanism is an isolated zero at cofactor 1, and it stops at Ω = 1 (`semiprime-identity.md` Thm 1) |
| Jacobi symbol (a/N) | Euclidean descent with quadratic reciprocity | the descent never factors N | ∏ (a/p)^{e_p}: a product of characters in p, so a sign, no witness (SYNTHESIS §6.3) |
| Shor (factor N) | U_a: x ↦ ax mod N on ℂ^N | poly-size quantum circuit | the order r of a, a frequency read by the Fourier transform; gcd(a^{r/2} ± 1, N) splits N |

The four share a pattern:

- **D1. Cheap encoding.** The object is built from N in poly(n) time and has a poly(n) description.
- **D2. CRT splitting.** The object decomposes over the prime factors of N, so an invariant of it can see
  ω or Ω.
- **D3. A field-linear structure on a poly-dimensional space, or a Euclidean descent.** Dimension and rank
  over a field are computable; over ℤ/N, linear algebra is either uniform in the factors or meets a zero
  divisor, which is a factor (SYNTHESIS §3.2, `frobenius.md` Prop 4).
- **D4. The readout is a count** (a dimension, rank, sign or order of vanishing), not a witness (a factor,
  an idempotent, a zero divisor, a colliding pair).

Over ℤ, D2 comes free from CRT. Every structure in the list that is linear over a field has dimension
about N (Shor's ℂ^N, the permutation module of ℤ/N, x^N − 1 over ℚ), reads a witness (QS/NFS, M26), or
cannot be written down without the factors (the genus group Cl(−4N)[2] over 𝔽₂, whose explicit elements
are ambiguous forms, that is, factorizations of N). Berlekamp avoids all three because the constant field 𝔽_q gives a Frobenius that is linear over a field and an
algebra whose dimension is deg f, which is logarithmic in |f| = q^{deg f}. The function-field mirror (M7)
shows the same thing for composition. That point is already in the project as the function-field note of
`rerun-wildcard.md`, `rerun-algebraic.md` C3 and `rerun-fourier.md` F11 (`rerun-merged.md` §2.2), and
`rerun-geometry.md` G11 reached it independently, naming the gap "a linear Frobenius over ℤ/N". Here it
appears as the reason the design spec fails over ℤ.

---

## 2. Where the cost goes

| # | location | meaning | examples here | pre-reject filter (`rerun-merged.md` §6) |
|---|---|---|---|---|
| 1 | conversion | the representation is cheap in one direction, but putting N into it, or reading the answer out, is factoring | exponent vectors (M21), the primon Fock basis (M8), eigenform coefficients (M24), the N-unit monoid (M20) | "it factors N" |
| 2 | size about N | the object has size or degree about N | x^N under composition (M7), the full N-shift and C_N (M18), U_a classically (M25) | "sees p only at degree p" |
| 3 | exponential search | a search over unknown digits, bases or traces | digit polynomials (M1), Hensel lifting (M4), Fermat traces (M9, M11), OBDDs (M21) | trial division in disguise |
| 4 | birthday collision mod p | a factor appears only when two random objects agree mod p | quaternion kernels (M10, E2) | below sampling resolution |
| 5 | witness-borne signal | an average carries the factor signal only through events that are themselves factor witnesses | Euclid averages (M16, E4), SL₂ fixed points (M19) | below sampling resolution |
| 6 | outside classical P | a quantum model, or a problem not known to be in P | Shor (M25), Jones polynomial (M17), lens-space homotopy ≤ quadratic residuosity, with equality when −1 is a square mod N (M17; referee) | — |

Location 5 is the one most easily mistaken for progress, because the average genuinely depends on the
factorization. E4 is a clean example: the dependence is exact and computable, and it lives entirely on the
non-units.

---

## 3. The ledger

Labels: M1–M26 (the cold list in Appendix A calls them R1–R26; renamed to avoid clashing with the
mechanism labels R1–R13 of `rerun-merged.md`). "Cost" refers to the locations in §2.

| # | representation | what factoring, Ω or SEMIPRIME becomes | cost | status |
|---|---|---|---|---|
| M1 | positional digits, N = f_{N,b}(b) | factor the digit polynomial over ℤ (poly time); a split needs a carry-free product, and splits cluster at b ∈ [N^{1/3}, N^{1/2}] | 3 | [known] Brillhart–Filaseta–Odlyzko 1981, Lehman 1974; E1 |
| M2 | carry-free products (carry-less 𝔽₂[x], tropical) | factoring is easy there, but the bit string of N is not the carry-less product of those of p and q | 1 | [known] |
| M3 | residue number system | multiplication is componentwise and carry-free, but magnitude and divisibility by an unknown p are read only after CRT reconstruction | 1 | [known] |
| M4 | 2-adic digits, Hensel tree | pq ≡ N mod 2^k leaves 2^{k−1} branches; size pins nothing until Coppersmith at n/4 known bits | 3 | [known] |
| M5 | logarithm, Mellin | log N ↔ N is cheap (C1); factoring is 2-SUM over {log p}; [Ω = 2] is one coefficient of ½(P(s)² + P(2s)) | extraction | [known]; SYNTHESIS §6.2 (A1, A5) |
| M6 | Dirichlet ring ≅ ℂ[[x₂, x₃, x₅, …]] | Ω is the total degree; d_k(N) is a polynomial in k of degree Ω(N), with d_{−1} = μ; the computable derivation −d/ds weights by log p, not 1 | 1 | [known] Cashwell–Everett 1959; F1 |
| M7 | composition: x^N = x^p ∘ x^q, T_N = T_p ∘ T_q, [N] = [p] ∘ [q] | every complete decomposition of x^N has length Ω(N) (Ritt); decomposition costs poly(degree) = poly(N) | 2 | [known] Ritt 1922; §4.3 |
| M8 | operators: Shor's U_a, Bost–Connes, primon gas | Ω is the number operator and μ the fermion parity, but ⟨N∣Ω̂∣N⟩ is Ω(N) itself; the Fock basis is the factorization | 1 (6 for Shor) | [known] |
| M9 | integer matrices and lattices of index N | Hermite forms (σ(N)), cyclic sublattices ↔ ℙ¹(ℤ/N) (ψ(N)), Bruhat–Tits distance Ω(N); Kronecker–Hurwitz pairs split classes with traces t = d + N/d (Fermat) | 3 | [known]; F2 |
| M10 | quaternions of norm N | conversion is cheap (Rabin–Shallit) and factorization unique (Conway–Smith), but the factor shows only when two kernels collide mod p | 4 | [known]; E2 |
| M11 | differences of squares, sums of consecutive integers | bijective with factorizations (Fermat; Sylvester: one sum per odd divisor); QS relaxes x² − y² = N to a congruence | 3 | [known] |
| M12 | fixed polynomial families F(N, x) | reducibility over ℚ happens only on thin sets; the growing family x^N − 1 has d(N) factors at degree N | model too weak; 2 | T1; E3 |
| M13 | lattice points under the hyperbola | d(N) = D(N) − D(N − 1), D computed in about x^{1/3} steps | 3 | SYNTHESIS §3.1 |
| M14 | binomial coefficients | the least prime factor is min{k ≥ 1 : N ∤ C(N, k)}; fast factorials give Pollard–Strassen, Õ(N^{1/4}) | 3 | [elementary; known algorithm] |
| M15 | 1/N in base b | the period is ord_N(b), and multiplicative orders factor N (Miller) | 2 (6 for Shor) | [known] |
| M16 | Euclid's algorithm and continued fractions of a/N | the unit average has no divisor term; the all-a average has one, carried by non-units; CF of √N gives SQUFOF and CFRAC | 5 | E4 (corrects W4) |
| M17 | knots and lens spaces | L(N, q) up to homeomorphism is easy (q′ ≡ ±q^{±1}); up to homotopy it is at most quadratic residuosity mod N (equal when −1 is a square mod N, a Jacobi symbol for Blum semiprimes; referee), with 2^ω or 2^{ω−1} types; Jones values are BQP-complete to approximate | 6 | [known]; F3 |
| M18 | symbolic dynamics | full N-shift ≅ full p-shift × full q-shift; entropy, zeta function and measure-theoretic class are blind; the dimension group ℤ[1/N] has positive units of rank ω | 1 or 2 | [known] |
| M19 | SL₂(ℤ/N) on (ℤ/N)² | d(N) orbits = mean of ∣Fix(g)∣ (Burnside); for squarefree N all of it beyond about 2, the value at a prime, sits on g with 1 < gcd(2 − tr g, N) < N | 5 | [known]; F4 |
| M20 | the N-unit monoid; genus | rank ω(N), but every explicit independent element factors N; the genus 2-rank needs quadratic-residuosity access | 1 | T2 |
| M21 | automatic presentations, OBDDs | (ℕ, ×) is cheap in exponent coordinates only; OBDDs for the middle bit of a product are exponential (Bryant) | 1 or 3 | [known] |
| M22 | carries as a 2-cocycle | the carry is the cocycle of 0 → ℤ/b → ℤ/b² → ℤ/b → 0; no algorithmic leverage found | — | [known] Isaksen 2002 |
| M23 | tilings {0, …, N − 1} = A ⊕ B | correspond to mixed-radix chains of divisors, exponentially many and enumerable from the factors | 1 | [known] de Bruijn 1956 |
| M24 | modular forms and Hecke operators | a polynomial-time a(n) for a non-CM even-weight eigenform would factor most RSA moduli; dim S_k(Γ₀(N)) contains ψ(N); Γ₀(N) has 2^ω cusps for squarefree N | 1 | [known] Bach–Charles 2007 |
| M25 | quantum period finding | factoring falls out; classical cost is dimension N | 6 | [known] Shor |
| M26 | exponent coordinates (QS, NFS) | 𝔽₂-linear algebra on exponent vectors of smooth numbers; a dependency is trivial with probability 2^{1−ω} | subexponential smoothness | [known] |

---

## 4. Notes

### 4.1 Digits and carries (M1–M4)

Multiplication in base b is polynomial multiplication followed by carrying. If the digit polynomials of p
and q multiply without carries, the digit polynomial of N factors over ℤ, and polynomial factoring is in P.
For primes the digit polynomial is irreducible in every base b ≥ 2 (Brillhart–Filaseta–Odlyzko 1981, extending
Cohn's criterion). E1 measures how often carries cancel out for semiprimes: almost every split is in degree 2,
at bases above N^{1/3}, and the first splitting base sits at a median 1.5–1.8·N^{1/3}. Writing
N = a·b² + c·b + d and factoring a·x² + c·x + d is a search over bases for N = (αb + β)(γb + δ) with small
coefficients, which is Lehman's O(N^{1/3}) method. The number field sieve is the refined version: choose f
with f(m) = N and small coefficients, then work in ℤ[α].

Carry-free arithmetic exists, but the input is not in it. In carry-less 𝔽₂[x] multiplication, factoring is
Berlekamp, but the bits of pq are not the carry-less product of the bits of p and q. In a residue number
system, multiplication is componentwise and carry-free, but the residues determine N only through CRT
reconstruction (checklist C3), so nothing about the factors is easier to read there than in binary. The
2-adic digits of p and q are tied only by pq ≡ N (mod 2^k), so each low bit doubles the branches, and the
archimedean size constraint prunes nothing until Coppersmith's method needs n/4 bits of p, a search over
2^{n/4} = N^{1/4} guesses.

### 4.2 Logarithm and the Dirichlet ring (M5, M6)

Under log, multiplication is addition: log N = log p + log q, and factoring is 2-SUM over the primes' logs.
That set cannot be enumerated cheaply, and the Dirichlet-series form ½(P(s)² + P(2s)), whose N-th coefficient
is [Ω(N) = 2], is already the project's sharpest analytic statement of the extraction problem (SYNTHESIS
§6.2). The Dirichlet ring of arithmetic functions is isomorphic to a formal power series ring in one variable
per prime (Cashwell–Everett 1959). Ω is the total degree in that ring: the Euler derivation Σ x_p ∂/∂x_p
multiplies the coefficient at N by Ω(N). The derivation one can actually compute on Dirichlet series is
−d/ds, which multiplies by log N, so it weights each prime by log p instead of 1. A related identity:
d_k(N) = ∏ C(k + e_p − 1, e_p) is a polynomial in k of degree Ω(N), with d_{−1} = μ (F1). Ω is the degree of
a polynomial whose value at k = 2 is d(N), which is not known to be computable.

### 4.3 Composition (M7)

x^N = x^p ∘ x^q, and the same holds for Chebyshev polynomials and for multiplication maps on elliptic curves.
Ritt's first theorem says every complete decomposition of a polynomial into indecomposables has the same
length, so the decomposition length of x^N (or T_N) is Ω(N). Polynomial decomposition is polynomial in the
degree (Barton–Zippel 1985; Kozen–Landau 1989), which is N.

The function-field mirror is instructive. For M ∈ 𝔽_q[T], the Carlitz module C_M is an 𝔽_q-linear polynomial
of degree q^{deg M} in x, but as an element of the skew ring 𝔽_q[T]{τ}, τ the q-power Frobenius, it has
τ-degree deg M, which is logarithmic in |M|. Since C_{AB} = C_A ∘ C_B, the composition picture in 𝔽_q[T]
works with objects of size polynomial in log|M|, unlike x^N. Whether C_M can be decomposed directly in
polynomial time was not checked, and it does not matter here: factoring in 𝔽_q[T] is already easy, and the
compression came from Frobenius, which ℤ lacks.

### 4.4 Operators (M8, M25)

Shor's operator U_a: |x⟩ ↦ |ax mod N⟩ has eigenvalues e^{2πik/r}, r the order of a, and the order splits N.
That is the representation in which factoring falls out, and it needs quantum Fourier sampling on ℂ^N. In
the primon gas (Julia 1990; Spector 1990) and the Bost–Connes system (Bost–Connes 1995), the integer N is a
Fock state with occupation numbers e_p. Ω is the total number operator, and μ is the parity (−1)^F of the
fermionic gas. Writing Ω̂ down is trivial and computing ⟨N∣Ω̂∣N⟩ is computing Ω(N): the Fock basis is the
factorization, so the cost is conversion. `ideas/round2.md` C10 and `rerun-wildcard.md`'s physics note reach
the same place.

### 4.5 Matrices, quaternions and norm forms (M9, M10, M11)

The index-N sublattices of ℤ² are σ(N) Hermite forms, and the cyclic ones form ℙ¹(ℤ/N), with ψ(N) elements.
In the product of the Bruhat–Tits trees of PGL₂(ℚ_p), a cyclic sublattice of index N sits at total distance
Ω(N) from ℤ². The Kronecker–Hurwitz relation Σ_t H(4N − t²) = 2σ(N) − Σ_{d∣N} min(d, N/d) (F2) separates
the elliptic classes from the split ones, and the split ones come from traces t = d + N/d with t² − 4N a
square. Finding such t is Fermat's method.

Quaternions are the most interesting case. Rabin–Shallit (1986) write N = a² + b² + c² + d² in randomized
polynomial time, so α = a + bi + cj + dk has reduced norm N. The Hurwitz order has unique factorization up to
units and metacommutation (Conway–Smith 2003), so α = π_p·π_q with norms p and q, and the order is Euclidean,
so left and right gcds are cheap. What is missing is something to take the gcd with. Reduced mod p, α is a
rank-1 element of M₂(𝔽_p), and its kernel is a point of ℙ¹(𝔽_p). Two quaternions α, β of norm N have the same
kernel mod p iff p divides every coordinate of αβ̄, so gcd(content(αβ̄), N) exposes p exactly when the kernels
collide. Right multiplication by a fixed γ acts on kernels through the image of γ in PGL₂(𝔽_p), whose order
divides p − 1, p or p + 1, which is Pollard's p ± 1 territory.

E2 asks whether a cleverer sampler makes kernels collide more often. It does not. Pairs from all three
families collide at 1/(p + 1) to within 2% on balanced moduli and within 1% in the aggregate test on
unbalanced moduli. Finding a collision among k quaternions without knowing p means testing about k² pairs,
so with k ≈ √p the total is about p gcds, no better than trial division.

**The norm-form trade-off.** Two squares: representations are few (at most 4d(N)), finding a primitive one
amounts to finding a square root of −1 mod N, for which no method without the factors is known, and any two
essentially different ones factor N (Euler). Four squares: representations are many (r₄(N) = 8σ(N) for odd
N), easy to find, and two random ones share a factor only with probability about 1/p. Three squares sit between, with
counts governed by class numbers. In the forms examined, a representation that is easy to find does not
factor N when paired with another, and one that factors N when paired is hard to find. This is an observation
about these forms, not a theorem.

### 4.6 Fixed families and growing families (M12, M14)

A fixed polynomial family F(t, x) ∈ ℤ[t, x], specialized at t = N, has the same factorization pattern over
ℚ for all N outside a thin set (Hilbert irreducibility), and a thin set has O(H^{1/2}) elements up to H (S. D. Cohen 1981; Serre,
*Topics in Galois Theory* §3.4). Semiprimes up to H number about H log log H / log H, so no such test sees
them (T1, E3). Growing families can see everything: x^N − 1 = ∏_{d∣N} Φ_d(x) has d(N) irreducible factors,
at degree N. The binomial row (1 + x)^N mod N is the AKS starting point. The least k ≥ 1 with N ∤ C(N, k) is
the least prime factor p of N. For k < p, C(N, k) = (N/k)·C(N − 1, k − 1) with gcd(k, N) = 1, so N divides
it. For k = p, C(N, p) = (N/p)·C(N − 1, p − 1), and p ∤ C(N − 1, p − 1) by Lucas's theorem (N − 1 ≡ −1 mod
p), so v_p(C(N, p)) = v_p(N) − 1. The same p is the least k with gcd(k!, N) > 1, and computing k! mod N fast
is the Pollard–Strassen method.

### 4.7 Euclid's algorithm (M16)

For a modulus n and 1 ≤ a < n, let T(a, n) be the number of division steps of Euclid's algorithm on (n, a).
Porter (1975), completing Heilbronn (1969), gives the mean over units a as A ln n + C + O(n^{−1/6+ε}) with
A = 12 ln 2/π² and C a constant. With the step count used here, C = Porter's constant − 1 = 0.46708, and E4's
twelve primes give 0.46674 with spread 0.005. There is no divisor term: for n = 3q, 5q, …, 401q and n = 2^17,
the unit mean sits within 0.0021 of A ln n + C, while a divisor term −A·Σ_{d∣n} Λ(d)/d would shift it by 0.023
to 0.58.

The divisor term is real, but it lives in the mean over all a. Since T(a, n) = T(a/g, n/g) for g = gcd(a, n),

  (1/(n − 1))·Σ_{1≤a<n} T(a, n) = (1/(n − 1))·Σ_{d∣n, d<n} φ(n/d)·unitmean(n/d)

exactly (E4 checks this to the last digit). The non-units a are a fraction about Σ_{p∣n} 1/p of all a. Their
Euclid lengths are those of the smaller modulus n/d, shorter by about A·ln d, and that is the whole of the
−A·Σ Λ(d)/d shift: E4's all-a shifts match it to within 0.002. Every non-unit hands over a factor by one gcd,
so the signal is witness-borne (location 5). For balanced n = pq, one random a is a witness with probability
about 2/√n, while detecting the shift through the mean needs (3·sd/δ)² samples, with δ = A(ln p/p + ln q/q).
That is 4.6·10⁵ samples at 20 bits, against about 500 to hit a witness directly.

### 4.8 Topology (M17)

The 2-bridge knot K(N/q) has the lens space L(N, q) as its double branched cover. Lens spaces with fundamental
group ℤ/N are homeomorphic iff q′ ≡ ±q^{±1} (mod N) (Reidemeister 1935; Brody 1960), which is easy to test.
They are homotopy equivalent iff qq′ ≡ ±x² (mod N) for some x (Whitehead 1941). So for odd N the homotopy
types are the cosets of ±(squares) in (ℤ/N)^×, and there are 2^{ω(N)} of them when −1 is a square mod N and
2^{ω(N)−1} otherwise (F3). The number of types carries ω, but deciding whether two given lens spaces are
homotopy equivalent is quadratic residuosity mod N, which is not known to be in P and is not known to be as
hard as factoring. *[Referee 2026-11-30b: it is at most QR, and equal to QR when −1 is a square mod N. For Blum semiprimes N = pq, p ≡ q ≡ 3 (mod 4), ±(squares) is the kernel of the Jacobi symbol, so (qq′/N) decides homotopy equivalence in polynomial time.]* Here the coarser invariant is the one that sees ω, and it is the harder one to decide. The
η-invariant of L(N, a) is a Dedekind sum (`round7-hatch4.md` C3), computable by reciprocity and blind to ω.
Additive approximation of the Jones polynomial at roots of unity is BQP-complete (Freedman–Larsen–Wang 2002;
Aharonov–Jones–Landau 2006; Aharonov–Arad 2011), so a knot whose Jones values factor N would amount to
compiling Shor's algorithm.

### 4.9 Symbolic dynamics (M18)

The full N-shift is conjugate to the product of the full p-shift and the full q-shift, through the alphabet
bijection [N] ≅ [p] × [q]. Its entropy log N and zeta function 1/(1 − Nt) see only N. Measure-theoretically
it is blind too: Bernoulli shifts of equal entropy are isomorphic (Ornstein 1970). The topological invariant
that sees the factorization is the dimension group ℤ[1/N] with the shift acting as multiplication by N. Its
positive units form a free abelian group of rank ω(N), generated by the primes dividing N. The automorphism
σ_p × id realizes multiplication by p, but writing it as a sliding block code needs the alphabet bijection,
which is the factorization (Boyle–Lind–Rudolph 1988 study Aut(σ_N)). In the same spirit, the directed cycle
C_N is the tensor product C_a × C_b iff ab = N with gcd(a, b) = 1, so it has 2^{ω−1} such decompositions,
and the explicit graph has N vertices.

### 4.10 Groups and units (M19, M20)

SL₂(ℤ/N) acting on (ℤ/N)² has d(N) orbits, so by Burnside the mean of ∣Fix(g)∣ over the group is d(N)
(F4). But mod p, g − I is singular iff p ∣ (2 − tr g), so ∣Fix(g)∣ > 1 iff gcd(2 − tr g, N) > 1. For
squarefree N, with a_p = p/(p² − 1), the elements with gcd(2 − tr g, N) = 1 contribute ∏(1 − a_p) to the mean
and those with tr g ≡ 2 (mod N) contribute ∏(1 + a_p). Together that is 2 + O(Σ_{p≠p′} 1/(pp′)), the value at a
prime. The rest, d(N) − 2 up to that error and all of the dependence on ω, sits on elements with
1 < gcd(2 − tr g, N) < N, each of which hands over a factor (F4b: witness mass 2.000, 5.999 and 13.999 for
ω = 2, 3, 4 with primes near 100). That is the same pattern as E4, and the same as the Weil-representation
and Burnside ideas closed as filters in `rerun-merged.md` (R9).

The multiplicative monoid of N-units, {m ≥ 1 : every prime factor of m divides N}, is the cleanest place to see
the information/witness split. Membership is polynomial (m is an N-unit iff m ∣ N^{⌈log₂ m⌉}), and the monoid
is free commutative of rank ω(N). T2 shows that any explicit element not multiplicatively dependent on N
factors N. Genus theory gives the same rank as a 2-rank, r₂(Cl(−4N)) = ω(N) − 1 + [N mod 8 ∈ {0, 1, 5}]
(SYNTHESIS §3.1). It has the same problem: its explicit elements are ambiguous forms, which correspond to
factorizations of N. The live form of this direction is the class-number-mod-2^k question of SYNTHESIS §6.4.

### 4.11 Modular forms (M24)

Hecke multiplicativity, a(mn) = a(m)a(n) for coprime m, n, is a representation of multiplication as a product
of numbers attached to its factors. Bach and Charles (arXiv:0708.1192, 2007; the paper's header is dated 2006
and the arXiv page gives no venue) prove (Thm 2.2): if f is a normalized Hecke eigenform of even weight w
(written 2k in the paper), of some level M and character χ, not of CM type, and a(n) is computable in
polynomial time, then a density-1 subset of RSA moduli can be factored in polynomial time. The reduction uses
a(n) and a(n²) for n = pq, which, with a(p²) = a(p)² − χ(p)p^{w−1}, give two equations whose denominators
expose p and q. It fails only when a(p) = a(q) = 0, a density-0 event. Under Lehmer's conjecture it covers
Ramanujan's τ (Cor 2.8). CM forms are excluded because the reduction can fail
for them (Remark 2.6). For odd weight the paper calls the result likely but does not prove it. The direction
is one-way: no reduction from a(n) to factoring is claimed. (Statements checked against the arXiv PDF.)

For the project this answers the literature step of `semiprime-round.md` S2 and `rerun-merged.md` §3.2 item 3,
and the scope check asked for in `rerun-geometry.md` G7, which states the result more broadly ("coefficients
of cusp eigenforms at RSA moduli are as hard as factoring"): the theorem needs non-CM and even weight, and it
is a reduction in one direction.
The bare-count coefficients r_D(N) come from theta series of binary quadratic forms, which are weight-1
combinations of Eisenstein series and CM forms. Those are outside Bach–Charles twice over (odd weight, CM),
so their theorem does not make r_D(N) factoring-hard, and does not make it easy either. The other modular
counts in the list are conversion problems: dim S_k(Γ₀(N)) contains ψ(N), which factors N, and Γ₀(N) has
Σ_{d∣N} φ(gcd(d, N/d)) cusps, 2^ω for squarefree N, a count with no known way to compute it from N alone.

### 4.12 Exponent coordinates (M26)

The quadratic and number field sieves come closest to the design spec. They map many auxiliary numbers to
exponent vectors over a factor base (cheap when the numbers are smooth), and do linear algebra over 𝔽₂ (D3).
The readout is a witness, a congruence x² ≡ y² (mod N), and it is trivial (x ≡ ±y) for a fraction 2^{1−ω}
of dependencies. That fraction is a count-type quantity, but estimating it costs about 2^ω dependencies,
each of subexponential cost. The expense is in finding smooth numbers.

### 4.13 Permutations of ℤ/N

Not on the cold list, but the closest relative in the repository: multiplication by a, as a permutation of
ℤ/N, has sign (a/N) for odd N (Zolotarev, Frobenius), computable by reciprocity; for odd squarefree N and
suitable k the power map x ↦ x^k has sign μ(N)·(−1/N), and a layered version gives λ(N)
(`work/permutation-sign.md`). These are count-type readouts (D4) of an object of size N, and the power-map
signs are equivalent to μ and λ under randomized reductions, so they relocate the problem rather than solve
it. `rerun-geometry.md` adds two members: the sign of x ↦ x^N (G1), and the sign (m/#E(ℤ/N)) of
multiplication by m on an elliptic curve E(ℤ/N) when every #E(𝔽_p) is odd (D.1), a Jacobi symbol of a
hidden integer.

---

## 5. Experiments

All scripts are deterministic (fixed seeds) and use only Python 3 with `python-flint` for E1 and E3.

### E1. Digit polynomials of balanced semiprimes (`e1_digit_polys.py`, `e1b_balanced_digits.py`)

For each N = pq with p, q of n/2 bits and every base 2 ≤ b ≤ √N, factor the digit polynomial f_{N,b} over ℤ
and record nontrivial splits (f = gh with 1 < g(b) < N).

| bits | #N | mean splits per N | median b_min/N^{1/3} | P(split, b ≤ 64) | P(split, b ≤ N^{1/4}) | P(split, b ≤ N^{1/3}) |
|---|---|---|---|---|---|---|
| 20 | 200 | 12.5 | 1.47 | 0.260 | 0.255 | 0.260 |
| 24 | 150 | 20.6 | 1.64 | 0.160 | 0.140 | 0.160 |
| 28 | 80 | 23.9 | 1.70 | 0.037 | 0.113 | 0.125 |
| 32 | 40 | 41.1 | 1.84 | 0.050 | 0.050 | 0.050 |
| 36 | 15 | 47.6 | 1.56 | 0.000 | 0.067 | 0.067 |

At 28 bits, 2,328 of the 2,334 splits are in degree 2, and 2,307 of the 2,334 are at bases b ≥ N^{0.35}.
Controls: 100 random 24-bit primes give no splits in any base, as Brillhart–Filaseta–Odlyzko predict. Products of three
8-bit primes split in a base ≤ 64 for 43% of N, because their factors are small. Balanced digits (E1b) behave
the same: median b_min/N^{1/3} of 1.35–1.53 and no trivial splits. **[empirical]** Reading: a digit-polynomial
split is a carry-free event, which for balanced pq happens reliably only in the three-digit regime, where it is
Lehman's search.

### E2. Quaternion kernels (`e2_quaternions.py`)

Families of quaternions of norm N, one per sign class {α, −α}: *uniform* (Rabin–Shallit style: a, b random,
then N − a² − b² must be P or 2P for a prime P ≡ 1 mod 4, and c, d come from Cornacchia), *pure* (a = 0, three
squares), *smallw* (the j-part c + di in a box ∣c∣, ∣d∣ ≤ 60, then a, b from Cornacchia). For each pair the
script computes gcd(content(αβ̄), N) and gcd(content(ᾱβ), N), using p only to label the outcome.

**E2a, balanced moduli** (p, q of 10–11 bits, 8 moduli, up to 400 quaternions each; N ≡ 7 mod 8 has no pure
family):

| family | moduli | kernel collisions observed / expected at rate 1/(p + 1) |
|---|---|---|
| uniform | 8 | 1372 / 1375.9 = 0.997 |
| pure | 7 | 836 / 853.3 = 0.980 |
| smallw | 8 | 1379 / 1375.9 = 1.002 |

No pair collided mod both p and q.

**E2b, kernel distribution** (p of 7–9 bits as a diagnostic, q ≈ 2^20, up to 6,000 distinct elements): uniform
has ρ = 0.997, 1.007, 1.000, where ρ is the pair-collision rate relative to uniform kernels. Pure has
ρ = 0.910, 1.002, 0.963, and smallw has ρ = 1.037, 1.119, 1.210. The χ² z-scores in the output assume
Poisson variance and overstate significance. The smallw and pure families are closed under symmetries
(w ↦ iw, w ↦ w̄, z ↦ ±z, ±z̄) that permute kernel points, so their collisions arrive in bundles.

**E2c, aggregate test** (16 moduli per family, p of 10–11 bits, q ≈ 2^20): the per-modulus standardized
deviations have sd 2.57 (smallw), 2.02 (pure) and 1.15 (uniform), against 1 for Poisson. This is the
bundling, and the test uses the empirical sd.

| family | collisions observed / expected | t |
|---|---|---|
| smallw | 6280 / 6215 = 1.010 | +0.49 |
| pure | 158518 / 157985 = 1.003 | +1.15 |
| uniform | 7381 / 7331 = 1.007 | +0.49 |

**[empirical]** Reading: within these families and sizes, kernels mod p collide at the uniform rate, so the
quaternion route is a birthday search over ℙ¹(𝔽_p). An early run without deduplication showed a spurious
excess for the smaller families. It came from sampling the same element twice, and the script now
deduplicates.

### E3. Thin reducibility sets (`e3_hilbert_thin.py`)

Over all N ≤ H = 200,000 (45,230 semiprimes):

| family | #N with F(N, x) reducible over ℚ | ÷ √H | semiprimes among them |
|---|---|---|---|
| x² − N | 446 | 1.00 | 86 (the p²) |
| x³ − N | 57 | 0.13 | 0 |
| x² + x − N | 446 | 1.00 | 1 |
| x³ + Nx + N | 0 | 0 | 0 |
| x⁴ + N | 14 | 0.03 | 1 |
| x⁵ + Nx² + 1 | 0 | 0 | 0 |
| x² − (N + 1)x + N | 199,999 | 447 | 45,230 |

The last family is reducible over ℚ(t) itself, as (x − 1)(x − t), and its factors never involve p. **[empirical,
illustrating T1]**

### E4. Euclid's algorithm (`e4_euclid_stats.py`)

Exact means over all 1 ≤ a < n (n ≈ 2·10⁵, q prime), shifts relative to A ln n + C with C fitted on 12 primes:

| n | unit-mean shift | all-a shift | −A·Σ_{d∣n} Λ(d)/d |
|---|---|---|---|
| 3q | +0.00035 | −0.30923 | −0.30876 |
| 11q | +0.00204 | −0.18260 | −0.18417 |
| 101q | +0.00168 | −0.04007 | −0.04173 |
| 401q | −0.00149 | −0.02459 | −0.02309 |
| 2^17 | +0.00121 | −0.58378 | −0.58416 |

(Nine composite rows in the output; the divisor identity of §4.7 reconstructs every all-a mean exactly.)
**[empirical for the unit mean at these sizes; the identity is exact]**

| n (balanced pq) | samples to see the shift at 3σ | samples to hit a non-unit |
|---|---|---|
| 20 bits | 4.6·10⁵ | 5.1·10² |
| 40 bits | 2.4·10¹¹ | 5.2·10⁵ |
| 64 bits | 2.6·10¹⁸ | 2.1·10⁹ |
| 128 bits | 2.4·10³⁷ | 9.2·10¹⁸ |

---

## 6. Results

### T1. Fixed families cannot read Ω

**Statement.** Let F₁, …, F_m ∈ ℤ[t, x] be fixed, and for an integer N let π(N) be the tuple of
factorization patterns over ℚ (the multisets of degrees of the irreducible factors) of F₁(N, x), …, F_m(N, x).
Then there is a tuple π₀ and a set E ⊂ ℤ with #(E ∩ [1, H]) = O(H^{1/2}) such that π(N) = π₀ for every
N ∉ E. Consequently no function of π(N) equals [Ω(N) = 2] for all large N, and the same holds for
[N ≡ 0 mod 3] and for primality.

**Proof.** Factor each F_i, as a polynomial in x, into irreducibles of positive degree over ℚ(t). By
Hilbert's irreducibility theorem, outside a thin set each irreducible factor specializes at t = N to an
irreducible polynomial of the same degree; outside a finite set no leading coefficient or content vanishes.
So the pattern of F_i(N, x) is the generic pattern of F_i outside a thin set. A finite union of thin sets is
thin, and a thin subset of ℤ has O(H^{1/2}) elements in [1, H] (S. D. Cohen 1981; Serre, *Topics in Galois
Theory*, §3.4). Each of the three targets takes both of its values on ≫ H/log H integers in [1, H], so it
differs from any function of π(N) at ≫ H/log H values of N, far more than O(H^{1/2}). ∎

**Label.** [proved, model: factorization patterns over ℚ of finitely many fixed families; rests on known
theorems]. The model cannot compute N mod 3 or primality (C15), so the statement is about the model, not
about SEMIPRIME. It complements `semiprime-identity.md` Thm 1, whose fixed-shape model works over ℤ/N and does
compute primality. No novelty is claimed: this is Hilbert irreducibility applied to one target.

### T2. The N-unit lemma

**Statement.** Let N > 1, and let m > 1 be an N-unit (every prime dividing m divides N). Let B be the coprime
base of {m, N}, computable in polynomial time by factor refinement (Bach–Driscoll–Shallit 1993). Then
∣B∣ = 1 iff m^j = N^i for some i, j ≥ 1. Otherwise every b ∈ B gives a proper factor gcd(b, N) of N.

**Proof.** The elements of B are pairwise coprime, each greater than 1, and N and m are products of powers of
them. Every prime factor of an element of B divides m or N, hence divides N. So each b ∈ B contains a prime of
N, and since N = ∏ b^{e_b} with the b pairwise coprime, every e_b ≥ 1. If ∣B∣ = 1, then m = b^i and N = b^j,
so m^j = N^i. Conversely, if m^j = N^i, then m and N have the same prime support with proportional exponent
vectors, so both are powers of one integer and ∣B∣ = 1. If ∣B∣ ≥ 2, each b ∈ B contains some but not all
primes of N, so 1 < gcd(b, N) < N. ∎

**Label.** [proved, elementary; ingredients known]. Reading: the N-unit monoid is a representation of the
multiplicative structure of N's divisors in which ω(N) is its rank and membership is cheap, but exhibiting
rank ≥ 2 is factoring. For instance, rad(N) factors N whenever N is neither squarefree nor a power of its
radical (N = p²q, say), since rad(N) and N are then independent.

### F1–F5. Identity checks (`facts_check.py`)

Brute-force confirmations of the algebra quoted above, not evidence about complexity: F1, d_k(N) has degree
Ω(N) in k and d_{−1} = μ, for N < 400; F2, Kronecker–Hurwitz for N < 300; F3, the homotopy-type count of lens
spaces for odd N < 600; F4, SL₂(ℤ/N) has d(N) orbits on (ℤ/N)² and ∣Fix(g)∣ > 1 iff gcd(2 − tr g, N) > 1,
for N ∈ {6, 9, 10, 12, 15, 21}; F4b, the split of the mean ∣Fix(g)∣ in §4.10, by brute force for
N ∈ {15, 21, 30, 35}; F5, T2 on 2,000 random N-units.

---

## 7. What survives

1. **The open question, in the form this survey reaches.** Is there a structure X(N), computable from N in
   poly(n) time, with a linear structure over a field F (or a Euclidean descent), of dimension poly(n), whose
   count-type invariant (dimension, rank, sign, order of vanishing) determines [Ω(N) = 2] without exhibiting a
   witness? Berlekamp is exactly this for 𝔽_q[x]. Over ℤ, the structures found are either linear over ℤ/N
   (D3 fails), linear over a field with dimension about N (D1 fails), or witness-reading (D4 fails). This is a
   reformulation, not a model: "rank of a poly-time computable matrix" can encode any predicate in P, so the
   question has content only for a natural X(N), and a negative answer would need a restricted model (C13).
   It overlaps with the growing-shape question of SYNTHESIS §6.1 and the descent question of §6.3.
2. **The norm-form trade-off** (§4.5) might be worth one more look as a conjecture: no "natural" family of
   representations of N is both samplable without the factors and pairwise factor-revealing with probability
   1/poly. As stated it is vague; a precise version would be a statement about orbit counts of algebraic
   groups acting on representation varieties, close to `rerun-algebraic.md` C7.
3. **Three recorded facts for the pre-reject filter:** witness-borne averages (E4, M19), birthday collisions
   in representation varieties (E2), and thin reducibility of fixed families (T1). Each closes a class of
   proposals cheaply.

Nothing here is evidence for or against Sera's conjecture. Each negative item is a statement about one
representation and the method used on it.

---

## 8. Overlap with the repository

| this note | overlaps | relation |
|---|---|---|
| M5, M6 | SYNTHESIS §6.2; `rerun-analytic.md` A1, A4, A5 | same extraction problem; F1's polynomial-in-k form is new to the repository, prior art Cashwell–Everett |
| M7 | `rerun-algebraic.md` C3; `rerun-fourier.md` F11; `rerun-wildcard.md` function-field note | the constant-field point; Ritt's theorem and the Carlitz τ-degree are additions |
| M8 | `round2.md` C10; `round3.md`; `rerun-wildcard.md` physics note | same conclusion (conversion) |
| M9, M11, M13 | SYNTHESIS §3.1 (summatory differencing); `rerun-merged.md` R5 | Kronecker–Hurwitz is an addition; no new route |
| M10 | `rerun-algebraic.md` C4 and `rerun-wildcard.md` W10 (quaternion algebras ramified at p ∣ N) | different object: C4/W10 vary the algebra; here the algebra is fixed and N is a norm. E2 is new |
| M12 | `semiprime-identity.md` Thm 1 | T1 is the ℚ-factorization analogue, in a weaker model |
| M16 | `rerun-wildcard.md` W4 faintness ledger; `rerun-geometry.md` G10 (CF of √N) | W4 corrected (§9); G10 covers the √N expansion in more depth |
| M17 | `round7-hatch4.md` C3 (η-invariant of lens spaces); `rerun-wildcard.md` W5 (link components) | homotopy classification and the 2^ω count are additions |
| M19 | `rerun-merged.md` R9 (orbit counting, closed as filters); `rerun-algebraic.md` C15; `rerun-analytic.md` A8 | same pattern; F4 and F4b record the witness-borne form |
| M20 | SYNTHESIS §3.1 (coprime bases), §6.4 (genus) | T2 is a short addition |
| M24 | `semiprime-round.md` S2; `rerun-merged.md` §3.2; `rerun-geometry.md` G7 | Bach–Charles statement verified; r_D(N) outside it |
| §1 (design spec) | `rerun-geometry.md` G11; `rerun-algebraic.md` C3 | same constant-field point, found independently |
| §4.13 | `work/permutation-sign.md`; `rerun-geometry.md` G1, D.1 | the permutation representation; nothing added |
| M1–M4, M14, M15, M18, M21–M23, M25, M26 | Shor, AKS's binomials, automata (Coons 2010) and 2-adic lifts appear in several notes, but not as representations of multiplication | standard facts, collected here |

---

## 9. Correction recorded

`ideas/rerun-wildcard.md` W4, faintness ledger: "Euclid-length averages over units mod N (Heilbronn–Porter)
see Σ_{p∣N} log p / p". The unit average has no such term (Porter's theorem; E4 to within 0.0021). The term
appears in the average over all residues, where the non-units carry it entirely, and each of them is a factor
witness. So the entry belongs under "witness-borne", not "faint". The conclusion of the ledger, that this
statistic does not help, is unchanged. A dated note is added at the entry.

---

## 10. Reproducing

```
cd work/multiplication-representations
python3 e1_digit_polys.py       # ~10 s, needs python-flint
python3 e1b_balanced_digits.py  # ~3 s, needs python-flint
python3 e2_quaternions.py       # ~2.5 min
python3 e3_hilbert_thin.py      # ~10 s, needs python-flint
python3 e4_euclid_stats.py      # ~2 min
python3 facts_check.py          # ~5 s
```

Outputs are committed next to each script (`*.out`).

**References** (bibliographic details from memory unless marked; statements used are standard). Aharonov,
Jones, Landau 2006; Aharonov, Arad 2011; Bach, Charles, arXiv:0708.1192 (checked); Bach, Driscoll, Shallit,
J. Algorithms 1993; Barton, Zippel 1985; Bost, Connes, Selecta Math. 1995; Boyle, Lind, Rudolph, Trans. AMS
1988; Brillhart, Filaseta, Odlyzko, Canad. J. Math. 1981; Brody 1960; Bryant, IEEE Trans. Comput. 1991;
Cashwell, Everett, Pacific J. Math. 1959; S. D. Cohen, Proc. LMS 1981; Conway, Smith, *On Quaternions and
Octonions*, 2003; de Bruijn 1956; Freedman, Larsen, Wang 2002; Frobenius 1914; Heilbronn 1969; Isaksen, Amer. Math. Monthly 2002; Julia 1990; Kozen, Landau 1989; Lehman, Math. Comp. 1974;
Miller 1976; Ornstein 1970; Porter 1975; Rabin, Shallit, CPAM 1986; Reidemeister 1935; Ritt 1922; Serre,
*Topics in Galois Theory*; Shor 1994; Spector 1990; Whitehead 1941; Zolotarev 1872.

---

## Appendix A. Cold list

Written before reading `ideas/`, `work/` or `SYNTHESIS.md`; file timestamp Mon Nov 30 13:06:58 UTC 2026.
Labels R1–R26 here are M1–M26 above. Reproduced verbatim.

```
# Cold idea list (written before reading ideas/, work/, SYNTHESIS.md)
Each line: representation -> what the inverse problem becomes -> where the cost moves.

R1  Positional digits: N = f(b), multiplication = convolution + carries. No carries -> poly factoring over Z (LLL/van Hoeij). Cost -> the carry polynomial. Quadratic regime b in [N^1/3, N^1/2] ~ Lehman. NFS = choose f with f(m)=N, work in Z[alpha]: L(1/3).
R2  Carry-free semirings (F2[x] carry-less, tropical/Newton polygons). Factoring easy there, but bits(N) is not a homomorphism; tropicalisation of Z is just log.
R3  Residue number system: multiplication componentwise and carry-free; cost -> magnitude ("p < 2^(n/2)" is non-local in RNS).
R4  2-adic / Hensel tree: low bits give 2^(k-1) branches, no pruning; archimedean size pins; Coppersmith with n/4 bits -> 2^(n/4).
R5  Log / Mellin: log N <-> binary in poly time (C1). Inverse = 2-SUM over {log p}; coefficient extraction from P(s)^2 needs height ~N.
R6  Dirichlet ring ~ C[[x_p]] (Cashwell-Everett): Omega = total degree = Euler derivation; computable derivation is -d/ds (weights log p). d_k(N) is a polynomial in k of degree Omega(N); d_{-1} = mu.
R7  Composition: x^N = x^p o x^q, T_N = T_p o T_q, [N] = [p] o [q]. Ritt: decomposition length = Omega(N). Cost -> degree N. Function-field mirror: Carlitz C_ab = C_a o C_b with tau-degree = deg a (logarithmic) and Ore-ring factoring in P. Z lacks Frobenius + constant field.
R8  Operators: Shor U_a (period); Bost-Connes isometries; primon gas (Omega = number operator, mu = fermion parity). Omega-hat = Omega(H-hat) is trivial (information != computation). Cost -> Fock-basis conversion / dimension N.
R9  Matrices of determinant N: HNFs (sigma(N)), cyclic sublattices = P^1(Z/N) (psi(N)), SNF always cyclic for squarefree N; Hecke-graph distance Z^2 -> Z+NZ = Omega(N) in product of Bruhat-Tits trees; Kronecker-Hurwitz: hyperbolic classes <-> factorisations (t = p+q) -> Fermat.
R10 Quaternions of norm N: conversion efficient (Rabin-Shallit), unique factorisation (Conway-Smith), Euclidean gcd. Kernel in P^1(F_p) ~ uniform -> collision 1/(p+1) per pair -> birthday. Smooth-order units -> Pollard p+-1. Trade-off r_2 (few, hard to find, any two factor N: Euler) vs r_4 (many, easy, collisions 1/p).
R11 Difference of squares / sums of consecutive integers / Sylvester: bijective with factorisations; QS = relaxation to congruences.
R12 Fixed polynomial families f(N,x): Hilbert irreducibility -> reducibility only on thin sets O(sqrt H) -> cannot track semiprimes. Growing families (x^N - 1 has d(N) factors) cost degree N.
R13 Lattice points: d(N) = D(N) - D(N-1), D in O~(N^1/3) (convex hull of hyperbola lattice points); dominated by Pollard-Strassen N^1/4 and Harvey-Hittmeir N^1/5.
R14 Binomial/Frobenius: support of (1+x)^N mod N = multiples of p,q; least prime factor = min{k : N does not divide C(N,k)} -> Pollard-Strassen fast factorials. AKS = primality.
R15 1/N in base b: period = ord_N(b) -> Shor's classical reduction; cost -> period length.
R16 Euclid / continued fractions of a/N: Norton correction sum_{d|N} Lambda(d)/d ~ log p / p -> sampling needs ~p^2. CF of sqrt N -> SQUFOF/CFRAC.
R17 Knots/3-manifolds: 2-bridge knots K(N/q), lens spaces L(N,q); homotopy types (Whitehead: qq' = +-x^2) number 2^omega or 2^(omega-1); deciding homotopy equivalence = QR mod N. Jones approx BQP-complete -> factoring reachable only by compiling Shor.
R18 Symbolic dynamics: full N-shift = full p-shift x full q-shift; entropy/zeta blind; dimension group Z[1/N] has unit rank omega; Ornstein: Bernoulli shifts classified by entropy -> factorisation invisible measure-theoretically. Directed cycles: C_N = C_a x C_b (tensor) for coprime ab = N, 2^(omega-1) factorisations. Succinctness gap.
R19 SL_2(Z/N) orbits on (Z/N)^2 = 2^omega (Burnside); Weil character |chi(g)|^2 = |Fix(g)|; mass on factor witnesses (gcd(tr g - 2, N)). 2^omega wall.
R20 N-unit monoid {m : rad(m) | rad(N)}: membership poly; rank omega; any constructible element independent of N splits N (factor refinement). Genus theory Cl(-4N)[2] = F_2^(omega-1) = "Berlekamp algebra of Z", access via QR.
R21 Automata/logic: (N,+) automatic, (N,x) tree-automatic via exponent vectors, (N,+,x) has no automatic presentation. OBDD lower bound for middle bit of multiplication (Bryant 1991) -> bit-level DP factoring costs 2^Omega(n).
R22 Carries as a 2-cocycle (Isaksen 2002): no algorithmic leverage seen.
R23 Interval tilings: [0,N) = A (+) B <-> mixed-radix chains (de Bruijn); exponential size.
R24 Modular forms/Hecke: eigenform coefficients at composite N factoring-hard (Bach-Charles); dim S_k(Gamma_0(N)) encodes psi(N); #cusps = 2^omega.
R25 Quantum: the framing where factoring falls out exists (period of x -> ax); classical cost = dimension.
R26 Exponent coordinates on smooth numbers: QS/NFS = map many numbers to Z^pi(B) by smoothness + F_2 linear algebra; fraction of trivial dependencies = 2^(1-omega). Cost -> smoothness probability.
Design spec (from Berlekamp/AKS/Jacobi/Shor): efficient encoding; CRT splitting; a linear operator over a FIELD on a poly-dim space, or a Euclidean descent; a count, not a witness.
Experiments planned: E1 digit-polynomial reducibility vs base; E2 quaternion kernel collisions; E3 Hilbert thinness for fixed families; E4 Euclid-length statistics and 1/p visibility.
```

Three cold-list entries were wrong or loose and are corrected in the body. R16 expected the divisor term in
the unit average; E4 shows it is in the all-a average and witness-borne. R19 and R20 wrote 2^ω and
Cl(−4N)[2] ≅ 𝔽₂^{ω−1}; the correct statements are d(N) orbits (2^ω for squarefree N) and the genus formula of
SYNTHESIS §3.1. R7's "Ore-ring factoring in P" is not used: Giesbrecht's skew-polynomial factoring works over
finite fields, and whether it decomposes C_M over 𝔽_q(T) was not checked.
