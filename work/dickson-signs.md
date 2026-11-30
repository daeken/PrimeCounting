# Dickson signs: what they compute, what an oracle for them decides, and what it does not give

> **Referee 2026-11-30b** ([referee report](../audit/referee-2026-11-30b.md) §3). Theorems 1.1–1.3, 3.1, Lemma 3.2, Cor 3.3(a), (b), Cor 3.4, Thm 4.1 and Prop 4.2 were re-derived and checked; they stand as stated. Four sentences do not. (1) **Balanced inputs can be Pell-exceptional once ω ≥ 4.** Lemma 3.2 is about pairs: for S = {13, 17, 19, 29}, ∏(p² − 1) = 120960², so at N = 13·17·19·29 the QR test calls a total non-residue a square and the ω count reads 3. "Never occur when the prime factors are within a factor 3.6" holds only for ω ≤ 3. (2) The SEMIPRIME conclusion survives anyway: the exceptional subsets form a binary linear code, and if no *pair* is exceptional its minimum weight is 4, so by the Singleton bound the false-square rate is at most 1/8 and [ω ≤ 2] is decided correctly on every squarefree N without an exceptional pair (referee Prop R). (3) **Cor 3.3(c) needs the caveat "unless S(−1) is exceptional"**: N = 3·7·19·31 has every prime ≡ 3 (mod 4), yet the test says −1 is a square ((8)(48)(360)(960) = 11520²); the smallest such product of four primes within a factor 3.6 is 67·71·199·239. (4) "Harder than the project's target" is withdrawn as framing: Cor 3.4 proves "at least as hard as QR", and QR is not known to be harder than SEMIPRIME. "Pell-sparse" is unproved: every N divisible once each by 3 and 17 is exceptional.

Thread "Test whether Dickson signs factor N", 2026-11-30. This note answers Question 6.5 of
[`work/permutation-sign.md`](permutation-sign.md) as far as it can be answered. Scripts and outputs are in
[`work/dickson-signs/`](dickson-signs/). Labels follow `SYNTHESIS.md` §0. Before labeling anything
`[proved]`, `python3 audit/counterexamples.py` was run (14/14) and each claim was checked against
`REVIEW_CHECKLIST.md`; §6 lists the checklist items that apply.

> **Bottom line.** The Dickson polynomials have a second parameter, D_k(x, a), and the sign of the
> permutation they induce on ℤ/N has a closed form for every odd N:
> sgn = ((a/N)·|T_a(ℤ/N)| / k), where T_a is the conic x² + ay² = 1 and |T_a(ℤ/N)| is its number of
> points. For a = 1 this is the circle group and PR #49's formula; for a = −1 it is φ(N), for every odd N.
> Each fixed a gives the Jacobi symbols of one hidden integer, and an oracle for those reveals exactly one
> quadratic field. **With two values of a, the oracle decides quadratic residuosity modulo N** (comparing
> two hidden fields is easy even when finding them is not). Counting residues then gives ω(N), so the
> two-parameter oracle decides SEMIPRIME on squarefree inputs. Its only failures come from Pell-equation
> coincidences, which never occur when the prime factors are within a factor 3.6 of each other.
> *[Referee 2026-11-30b: true for ω ≤ 3 only; 13·17·19·29 is a balanced exceptional modulus. The SEMIPRIME decision on squarefree inputs holds on every N with no exceptional pair, by the coding bound in the banner.]*
> Consequently, computing these signs in polynomial time, even for most k, would put quadratic
> residuosity in BPP. The route is at least as hard as quadratic residuosity, a standard cryptographic
> assumption, and so harder than the project's target *[referee: withdrawn as framing; "at least as hard as QR" is what is proved]*. On the original question: the hidden group order
> would factor N completely, and its squarefree kernel alone would factor balanced semiprimes, but
> extracting either from the signs is a hidden-quadratic-field problem with no known classical
> polynomial-time method. Whether the oracle factors N stays **open**; whether it detects square factors
> (p²q versus pq) is also open.

## Notation

- n = log₂ N, N odd. (a/m) is the Jacobi symbol; for m ≥ 1 and ε = ±1, (ε·m / k) is the Jacobi symbol of
  the integer ε·m. ω, Ω, μ, λ as in `SYNTHESIS.md` §1.
- **Dickson polynomials.** D_k(x, a) is defined by D_k(u + a/u, a) = u^k + (a/u)^k; equivalently the Lucas
  sequence V_k(P = x, Q = a). D_k(x, 1) is the family of `permutation-sign.md` Theorem 4.3.
- **Tori.** T_a is the affine conic x² + ay² = 1, a group under
  (x₁, y₁)·(x₂, y₂) = (x₁x₂ − a·y₁y₂, x₁y₂ + x₂y₁). For gcd(a, N) = 1,
  |T_a(ℤ/N)| = ∏_{p^e∥N} p^{e−1}(p − (−a/p)) (a smooth conic has p − (−a/p) points over 𝔽_p, each lifting to
  p^{e−1} points mod p^e). T_1 = C is the unit circle; T_{−1} ≅ (ℤ/N)^× by (x, y) ↦ x + y, so
  |T_{−1}(ℤ/N)| = φ(N).
- **Valid k.** k is odd, gcd(k, p² − 1) = 1 for every p ∣ N, and p ∤ k whenever p² ∣ N. Every prime
  k > N + 1 is valid for every N of that size. For gcd(a, N) = 1 and valid k, D_k(·, a) permutes ℤ/N.
- **Oracles (model L).** O(a, k) = sgn(D_k(·, a) on ℤ/N), for a ∈ ℤ with gcd(a, N) = 1 and k a prime
  with k > N + 1. **O_a** is the one-parameter oracle with a fixed. O_1 is the oracle of Question 6.5. An
  oracle algorithm receives N, runs in time poly(n), and may query adaptively.
- **Pell-exceptional set.** For x a unit mod N let S(x) = {p ∣ N : (x/p) = −1}. Call S ⊆ {p ∣ N}
  *exceptional* if |S| ≥ 2, (−1)^{Σ_{p∈S} e_p} = +1 and ∏_{p∈S}(p² − 1) is a perfect square. N is
  *Pell-free* if no S is exceptional.

## Summary

| # | statement | label |
|---|---|---|
| 1.1 | Local sign on 𝔽_p: sgn(D_k(·, a)) = ((a/p)·(p − (−a/p)) / k) | [proved] |
| 1.2 | Hensel factor on ℤ/p^e: T_a(p) = ((a/p)·p / k) | [proved] |
| 1.3 | Composite: sgn(D_k(·, a) on ℤ/N) = ((a/N)·\|T_a(ℤ/N)\| / k), every odd N, valid k | [proved] |
| 1.4 | a = 1: (\|C(ℤ/N)\|/k), PR #49's Thm 4.3; a = −1: ((−1/N)·φ(N) / k), so (φ(N)/k) for every odd N | [proved] |
| 2.1 | At primes k > N + 1, O_a is the quadratic character of ℚ(√((a/N)·\|T_a(ℤ/N)\|)); it determines exactly that square class | [proved; information only] |
| 3.1 | QR test: x is a square mod N iff O(−x, k)·O(−1, k) = +1 at random primes k; one-sided, error ≤ (1/2 + o(1))^m unless S(x) is exceptional | [proved; unconditional with O(n²)-bit primes k, O(n)-bit under GRH] |
| 3.2 | Pell gap: if p < q and (p² − 1)(q² − 1) is a square, then q > 3.6p | [proved] |
| 3.3 | With O, ω(N) is computable in time poly(n)·2^{O(ω(N))} for Pell-free N. So O decides [ω(N) ≤ 2], hence SEMIPRIME on squarefree Pell-free N, including every N whose primes lie within a factor 3.6 of each other with ω(N) ≤ 3 (and, by the referee's coding bound, [ω ≤ 2] on every squarefree N with no exceptional pair). O(±1, ·) alone decides whether every p ∣ N is ≡ 1 (mod 4), unless S(−1) is exceptional (referee) | [proved; oracle result] |
| 3.4 | Computing O, even correctly on 15/16 of the primes k for each (N, a), is at least as hard as quadratic residuosity mod N (randomized reduction) | [proved] |
| 3.5 | The twist argument gives the same QR reduction for the elliptic signs (m / #E(ℤ/N)) of `rerun-geometry.md` D.1 | [sketch] |
| 4.1 | Any multiple of the exponent of T_a(ℤ/N), for example \|T_a(ℤ/N)\|, gives the complete factorization of N in ZPP | [proved; Miller's argument] |
| 4.2 | For N = pq with p < q ≤ cp, N and the squarefree kernel of \|T_a(ℤ/N)\| give p and q after O(1 + √c) quadratic tests | [proved] |
| 5.1 | Recovering that kernel from O_a (a hidden quadratic field, given at chosen large primes) in poly(n) time | [open] |
| 5.2 | Five computable Jacobi streams, such as ((N + 1)/k), do not predict O_{−1} or O_1 (agreement 0.4957–0.5034, σ = 0.0025) | [empirical, those predictors only] |

Numerical checks: about 62,000 closed-form cases, 2,472 exhaustive QR tests with the oracle computed
directly as a permutation sign, 300,000 QR tests and 300 ω decisions at 48 bits, 600 complete
factorizations from torus orders, 400 balanced-semiprime recoveries, and a census of exceptional pairs
below 10⁶; 0 unexplained failures (§7).

---

## 1. The closed form for D_k(x, a)

Fix an odd prime p ∤ a and an odd k with gcd(k, p² − 1) = 1. Each x ∈ 𝔽_p is x = u + a/u, where u is a
root of T² − xT + a; either u ∈ 𝔽_p^× or u ∈ 𝔽_{p²} has norm u^{p+1} = a. The pair {u, a/u} is determined
by x, and D_k(x, a) = u^k + (a/u)^k.

**Theorem 1.1 (local sign)** [proved]. sgn(D_k(·, a) on 𝔽_p) = ((a/p)·(p − (−a/p)) / k).

*Proof.* If a = b² is a square, then D_k(x, a) = b^k·D_k(x/b, 1), so D_k(·, a) is D_k(·, 1) conjugated by a
scaling and followed by multiplication by b^{k−1}, a square. Its sign is that of D_k(·, 1), which is
((p − (−1/p))/k) by `permutation-sign.md` Theorem 4.3(a); here (a/p) = 1 and (−a/p) = (−1/p).

Let a be a non-square. Put c = a^{−(k−1)/2} and w = c·u^k. Then u^k + a^k/u^k = a^{(k−1)/2}(w + a/w), so
D_k(·, a) = M ∘ Φ̄, where M is multiplication by a^{(k−1)/2} and Φ̄ is the permutation of 𝔽_p induced by
{u, a/u} ↦ {w, a/w}. M has sign (a/p)^{(k−1)/2} = (−1/k). Since a is not a square, no pair is a
singleton. On the split part (u ∈ 𝔽_p^× = ⟨g⟩, u = g^t, a = g^α with α odd), set τ = 2t − α, an odd
residue mod 2(p − 1). The involution u ↦ a/u becomes τ ↦ −τ, and Φ̄ becomes τ ↦ kτ. On the inert part
(u = h^t in 𝔽_{p²}^× = ⟨h⟩ with u^{p+1} = a = h^{(p+1)β}, β odd, so t = β + (p − 1)j), set τ = 2j − β, an
odd residue mod 2(p + 1). Conjugation becomes τ ↦ −τ, and Φ̄ again becomes τ ↦ kτ. So
sgn Φ̄ = η(k, p − 1)·η(k, p + 1), where η(k, m) is the sign of τ ↦ kτ on (odd residues mod 2m)/±.

The even residues mod 2m form a copy of ℤ/m, so η(k, m) = ε(k, 2m)·ε(k, m), with ε(k, m) the sign on
(ℤ/m)/± computed in the proof of `permutation-sign.md` Theorem 4.3: for m = 2^v m′ (m′ odd), ε = 1 if
v = 1 and ε = (k*/m′)(2/k)^{v−2} if v ≥ 2, where k* = (−1/k)k. Hence η(k, m) = (k*/m′) if v = 1 and
η(k, m) = (2/k) if v ≥ 2. Exactly one of p ± 1, call it m₁, is ≡ 2 (mod 4), so
sgn Φ̄ = (k*/(m₁/2))·(2/k) = (m₁/k) by reciprocity. Altogether the sign is (−m₁/k). Finally
m₁ = p + (−1/p) = p − (−a/p), because (−a/p) = −(−1/p) when (a/p) = −1. ∎

**Lemma 1.2 (Hensel factor)** [proved]. If also p ∤ k, then T_a(p) := (∏_{x∈𝔽_p} D_k′(x, a) / p) equals
((a/p)·p / k). So by `permutation-sign.md` Lemma 1.5, sgn(D_k(·, a) on ℤ/p^e) = s_a(p)·T_a(p)^{e−1}.

*Proof.* D_k′ = k·E_{k−1}, where E_{k−1}(u + a/u, a) = (u^k − (a/u)^k)/(u − a/u). E_{k−1} has no root on
𝔽_p: a root needs (u²/a)^k = 1 with u² ≠ a, but u²/a has order dividing p ± 1. For a square a the scaling
of Theorem 1.1 gives T_a(p) = T_1(p) = (p/k) (PR #49). For a non-square a, the numerators satisfy
u^k − (a/u)^k = a^{(k−1)/2}(w − a/w), and Φ̄ permutes the pairs, so
∏_x E_{k−1}(x, a) = a^{p(k−1)/2}·(−1)^F, where F counts the pairs whose orientation Φ̄ reverses. By the
argument of `permutation-sign.md` Lemma 1.4 (a negation-closed set without fixed points), (−1)^F is the
sign of τ ↦ kτ on the odd residues mod 2(p − 1) and mod 2(p + 1). By Lerch (Lemma 1.2 there) each of those
is (−1/k)·Lerch(k, m), and the product over m = p ± 1 is (−1/k). So
T_a(p) = (k/p)·(a/p)^{(k−1)/2}·((−1/k)/p) = (k/p)(−1/k)(−1/p)^{(k−1)/2} = (−p/k). ∎

**Theorem 1.3 (composite sign)** [proved]. For odd N, gcd(a, N) = 1 and k valid for N,

  sgn(D_k(·, a) on ℤ/N) = ((a/N)·|T_a(ℤ/N)| / k),  |T_a(ℤ/N)| = ∏_{p^e∥N} p^{e−1}(p − (−a/p)).

*Proof.* ℤ/N = ∏ ℤ/p^e by CRT, all of odd size, so local signs multiply. The factor at p^e is
(((a/p)(p − (−a/p)))/k)·(((a/p)p)/k)^{e−1} = (((a/p)^e·p^{e−1}(p − (−a/p)))/k), and ∏(a/p)^e = (a/N). ∎

The symbol is the Jacobi symbol (a/N), not (a/rad N): 578 of the checked cases distinguish the two.

**Corollary 1.4.** (a) a = 1: sgn(D_k(·, 1)) = (|C(ℤ/N)|/k), the Jacobi symbol of the order of the circle
group x² + y² = 1. This is `permutation-sign.md` Theorem 4.3 rewritten:
Ψ(N)·∏p^{e−1} = |C(ℤ/N)|. (b) a = −1: sgn(D_k(·, −1)) = ((−1/N)·φ(N) / k). So the Legendre symbol of
φ(N) that Question 6.5 asked about is available for **every** odd N, not only for p ≡ q ≡ 1 (mod 4), up to
the computable factor ((−1/N)/k). (c) Mechanism: on a cyclic group of even order m, multiplication by k
has a sign that sees only k mod 4 (Lerch), but on the quotient by ±1 it sees (k*/m′), the odd part of m.
Dickson maps are power maps on tori modulo inversion, so their signs are Jacobi symbols of torus orders.
`permutation-sign.md` Proposition 4.4 is the same mechanism for (ℤ/N)^×.

*Checks* (`check_formula.py 900`, 19 s, 0 failures): Theorem 1.1 for every a ∈ 𝔽_p^×, p < 150, valid odd
k < 62 (38,336 cases); Lemma 1.2 (7,370); Theorem 1.3 on all odd N ≤ 900 with eight values of a, small
valid k and two random primes k ∈ (N + 1, 4N + 20] (15,690 cases, 2,605 non-squarefree); point counts of
T_a (341); invalid k never permute (799).

---

## 2. What one answer is, and what the large-k oracle sees

**Proposition 2.1** [proved; an information statement]. Let H_a(N) = (a/N)·|T_a(ℤ/N)| and write
H_a(N) = ±H₀t² with H₀ squarefree. For every prime k > N + 1, O_a(k) = (±H₀ / k), the value at k of the
quadratic character of K = ℚ(√H_a(N)) (trivial if H_a(N) is a square). Two inputs N, N′ give the same
oracle O_a iff H_a(N)·H_a(N′) is a square.

*Proof.* k ∤ H_a(N) because every factor p^{e−1}(p ± 1) has its prime divisors below k. Distinct quadratic
characters differ at infinitely many primes, and in fact on a set of density 1/2. ∎

So each fixed-a oracle is the splitting function of one hidden quadratic field. The proposition only
names what the oracle carries. Since the algorithm receives N, and N determines K, the field is
"information present" in the input from the start (C16). Everything that follows concerns efficient use
of the oracle. In particular, the marginal distribution of answers at random primes is uniform whenever
H_a(N) is not a square, but that is not a simulation: given N and k, the answer is determined, so any
claim that the oracle is "useless because its answers look random" would need pseudorandomness of these
symbols, which is exactly the open question (C5, C12).

---

## 3. Two parameters decide quadratic residuosity

**Theorem 3.1 (QR test)** [proved]. Let N be odd and x a unit mod N. For a prime k > N + 1 put
r(k) = O(−x, k)·O(−1, k). Then r(k) = (D / k) with D = (x/N)·∏_{p∈S(x)}(p² − 1). Hence:
(a) if x is a square mod N, then S(x) = ∅ and r ≡ +1;
(b) if x is not a square and S(x) is not exceptional, then D is not a perfect square, and for independent
uniform primes k₁, …, k_m from (X, 2X], Pr[all r(k_i) = +1] ≤ (1/2 + o(1))^m. This holds
unconditionally for X ≥ exp(C(log N)²) (primes of O(n²) bits) and, under GRH, for every X ≥ N + 2.
The test "x is a square iff all r(k_i) = +1" uses 2m oracle queries and poly(n) time.

*Proof.* By Theorem 1.3 with a = −x and a = −1 (so −a = x and −a = 1),
r(k) = ((−x/N)(−1/N)·|T_{−x}(ℤ/N)|·φ(N) / k). Here (−x/N)(−1/N) = (x/N), and
|T_{−x}(ℤ/N)|·φ(N) = (square)·∏_{p∈S}(p + 1)(p − 1), since the two orders differ only at p ∈ S, where
p − 1 is replaced by p + 1. So D is as stated. If x is a square, then (x/p) = 1 for every p and S = ∅,
which is (a). If not, S ≠ ∅. D is a perfect square iff (x/N) = (−1)^{Σ_S e_p} = +1 and ∏_S(p² − 1) is a
square, that is iff S is exceptional (|S| = 1 never qualifies, because p² − 1 is not a square). Otherwise
χ = (D/·) is a non-principal real character of conductor f ≤ 4N². Its bias on primes in (X, 2X] is
controlled by the prime number theorem for characters with the exceptional-zero term (Davenport,
*Multiplicative Number Theory*, Ch. 20): ψ(x, χ) = −δ_χ·x^{β₁}/β₁ + O(x·exp(−c√log x)) for
f ≤ exp(√log x), where δ_χ = 1 only if χ is the exceptional character. That term is negative, so it
only raises the frequency of χ(k) = −1. Hence Σ_{X<k≤2X} χ(k) log k ≤ o(X), and the log-weighted density
of χ(k) = −1 is at least 1/2 − o(1). The condition f ≤ exp(√log X) holds for X ≥ exp((log 4N²)²). Under
GRH the bias is O(√X·log²(fX)), so primes just above N suffice. ∎

*Range check (C6, A.4).* This uses one modulus f ≤ 4N² at a time, and the interval (X, 2X] is chosen far
above it: in range, like Bach's bound for the Carmichael test (`SYNTHESIS.md`, GRH note). If the announced
proof of GRH for Dirichlet L-functions stands, the O(n)-bit version is unconditional.

**Lemma 3.2 (Pell gap)** [proved]. If p < q are primes and (p² − 1)(q² − 1) is a perfect square, then
q ≥ 2p + √3·√(p² − 1) > 3.6p.

*Proof.* The two numbers have the same squarefree kernel d ≥ 2, so p and q are x-coordinates of solutions
of X² − dY² = 1: p = x_i and q = x_j with j > i, in the notation x_j + y_j√d = (x₁ + y₁√d)^j, x₁ ≥ 2.
Then q ≥ x_{i+1} = x₁x_i + √((x₁² − 1)(x_i² − 1)) ≥ 2p + √3·√(p² − 1), and for p ≥ 3 this exceeds 3.63p. ∎

Census (`exceptional.py`, primes below 10⁶): 37 kernel classes contain two or more primes, giving 42
exceptional pairs out of 3.1·10⁹. Of these, 38 have the form (p, 2p² − 1), the next Pell solution after p,
for example (3, 17), (7, 97), (11, 241), (17, 577), (577, 665857). All 42 satisfy the gap of Lemma 3.2,
checked in exact integers, and the smallest ratio is q/p = 5.67 at (3, 17). So exceptional pairs are
extremely unbalanced.

**Corollary 3.3 (ω, SEMIPRIME, sums of two squares)** [proved; oracle result].
(a) For uniform x ∈ (ℤ/N)^×, Pr[x is a square] = 2^{−ω(N)}. With O, the test of Theorem 3.1 on t random
units estimates this rate. For Pell-free N, it computes ω(N) with error δ using
t = O(2^{ω(N)}·log(1/δ)) samples, and it decides [ω(N) ≤ 2] (rate ≥ 1/4) against [ω(N) ≥ 3] (rate ≤ 1/8)
with O(log(1/δ)) samples. This step is ω ≤ QR, `ideas/rerun-complexity.md` K1a (and `SYNTHESIS.md` §1);
counting residues to count prime factors is standard, and it is the counting behind proofs that a modulus
has two prime factors (e.g. van de Graaf–Peralta, CRYPTO '87). The new step is Theorem 3.1, which puts
QR below O.
(b) SEMIPRIME is Ω(N) = 2, not ω(N) = 2 (C7). On squarefree Pell-free inputs the two coincide, so O
decides SEMIPRIME there. On the hard core of `SYNTHESIS.md` §1, balanced pq against pqr with all primes
within a factor 3.6, Lemma 3.2 rules out every exceptional set (|S| = 2 is the only even size when
ω ≤ 3), so O separates the two classes. O does **not** obviously separate pq from p²q: both have ω = 2.
QR sampled at random units is provably blind to square factors (`rerun-complexity.md` K1c), so the
QR route cannot see them, and the square class of |T_a(ℤ/p²q)| carries the extra p only inside the
hidden field. Whether O detects square factors is open; a positive answer would put SEMIPRIME below O
outright.
(c) Comparing O(1, ·) with O(−1, ·) is Theorem 3.1 with x = −1: it decides whether −1 is a square modulo N,
that is, whether every p ∣ N is ≡ 1 (mod 4), and so whether a squarefree N is a sum of two squares. That is
the congruence-weighted problem of `SYNTHESIS.md` §6.4 with g = 1[p ≡ 1 (mod 4)]. So PR #49's oracle
together with the (φ(N)/k) oracle already decides it.

*[Referee 2026-11-30b: (c) holds unless S(−1) = {p ∣ N : p ≡ 3 (mod 4)} is exceptional. N = 3·7·19·31 has every prime ≡ 3 (mod 4) and (3² − 1)(7² − 1)(19² − 1)(31² − 1) = 11520², so the comparison reports −1 as a square; 67·71·199·239 is the smallest example with four primes within a factor 3.6.]*

**Corollary 3.4 (hardness of computing the signs)** [proved]. Suppose a randomized poly-time algorithm
returns sgn(D_k(·, a) on ℤ/N) correctly, for every (N, a), on all but a 1/16 fraction of the primes k in
(X, 2X], with X as in Theorem 3.1. Then quadratic residuosity modulo Pell-free N, in particular modulo
every balanced semiprime (Lemma 3.2), is in BPP, and so is [ω(N) ≤ 2] on Pell-free N.
*Proof.* Each product r(k) is then wrong with probability at most 1/8. For a square x the frequency of
r = −1 is at most 1/8; for a non-square with non-exceptional S it is at least 1/2 − 1/8 − o(1). A threshold
at 1/4 separates them with O(log 1/δ) queries. ∎
So the two-parameter Dickson route to ω is at least as hard as quadratic residuosity, the
Goldwasser–Micali assumption. Since ω ∈ P is not known to imply QR ∈ P, this route is harder than the
project's target, not a path to it. This is a statement about this route only. It says nothing against
ω ∈ P.

*[Referee 2026-11-30b: "harder than the target" does not follow. Not knowing a reduction from QR to ω is not a separation, and a poly-time algorithm for O would decide SEMIPRIME on squarefree inputs, so it is a path. What is proved: a route through these signs must also decide QR on Pell-free N.]*

**Remark 3.5 (elliptic analogue)** [sketch]. `rerun-geometry.md` D.1 gives sgn(P ↦ [m]P on E(ℤ/N)) =
(m / #E(ℤ/N)) when every #E(𝔽_p) is odd. Twisting by x leaves the oddness condition unchanged, gives an
isomorphic curve over ℤ/N when x is a square, and changes #E(𝔽_p) = p + 1 − t_p into p + 1 + t_p at each
p ∈ S(x). So the ratio of the two sign streams is a character that is trivial for squares and
non-trivial for most non-squares, and the D.1 oracle question has the same QR lower bound. The algorithm
cannot check the oddness condition, and the oracle's behavior off that condition needs a definition. Not
checked numerically.

*Checks* (`oracle_qr.py`, 45 s). Q1 computes the oracle **directly**, by cycle-counting the permutation
D_k(·, a) of ℤ/N, and runs the test on every unit of 18 moduli (pq, p²q, pqr). It is exact on all 15
Pell-free moduli, and the fraction judged square equals 2^{−ω} exactly. On the three exceptional moduli,
51 = 3·17, 255 = 3·5·17 and 679 = 7·97, it errs on exactly the predicted classes: 8 of 32, 16 of 128 and
144 of 576 units. In an earlier run with 8 instead of 16 primes, one non-exceptional class at N = 273 was
missed, an event of probability 2^{−8}. Q2 plays the oracle by Theorem 1.3 at 48 bits (100 balanced pq,
100 p²q, 100 pqr). There were 0 wrong QR answers in 300,000 tests. The ω ≤ 2 / ω ≥ 3 decision was right
300/300 times, and it reports p²q as ω = 2, as expected.

---

## 4. From the hidden integer to the factors

**Theorem 4.1 (order ⟹ complete factorization)** [proved; Miller's argument]. Given odd N, a with
gcd(a, N) = 1, and any multiple M of the exponent of T_a(ℤ/N) with poly(n) bits (for example
M = |T_a(ℤ/N)|), the complete factorization of N can be found in expected poly(n) time.

*Proof.* Each T_a(ℤ/p^e) is cyclic of order p^{e−1}(p − (−a/p)): T_a(𝔽_p) is 𝔽_p^× or the norm-one
subgroup of 𝔽_{p²}^×, and the kernel of reduction is cyclic of odd order p^{e−1}. So its Sylow 2-subgroup is
cyclic and non-trivial, with the unique involution (−1, 0). Sample z uniformly from
((ℤ/N)[t]/(t² + a))^× and put u = z/z̄. Locally z ↦ z/z̄ maps onto the norm-one group (Hilbert 90 for the
unramified extension), so u is uniform in T_a(ℤ/N), and a non-invertible norm gives a factor by gcd.
Write M = 2^v m′ with m′ odd, and square u^{m′} until it reaches (1, 0). The last element h before that
satisfies h ≡ (±1, 0) modulo each p^e. If the signs are not all equal, gcd(h_x − 1, N) is a proper
factor. As in Miller's argument, the 2-power orders of u^{m′} at two distinct primes agree with
probability at most 1/2. M also works for every divisor of N, so recursion together with perfect-power
and primality tests gives the full factorization. ∎ For a = −1 this is Miller (1976) for φ(N); for
a = 1 it is the p + 1 analogue. Treat it as folklore. In fact D_k(x, 1) = V_k(x, 1) is the Lucas sequence
that Williams' p + 1 method (1982) evaluates: that method computes D_M(x, 1) mod N for a smooth M and takes
gcd(D_M(x, 1) − 2, N). The same polynomials factor N when M is a multiple of a local torus order, and
give the Jacobi symbol of the global order as the sign of the permutation they induce.

**Proposition 4.2 (kernel ⟹ factors, balanced semiprimes)** [proved]. Let N = pq with p < q ≤ cp. Given
N, a and the squarefree kernel H₀ of |T_a(ℤ/N)|, the following finds p and q after O(1 + √c) quadratic
tests. The sign (−a/N) leaves at most two hypotheses for |T_a| = (p ∓ 1)(q ∓ 1): N + 1 ∓ s if
(−a/N) = 1, or N − 1 ± (q − p) if (−a/N) = −1, with s = p + q ∈ [2√N, (1 + c)√(N/c)] and
0 < q − p ≤ (c − 1)√(N/c). Under each hypothesis |T_a| lies in a known window [L, L + W] with
L = N(1 − o(1)), of width W ≤ ((1 + c)/√c − 2)√N for N + 1 ∓ s and W ≤ 2(c − 1)√(N/c) for the mixed case.
Enumerate the t with H₀t² in the window; there are at most 1 + W/(2√(L·H₀)) ≤ 1 + √c + o(1) of them.
Each gives s or q − p, and a perfect-square test of s² − 4N or (q − p)² + 4N gives p and q. ∎
For unbalanced semiprimes the count grows like √(q/p), so the kernel no longer suffices efficiently.

*Checks* (`from_order.py`, under 1 s). Theorem 4.1 for a ∈ {1, −1, random}: complete factorization in
600/600 cases with N of shape pq, pqr, pqrs, p²q and p³q²r (20-bit primes). Proposition 4.2: 400/400
balanced 64-bit semiprimes recovered from (N, H₀), for a = −1 (H = φ(N)) and a = 1 (H = |C(ℤ/N)|). At
most 2 candidates were tested for any N.

---

## 5. Recovering the hidden field: the open step

By §2 and §4, "does O_a factor N?" is, for balanced semiprimes, exactly the following question.

**Problem 5.1 (hidden quadratic field)** [open]. Given N and an oracle for k ↦ (H/k) at primes k > N + 1,
where H = H_a(N) is unknown but known to lie in a window [L, L + W] with W = O(√N), find the squarefree
kernel of H in poly(n) time.

What is known about it:

- **Information.** O(log W) random queries already single out H₀ among the window's candidates (each
  wrong square class disagrees at about half the primes). That is information present, not computation.
- **Brute force.** Testing every candidate in the window costs O(W) = O(√N), slower than Pollard–Strassen's
  N^{1/4}, let alone the number field sieve. So no known use of the oracle beats known factoring algorithms.
- **Reciprocity hides the modulus at every level.** (H/k) = ±(k/H′) with H′ the odd part of H, so the
  oracle evaluates a Dirichlet character of unknown modulus. Queries k = f(N) give
  (f(N)/H′) = (f(u)/H′) with u = N mod H = s − 1 for a = −1. That is a Jacobi symbol whose numerator and
  modulus are both hidden. Each flip of the Euclid descent meets a hidden quantity, so the descent that
  computes Jacobi symbols has nothing to run on.
- **Hidden period.** If queries at every odd k were allowed (model S), k ↦ (H/k) would be periodic with
  period dividing 4H₀. Classical period finding for an exponentially long period has no known efficient
  method; quantum period finding would work, but a quantum computer factors N directly (Shor), so that is
  moot. In model L the queries are only primes above N, which carry no group structure for Fourier
  sampling. Generic query lower bounds do not apply either, since N determines the period (C16).
- **Small k (model S).** At a small prime ℓ the answer is one bit of (p mod ℓ, q mod ℓ). These are
  bounded-period features, the regime of `permutation-sign.md` Proposition 6.4. Assembling them into p mod
  M by CRT is a list problem with about ℓ/2 candidates per prime. Counting candidates, a residue class mod
  M ≈ N^{1/4} (enough for Coppersmith) is pinned only to one of about N^{1/4}·2^{−Θ(n/log n)} classes
  [heuristic].
- **Related assumptions.** Damgård (CRYPTO '88) proposed Legendre and Jacobi symbol sequences as
  pseudorandom generators. In the Legendre PRF the modulus is public and a shift is hidden. Here the
  numerator is hidden and the modulus is chosen by the algorithm. We found no reference that treats this
  variant.
- **A scoped null** (`predictors.py`, 40,000 pairs (N, k) over 200 balanced 64-bit semiprimes):
  (φ(N)/k) and (|C(ℤ/N)|/k) agree with ((N + 1)/k), ((N − 1)/k), (N/k) and ((N + 1 ∓ 2⌈√N⌉)/k) in
  0.4957–0.5034 of cases (σ = 0.0025). This rules out those predictors only.

So no classical polynomial-time reduction from factoring to O_a, or to O, is known, and none is ruled
out. The two-parameter oracle sits between QR and FACTOR: QR ≤ O by Theorem 3.1, and O ≤ FACTOR trivially.
In the map of `rerun-complexity.md` K1 this reads ω ≤ QR ≤ O ≤ FACTOR. Where a single O_a sits relative
to QR is open in both directions.

---

## 6. Answers to the three questions, and checklist notes

1. *Can the signs be computed in poly(log N) time without the factors?* Not by any known method. For
   the two-parameter family, doing so (even for most k) would put quadratic residuosity mod N in BPP
   (Corollary 3.4). For a single fixed a, including the a = 1 family of PR #49 and the a = −1 family that
   gives (φ(N)/k), no reduction in either direction is known.
2. *Does an oracle recover φ(N) or factor N?* The hidden integer would factor N completely
   (Theorem 4.1), and its squarefree kernel would factor balanced semiprimes (Proposition 4.2). The oracle
   shows only that kernel, as a hidden quadratic field, and extracting it is Problem 5.1, which is
   **open**. As a hidden-period problem it is easy only for a quantum computer, which is moot.
3. *Does it decide SEMIPRIME?* The two-parameter oracle does on squarefree inputs, outside a Pell-sparse
   set that contains no balanced instance (Corollary 3.3). *[Referee 2026-11-30b: the exceptional set does contain balanced instances with ω ≥ 4 and has positive density, but the SEMIPRIME decision is still correct on every squarefree N with no exceptional pair, which includes every balanced N.]* It computes ω, not Ω; detecting p²q is open.
   For one fixed a no method is known.

Checklist: A.1, the oracle, the query distribution and the error are stated in the Notation and in
Theorem 3.1. A.2,
§2 is labeled an information statement, and §3–§4 are poly-time reductions. A.3, every §3 result is an
oracle result. A.4, one modulus ≤ 4N² per test, in range (§3). A.5, §2 explains why uniform marginals are
not a simulation. A.6, "QR ∈ BPP^O" is a reduction to the oracle, not a separation. A.9, see §8. C7, §3
decides ω, and SEMIPRIME only on squarefree N. C15 is not triggered: the oracle algorithm gets N and
unrestricted polynomial-time computation.

---

## 7. Reproduction

Standard library only (Python ≥ 3.8). Run from `work/dickson-signs/`. `dsign.py` holds the helpers and
imports `../permutation-sign/psign.py`.

| script | checks | runtime | result |
|---|---|---|---|
| `check_formula.py 900` | T1 Thm 1.1 (38,336), T2 Lemma 1.2 (7,370), T3 Thm 1.3 (15,690; 2,605 non-squarefree; 578 that pin (a/N)), T4 point counts (341), T5 invalid k (799) | ~19 s | 0 failures ([`check_formula.out`](dickson-signs/check_formula.out)) |
| `oracle_qr.py` | Q1 direct-sign QR test on every unit of 18 moduli; Q2 closed-form oracle at 48 bits, 300,000 QR tests, 300 ω decisions | ~45 s | errors only on the 3 predicted exceptional moduli ([`oracle_qr.out`](dickson-signs/oracle_qr.out)) |
| `exceptional.py 1000000` | Pell classes of sqf(p² − 1) for p < 10⁶ | <1 s | 42 exceptional pairs, all satisfying Lemma 3.2's gap; smallest q/p = 5.67 ([`exceptional.out`](dickson-signs/exceptional.out)) |
| `from_order.py` | Thm 4.1 (600 factorizations), Prop 4.2 (400 balanced semiprimes) | <1 s | all succeed ([`from_order.out`](dickson-signs/from_order.out)) |
| `predictors.py` | §5 scoped null for five computable Jacobi streams | ~5 s | agreement 0.50 ± 0.004 ([`predictors.out`](dickson-signs/predictors.out)) |

---

## 8. Prior art

- Dickson permutation criterion (gcd(k, p² − 1) = 1) and cycle structure: Lidl, Mullen and Turnwald,
  *Dickson Polynomials* (1993); Lidl and Müller on the cycle structure of Dickson permutations. A
  parity of the local permutation may follow from the known cycle structure; we did not check, so
  Theorem 1.1 is labeled proved here but not claimed new. The composite closed form, the role of the conic
  order and the QR reduction were not found in the sources consulted. Checklist A.9 asks for a wider
  search before any novelty claim.
- Miller (1976): φ(N) factors N. Williams (1982): the p + 1 method uses the same tori. Bach–Miller–Shallit
  (1986): σ(N) factors N.
- van de Graaf and Peralta, "A simple and secure way to show the validity of your public key" (CRYPTO
  '87): the fraction of quadratic residues reveals the number of prime factors, the step used in
  Corollary 3.3(a). Within the project that step is `ideas/rerun-complexity.md` K1a, and K1c is the
  multiplicity blindness quoted in Corollary 3.3(b).
- Damgård, "On the randomness of Legendre and Jacobi sequences" (CRYPTO '88): Legendre-symbol
  pseudorandomness with a hidden shift; §5 concerns a hidden-numerator variant.
- Davenport, *Multiplicative Number Theory*, Ch. 20: the prime number theorem for characters with the
  exceptional-zero term, used in Theorem 3.1.

---

## 9. Verdict and next steps

- **Proved:** the closed form for every Dickson family D_k(x, a) on every odd N, with the conic order
  |T_a(ℤ/N)| as the hidden integer (φ(N) at a = −1); the QR reduction from two parameters, with its
  exceptional set pinned to Pell coincidences that balanced inputs avoid when ω ≤ 3 *[referee: not when ω ≥ 4]*; the resulting ω and squarefree
  SEMIPRIME decisions relative to the oracle; QR-hardness of computing the signs; factorization from the
  order, and from its kernel for balanced semiprimes.
- **Open:** whether O_a, or O, factors N (Problem 5.1); whether O detects square factors; where a single
  O_a sits relative to QR.
- **For the project:** Question 6.5 changes from "an oracle with many bits about φ(N)" to two sharper
  facts. Two Dickson parameters are already QR-hard, so this route to ω is at least as hard as quadratic
  residuosity. Factoring from them would need to extract a hidden quadratic field, a problem with no known
  classical handle.
- **Next, cheapest first:** (1) check Remark 3.5 numerically on small N; (2) test whether O separates
  pq from p²q on small N (an exhaustive search over a ∈ (ℤ/N)^× and small k for a distinguishing statistic);
  (3) the prior-art search of §8; (4) a reduction, in either direction, between a single O_a and a known
  problem (QR of a fixed element, the sum-of-two-squares decision, μ).
