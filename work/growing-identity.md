# Growing-shape identities for SEMIPRIME

> **Referee 2026-11-30b** ([referee report](../audit/referee-2026-11-30b.md) §5). Prop 0, Lemma L, Cor 1′, Thm A, Thm B, B′, Cor B1–B3, Lemma C, Thm C and Prop K were re-derived and checked; they stand, with Thm A and Thm C restricted to their models as labelled. Thm A also rests on PR #45's (F2) and (F3), not re-audited. The census's K1 column (7, 12, 23, 47, 84, 172 up to 10⁹) and its Ω = 2 counts (8,168 and 15,153 up to 10¹²) were recounted independently and match. Two scope notes. "Every Korselt-type certificate is a factorization" means kernel tests on a uniformly samplable group containing the constants, or a full norm-one torus, with pass rate ≥ 1/poly(n). And Cor B3 answers SYNTHESIS §6.1 step (c) only for uniformly sampled kernels: the step named AKS-type subgroups ⟨X + a⟩, which Thm C covers at size-fixed shapes and which stay open under AKS's own shape rule (§9). Prop 0(b)'s program Ĉ moves constants between rings, so it lies in the read-out model M4, not among the pure programs of §1.

*Work note, 2026-11-30. It continues [`semiprime-identity.md`](semiprime-identity.md) (PR #45), which
closed AKS-style identities of fixed shape, and takes up R2 of
[`../ideas/rerun-merged.md`](../ideas/rerun-merged.md) §3.4 and C2 and C16 of
[`../ideas/rerun-algebraic.md`](../ideas/rerun-algebraic.md). Labels as in SYNTHESIS §0.
`python3 audit/counterexamples.py` passed 14/14 before any claim here was labelled. Scripts and
outputs are in [`growing-identity/`](growing-identity/).*

## 0. Result

- **No candidate identity.** Ten growing-shape families were evaluated with AKS's shape rule in two
  size regimes: introspection and its Frobenius-cycle and twisted forms, a trace test, a norm-Fermat
  test, growing Fermat bases and a Lucas-type torus test, with Korselt and a factor-using oracle as
  controls. On every odd N in [1001, 100001] and on 4,400 random balanced 48- and 62-bit pq and
  pqr, none separates Ω = 2 from Ω = 3 (§8).
- **Unrestricted, the question is whether SEMIPRIME ∈ P (Prop 0) [proved, elementary].** Once the
  ring may grow with N, Boolean combinations of zero tests read N exactly by CRT, and a program
  that may move constants between rings needs only one zero test. So a poly-time uniform family of
  growing-shape identity tests for SEMIPRIME exists iff SEMIPRIME ∈ P (iff SEMIPRIME ∈ P/poly for
  non-uniform families). A general no-go theorem for growing shapes would be a circuit lower bound
  for a problem in NP ∩ coNP. Every negative result below is therefore stated for a restricted,
  conjunctive form and keeps that restriction (checklist A.3, C15).
- **Where the fixed-shape proof stops (SYNTHESIS §6.1, step (a)).** Theorem 1 of PR #45 needs an
  auxiliary prime s′ ≡ 1 modulo the periods ℓ^{ord_r ℓ} − 1. At AKS shapes these periods have
  80,000 to 1.5 million bits for 48- to 127-bit N, and 400 to 5,800 bits even at shapes r ≈ log N
  (§3.2). So N′ = N·s′ is vastly larger than N and runs a different program. By Prop 0, no
  construction can produce fooling pairs for growing shapes in general.
- **Lemma L (local verdict) [proved; 0 mismatches on 299 random programs].** For N = p·m, any
  identity program reduces mod p to the same program over 𝔽_p[X]/(X^r − 1) with each g^{P(N)}
  replaced by ∏_i σ_{p^i}(g)^{e_i m^i}. This is the growing-shape form of "the cofactor survives
  only as an exponent".
- **Theorem A [proved, model: nested conjunctions of pure fixed-shape identities].** Suppose the
  conjunction of Π_1, …, Π_{J(N)}, with J nondecreasing, accepts every large semiprime. Then it
  accepts every N whose prime factors avoid an explicit finite set of bad primes of those
  identities. For AKS identities with a = 1 the bad set is {2} together with the shapes, so the
  family is trial division by its own shapes.
- **Theorem B [proved; a reduction, folklore in the Carmichael case].** Take a kernel test
  [x^E·σ(x)^{−1}·χ(x) = 1] on a group that contains (ℤ/N)^×, or on a norm-one torus. If it passes
  with probability ε, then λ(N) divides an explicit M of O(n + 1/ε) bits, and Miller's method
  factors N. So every Korselt-type certificate is a factorization. A kernel test that certified
  Ω ≥ 3 on a δ-fraction of balanced pqr would factor a δ/2-fraction of balanced semiprimes. The
  Korselt route to SEMIPRIME is at least as hard as average-case semiprime factoring. In a group
  containing the constants, an introspective subgroup has pass rate at most
  (k·g)²/((p − 1)(q − 1)) at N = pq, with g = gcd(p − 1, q − 1), so it cannot be full at every
  semiprime (Cor B3). This answers `rerun-algebraic.md` C16 and SYNTHESIS §6.1 step (c), except for
  subgroups given by generators rather than sampled uniformly, such as AKS's ⟨X + a⟩, which are
  Theorem C's subject.
- **Theorem C [proved, elementary plus Siegel–Walfisz; model: introspection conjunctions at a
  shape fixed by the size].** In 𝔽_p[X]/(X^r − 1), the cofactors m with (X + a)^m = X^m + a for all
  a ∈ A lie in at most r residue classes modulo a number ≥ C(d + |A|, |A| + 1), where d = ord_r(p).
  So at a shape r(n) ≥ n^{1+δ}, introspection identities accept a vanishing fraction of balanced
  semiprimes (n^{−1/3+o(1)} at r ≈ n²). Shapes chosen from N itself, as AKS chooses them, are not
  covered.
- **Korselt census to 10¹² (SYNTHESIS §6.1, step (b)).** Nine Korselt-type families were run on
  every odd squarefree pqr ≤ 10¹². The enumeration matches brute force to 10⁶, and the
  three-prime Carmichael column matches Pinch's counts (1,000 at 10¹²). Coverage of Ω = 3 falls
  from 5.9·10⁻² at 10⁴ to 7.4·10⁻⁸ at 10¹², and the number certified grows like X^{0.25}.
  - On Ω = 2: K1 and K2 never fire (proved). Every torus family fires only on twin-prime
    products p(p + 2) (proved), and T(−3) accepts all 8,168 of them with p ≥ 5 below 10¹². The
    Fermat pass-rate family fires exactly on p(2p − 1) and p(3p − 2).
  - All 4,048 certificates below 10⁹ (one per family and accepted pqr; 1,781 distinct pqr) were
    turned into factorizations from the certificate alone, and Chernick Carmichael numbers of up
    to 1,021 bits were completely factored from N − 1 (§7).
- **Cross-characteristic probe.** 1,160 local identities in 𝔽_p[X]/(X^r − 1) were evaluated on
  every m ≤ 2·10⁵. Once classes divisible by a prime factor of the period are removed, none
  separates prime m from m = q₁q₂ (max |z| = 2.7, none above 3). A first run gave z = 7.8. It came
  from m ≡ 0 (mod 17), where 17 | 101² − 1: trial division, as the fixed-shape theory predicts
  (§8.3).
- **Side finding.** python-flint 0.9.0's `fmpz.is_prime()` did not return within 100 s on some
  127-bit Carmichael numbers that are strong pseudoprimes to base 2, for example
  35829551005176608853992685119210691241 = (6k + 1)(12k + 1)(18k + 1). sympy's BPSW test rejects it
  in 0.3 ms. The scripts use `is_probable_prime()`.

**What this does not say (C15, C17, C18).** Nothing here is evidence that SEMIPRIME is hard.
Theorems A and C are about restricted identity forms, not about programs with read-out, size or
integer representatives. Theorem B is a reduction from a certificate to a factorization, not a hardness result, and
SEMIPRIME is not known to be factoring-equivalent. Prop 0 says the unrestricted question *is* the
P question, not that its answer is negative.

## 1. Models

Notation: n is the bit length of N; R_N = (ℤ/N)[X]/(X^r − 1) with r prime and r ∤ N;
σ_k : X ↦ X^k (an automorphism when gcd(k, r) = 1); d_p = ord_r(p).

A **program** is a straight-line program over one or more rings (ℤ/N)[X]/(f_i), f_i ∈ ℤ[X] monic.
It may use constants from ℤ[X], ring operations, the maps σ_k, and powers g ↦ g^{P(N)} with
P ∈ ℤ_{≥0}[x]. A program is **pure** if, as in PR #45, its coefficients do not depend on N and its
matrices are semisimple. Outputs are zero tests mod N. The **shape** is the list of f_i. The ladder
of models:

| model | shape | form of the test | status |
|---|---|---|---|
| M0 fixed shape | fixed | any Boolean combination of zero tests, Jacobi symbols, N mod M₀ | closed: Thm 1 of PR #45, [proved, model] |
| M1 nested | identities Π_1, Π_2, … fixed; N runs Π_1, …, Π_{J(N)} with J nondecreasing | conjunction of zero tests | closed for pure identities: Thm A |
| M2 per size | depends on n only ("oblivious") | conjunction of zero tests | introspection conjunctions accept a vanishing fraction of balanced semiprimes when r ≥ n^{1+δ}: Thm C; open in general |
| M3 per input | r = r(N), e.g. AKS: least prime r ∤ N with ord_r(N) > B(N) | conjunction of zero tests | open; screened numerically (§8) |
| M4 read-out | any of the above | Boolean combinations of zero tests, or constants moved between rings | equals P (P/poly non-uniformly): Prop 0 |
| kernel tests | any | random x; accept iff ψ(x) = 1 | certificates are factorizations: Thm B |

The numerics use AKS's rule (M3) in two regimes: "mod", B = ⌊log₂ N⌋ (r ≈ n), and "aks",
B = ⌊log₂² N⌋ (r ≈ n², AKS's own size).

## 2. The boundary: growing shapes read N

**Proposition 0 [proved, elementary].** Let R be least with ∏_{primes r ≤ R} r > 2^n (R ≈ 0.69n),
and let N be an odd n-bit integer with no prime factor ≤ R.

(a) *Read-out.* In (ℤ/N)[X]/(X^r − 1), X^N = X^{N mod r}. The zero tests [X^N − X^j = 0], j < r,
give N mod r. Over all primes r ≤ R they give N by CRT. Every predicate with circuits of size s is
therefore a Boolean combination, of circuit size s + poly(n), of O(n²) zero tests of programs of
size O(n).

(b) *One zero test.* In (ℤ/N)[X]/(Φ_r), S_{r,c} := Σ_{i<r} (X^N·X^{r−c})^i equals the constant
r·[N ≡ c (mod r)]. If N ≡ c the summand is 1. Otherwise X^N·X^{r−c} = X^j with j ≢ 0 (mod r), and
Σ_i X^{ij} = Φ_r(X) = 0. Suppose the program may use a constant computed in one ring as a constant
in another (equivalently, may read a constant coefficient). Encode a Boolean value b as K·b, where
K is a product of the r's and so a unit mod N: AND multiplies the encodings and NOT maps y to
K − y. The program tracks each gate's K mod N in a shadow copy of the circuit (leaves r, AND
multiplies, NOT keeps its input's K), so no large integer constants are needed. Then every
circuit C of size s on the bits [N ≡ c (mod r)] becomes a pure program Ĉ of size O(s + R³), and
one zero test [K_out − Ĉ = 0] decides C(N). (r^{−1} mod N is not an integer constant, so the
factor r of S_{r,c} is carried along as a scale rather than divided out.)

(c) *Consequence.* For any set L of odd integers: L (restricted to N without prime factors ≤ R,
the rest being trial division) has a poly-time uniform family of tests of form (a) or (b) iff
L ∈ P; non-uniformly, iff L ∈ P/poly. The ⇐ direction composes CRT reconstruction with an
algorithm for L. The ⇒ direction holds because a poly-size program over poly-size rings is
evaluated in poly time.

*Checked* (`local_checks.py` Part D): 64-, 256- and 1024-bit N were recovered exactly from zero
tests over r ≤ 53, 197, 743; one zero test in (ℤ/N)[X]/(Φ₁₃) decided "N mod 13 ∈ {1, 4, 9}".

**Remarks.**

1. This is checklist C3 (CRT on small moduli) applied to identity programs. A growing family of
   congruence tests is a function of N mod D only for a D that exceeds N (C13).
2. `rerun-algebraic.md` C2(a) asks to "prove the generic-exponent lower bound: no poly-size
   identity separates Ω = 2 from Ω = 3 on the hard core". With a fixed ring this is Theorem 1 of
   PR #45. With a growing ring and Boolean or read-out outputs it is equivalent to SEMIPRIME ∉ P/poly
   on that distribution: a circuit lower bound for a language in NP ∩ coNP (certificates: the
   factorization with primality proofs). It is not a restricted-model question there.
3. **What Prop 0 does not cover.** A conjunction of zero tests in several rings is one zero test in
   their product, and there ring operations act componentwise. σ_m moves values only from the
   component of ζ^m to that of ζ, so, roughly, a component of order d receives N only through
   N mod d and through exponents. Without read-out, the CRT reading of (a) is unavailable. AKS has this
   conjunctive single-ring form, and so do models M1–M3. That is where restricted no-go results
   can live, and where §4 and §6 put them.
4. A shape rule (M3) adds a case split on r(N), itself a function of N modulo small primes. A no-go
   for M3 has to handle that channel.

## 3. The local verdict

**Lemma L [proved, elementary].** Let N = p·m with p prime, p ∤ r, and let Π be a program over
(ℤ/N)[X]/(X^r − 1) with constants in ℤ[X], ring operations, σ_k, and powers g^{P(N)} with
P(x) = Σ_i e_i x^i ∈ ℤ_{≥0}[x]. Then Π(N) mod p is the value of the program Π_p(m) over
𝔽_p[X]/(X^r − 1) in which every g^{P(N)} is replaced by ∏_i σ_{p^i}(g)^{e_i m^i}.

*Proof.* In characteristic p, g(X)^p = g(X^p) = σ_p(g), so g^{N^i} = (g^{p^i})^{m^i} =
σ_{p^i}(g)^{m^i}. ∎

*Checked* (Part V): 299 random programs on random 40-bit pq and pqr, r ≤ 23, exponent polynomials
of degree ≤ 2: 0 mismatches.

### 3.1 What it says

At p, the cofactor enters only through exponents, and p enters only through σ_{p^i}, that is,
through p mod r. With one fixed shape and p ≡ 1 (mod r) this is (F3) of PR #45. Two things change
when shapes grow:

- The local verdict depends on m mod (p^{d_p} − 1), the exponent of (𝔽_p[X]/(X^r − 1))^×, and that
  exceeds m once p^{d_p} > m. The cofactor is fully present (C1–C4). This is information, not an
  obstruction.
- With several shapes the local program also sees p mod r for every r ≤ R, hence p itself. This is
  the channel Prop 0 uses. Prop 0's program has local verdict C(N) at every p | N; for the SEMIPRIME
  circuit that verdict is exactly "m is prime" (N squarefree). So if SEMIPRIME ∈ P, the
  cross-characteristic primality problem (XCP, `rerun-algebraic.md` C2) has a solution in the
  read-out model, and XCP is not a restricted question there. Restricted versions of XCP are the
  meaningful ones; Theorem C is one.

### 3.2 Where Theorem 1's construction stops

Theorem 1 builds N = st and N′ = s·s′·t with s′ ≡ 1 modulo lcm(T_s, T_t, …), where
T_ℓ = ℓ^{ord_r ℓ} − 1 is the period of the local verdict at ℓ. At a growing shape that modulus grows
with r (`local_checks.py` Part S, balanced N = st, bound log₂((s^{d_s} − 1)(t^{d_t} − 1))):

| N | regime | r | ord_r(s) | ord_r(t) | s′ must be ≡ 1 modulo a number of up to |
|---|---|---|---|---|---|
| 48-bit | mod | 53 | 4 | 13 | ~404 bits |
| 48-bit | aks | 2243 | 1121 | 2242 | ~79,643 bits |
| 64-bit | mod | 71 | 7 | 70 | ~2,426 bits |
| 64-bit | aks | 4013 | 4012 | 2006 | ~190,956 bits |
| 127-bit | mod | 131 | 26 | 65 | ~5,768 bits |
| 127-bit | aks | 16127 | 8063 | 16126 | ~1,533,749 bits |

So s′, and with it N′, is far larger than N. N′ has a different size, so in M2 or M3 it runs a
different program and the pair proves nothing. This is the step SYNTHESIS §6.1(a) asked about,
confirmed and quantified. By Prop 0 the failure is not a weakness of this construction: a general
fooling-pair theorem for growing shapes with read-out would be a circuit lower bound.

## 4. Nested conjunctions (Theorem A)

First a strengthening of Corollary 1 of PR #45. For a pure fixed-shape program Π, call a prime
**bad** if it is 2, is ramified in the eigenvalue field K, or divides the norm of a nonzero
eigenvalue or a denominator of the diagonalizing matrices (the "good" primes of PR #45 §2.1 are the
others).

**Corollary 1′ [proved, model: pure fixed-shape zero tests mod N^κ].** If the zero test
[N^κ | Π(N)] holds for every sufficiently large semiprime, then Π(m) = 0 exactly for every m whose
prime factors are all good (and at which the exponent polynomials are positive). So the test accepts
every such N, whatever its factorization.

*Proof.* (i) Π(t) = 0 for every good prime t. For good s splitting completely in K, (F3) gives
Π(st) ≡ Π(t) (mod s), and s | Π(st) by hypothesis. Infinitely many s qualify, so Π(t) = 0.
(ii) Let m be odd with good prime factors and Q = rad(m). The field K ∩ ℚ(ζ_Q) can ramify only at
primes dividing Q, and cannot ramify there because K does not. By Minkowski it is ℚ, so
Gal(K(ζ_Q)/ℚ) = Gal(K/ℚ) × (ℤ/Q)^×.
Chebotarev gives a good prime ℓ, split completely in K, with ℓ ≢ 1 (mod q) for every q | Q, so
gcd(m, ℓ − 1) = 1. Take 𝔩 | ℓ; the exponent of (O_K/𝔩)^× is ℓ − 1. By (F2), on the class of m
modulo ℓ − 1 each entry of Π is an 𝔩-adic analytic function. That class is coprime to ℓ − 1, so it
contains infinitely many good primes (Dirichlet), and Π vanishes on them by (i). By Strassmann, Π
vanishes on the whole class, in particular at m. ∎

**Theorem A [proved, model: nested conjunctions of pure fixed-shape identities].** Let Π_1, Π_2, …
be pure fixed-shape programs, J nondecreasing and unbounded, and
T(N) = ∧_{j ≤ J(N)} [N^{κ_j} | Π_j(N)]. If T accepts every sufficiently large semiprime, then T
accepts every N none of whose prime factors is bad for Π_1, …, Π_{J(N)} (at which the exponent
polynomials are positive).

*Proof.* Each Π_j is run on every N with J(N) ≥ j, which includes all large semiprimes, so Π_j holds
on all large semiprimes. Apply Corollary 1′ to each Π_j. ∎

**The AKS case.** For Π_{r,a} = (X + a)^N − X^N − a in ℤ[X]/(X^r − 1), r an odd prime, a ≥ 1: K =
ℚ(ζ_r), the eigenvalues of X + a are 1 + a and ζ^i + a, the product of their norms is
(1 + a)·Φ_r(−a) = a^r + 1, and the discrete Fourier matrix has denominator r. So the bad primes of
Π_{r,a} divide 2r(a^r + 1). For a = 1 this is {2, r}. A nested conjunction of a = 1 introspection
identities that accepts all large semiprimes is trial division by its shapes. In general the bad
set has at most Σ_j r_j log₂(a_j + 1)/(k − 1) primes in [2^{k−1}, 2^k), so a poly-size family rejects
a negligible fraction of balanced pqr.

**Scope.** Nested means a larger N runs every identity a smaller N ran. AKS itself is not nested:
it uses only r(N) and a ≤ ℓ(N). Per-size families (M2) are the escape, and Prop 0 shows they reach
P once read-out is allowed. Theorem A says growth helps only if the identities used at size n need
not hold at other sizes.

## 5. Kernel tests (Theorem B)

**Theorem B [proved; a reduction].** Let H be a finite abelian group containing (ℤ/N)^× in which
one can sample uniformly and compute, for example R_N^×. Let E = E(N) ≠ 1 be a poly-time computable
integer, σ an automorphism of H fixing (ℤ/N)^×, and χ a computable character of H of order k with
values in the roots of unity of H (for instance ±1). Put
ψ(x) = x^E·σ(x)^{−1}·χ(x), a homomorphism. If Pr_x[ψ(x) = 1] ≥ ε, then

  λ(N) | M := k·L_ε·(E − 1), where L_ε = lcm(1, …, ⌊1/ε⌋),

and N can be completely factored in randomized time poly(n, log|E|, 1/ε).

*Proof.* The pass rate is 1/|ψ(H)|, so |ψ(H)| ≤ 1/ε and the exponent of ψ(H) divides L_ε. For a
constant c, σ(c) = c, so ψ(c) = c^{E−1}χ(c). Raising to L_ε and then to k gives c^M = 1 for every
c ∈ (ℤ/N)^×, so λ(N) | M. Given a nonzero multiple of λ(N), Miller's algorithm factors N
(Miller 1976). log₂ L_ε ≈ 1.44/ε. ∎

**Theorem B′ (tori) [proved; a reduction].** The same holds for H = T_d(ℤ/N), the norm-one torus of
(ℤ/N)[√d], with ψ(x) = x^E: pass rate ≥ ε gives exp T_d(ℤ/N) | L_ε·E. For squarefree N,
T_d(ℤ/N) = ∏_p T_d(𝔽_p) with each factor cyclic of even order p − (d/p), so Miller's
square-root-of-1 argument works in the torus: a nontrivial square root of 1 is ≡ ±1 componentwise,
and gcd(x₀ − 1, N) splits N.

**Corollaries.**

- **B1. Certificates are factorizations.** Carmichael (K1: E = N, pass rate 1), the inert torus
  (T(d): E = N + 1), the Lucas torus (L(d): E = N − (d/N)), and Fermat pass rate ≥ 1/3 (D3:
  M = 6(N − 1)) all hand over a multiple of the exponent. So does any test whose passing set lies
  inside such a kernel, by monotonicity: for example strong liars, which are Fermat liars. K2 (p + 1 | N + 1 for all p) does
  so for every d inert at some p | N, and a blind search over small d finds one (§7).
- **B2. Dense certification would factor semiprimes.** Suppose a kernel test passes with rate
  ≥ ε on a δ-fraction of balanced three-prime products N·s (N a balanced n-bit semiprime, s a
  prime of the same size as N's factors). Then a randomized algorithm factors a δ/2-fraction of
  balanced n-bit semiprimes in time poly(n, 1/ε, 1/δ). Given N, pick s, compute M(N·s), and run
  Miller on N with M: λ(N) | λ(N·s) | M whenever the test passes on N·s. By Markov, for a
  δ/2-fraction of N a δ/2-fraction of s work. A SEMIPRIME test that rejects Ω = 3 through such
  certificates needs them on almost all pqr, so it factors semiprimes on average.
- **B3. Introspective subgroups.** {g : g^N = σ_N(g)} is the kernel of ψ with E = N, σ = σ_N. If it
  had index ≤ 1/ε at every semiprime, Theorem B would factor every semiprime. SYNTHESIS §6.1 step
  (c) looks for such subgroups that are "full at every semiprime". With an efficiently
  sampleable group containing the constants, that target is at least as hard as factoring
  semiprimes. The hypothesis is also false at almost every semiprime, unconditionally. Let
  C = (ℤ/N)^× and K = ker ψ. Then [H : K] ≥ [C : C ∩ K], and C ∩ K = {c : c^{N−1}χ(c) = 1} lies in
  {c : c^{k(N−1)} = 1}. For N = pq, N − 1 ≡ q − 1 (mod p − 1), so that group has
  gcd(k(q − 1), p − 1)·gcd(k(p − 1), q − 1) ≤ (k·g)² elements, g = gcd(p − 1, q − 1). The pass rate is
  therefore at most (k·g)²/((p − 1)(q − 1)). It is ≥ ε only if ((p − 1)/g)·((q − 1)/g) ≤ k²/ε, that
  is, only if (q − 1)/(p − 1) is a ratio of small integers, as for D3 (Proposition K item 3). For
  the constants alone, with χ = 1, this is the classical count g² of Fermat liars. Theorem B adds
  that the few semiprimes where the index is small are easy to factor. So in a group containing the
  constants, fullness at every semiprime is impossible. What remains of step (c) is subgroups given
  by generators rather than sampled uniformly from such a group, such as AKS's ⟨X + a : a ∈ A⟩.
  Fullness of that subgroup is the conjunction INTRO_{r,A} of §6, so this case is Theorem C's.
  *Checked* (`b3_kernel_bound.py`, 84 s): the introspective kernel in R_N^× for 87 triples (p, q, r)
  with r ∈ {2, 3, 5} never exceeds g²/((p − 1)(q − 1)) (largest ratio 0.5), and the Jacobi-twisted
  constants {c : c^{N−1}(c/N) = 1} never exceed (2g)² on 200 pairs pq.

**Remarks.**

1. E = 1 is excluded, and must be: a pure character test (the Jacobi symbol, pass rate 1/2) carries
   no exponent information. Quadratic residuosity is not a computable kernel test at all, because
   the homomorphism a ↦ ((a/p))_{p|N} is not known to be computable.
2. **Relation to `semiprime-aks.md` Thm 2.1.** That theorem, restricted to multiplicative pass-rate
   tests, carries a referee GAP at t = 2. For computable kernel tests Theorem B gives a cleaner
   dichotomy: pass rate ≥ 1/poly(n) means the test factors N, and pass rate < 1/poly(n) means it
   cannot be sampled. QR, the counterexample at t = 2, is not a computable kernel test (remark 1),
   so it does not contradict Theorem B. Theorem B does not repair Thm 2.1's density argument for
   tests that are not kernels.
3. Theorem B needs uniform sampling from a group containing the constants (or a full torus). AKS's
   sampling, "x = X + a for small a", is not uniform, so AKS-type conjunctions fall outside
   Theorem B. Theorem C covers them.
4. Prior art: that Carmichael numbers are easy to factor is folklore from Miller (1976). The
   pass-rate and kernel form here is a routine extension, and I have not searched for it in this
   generality.

## 6. Introspection conjunctions (Theorem C)

Fix a prime r, a finite set A of integers with |A| = ℓ ≥ 1, and
INTRO_{r,A}(N) = ∧_{a∈A} [(X + a)^N = X^N + a in (ℤ/N)[X]/(X^r − 1)]. By Lemma L, for N = p·m the
condition mod p is (X + a)^m = X^m + a in 𝔽_p[X]/(X^r − 1) for all a ∈ A (apply σ_p^{−1}).

**Lemma C [proved, elementary].** Let p be prime, p ∤ r, with 0 and the elements of A distinct
mod p, and d = ord_r(p) ≥ 2. Let I = {m ≥ 1 : (X + a)^m = X^m + a in 𝔽_p[X]/(X^r − 1) for all
a ∈ A}. Every interval of L consecutive integers contains at most r·⌈L/C(d + ℓ, ℓ + 1)⌉ elements
of I.

*Proof.* Let ζ be a primitive r-th root of unity in 𝔽_{p^d} and evaluate at X = ζ. For m ∈ I with
m ≡ c (mod r), (ζ + a)^m = ζ^c + a for all a ∈ A, and ζ^m = ζ^c. Let G = ⟨ζ, ζ + a : a ∈ A⟩ ≤ 𝔽_{p^d}^×,
which is cyclic. Two elements of I in the same class mod r differ by a multiple of the order of
every generator, hence of |G|. So I meets each class mod r in one class mod |G|, and a window of
length L in at most r·⌈L/|G|⌉ points. For the size of G: the products ζ^{e₀}∏_a (ζ + a)^{e_a} with
e₀ + Σ e_a ≤ d − 1 are values at ζ of distinct polynomials of degree < d (unique factorization;
X and the X + a are pairwise non-associate). The minimal polynomial of ζ has degree d, so these
values are distinct, and |G| ≥ C(d + ℓ, ℓ + 1). ∎

The counting idea is AKS's (Agrawal–Kayal–Saxena 2004, the lower bound on |𝒢|), used here without
assuming that m is introspective.

**Theorem C [proved, elementary plus Siegel–Walfisz; model: M2, introspection conjunctions].** Let
W_k = [2^{k−1}, 2^k), and let r = r(k) be a prime depending only on k, with A fixed. Among pairs of
primes p, q ∈ W_k, the fraction for which INTRO_{r,A}(pq) holds is at most

  (1 + 2 ln 2 + o(1))·(k·τ(r − 1)²/r)^{1/3} + o(1),

where τ is the divisor function. It tends to 0 whenever r(k) ≥ k^{1+δ} for some δ > 0. At AKS-size
shapes r ≈ (2k)² it is k^{−1/3+o(1)}.

*Proof.* Fix p with d_p ≥ D. By Lemma C with ℓ ≥ 1, at most r(L/C(D + 1, 2) + 1) primes q ∈ W_k
pass at p, where L = 2^{k−1}. W_k contains (1 + o(1))L/(k ln 2) primes, so the fraction of q is at
most (1 + o(1))·r·k·ln 2·(2/(D(D + 1)) + 1/L). The primes p with d_p < D lie in the classes
mod r of order < D. There are at most D·τ(r − 1) such classes, and by Siegel–Walfisz (r ≤ k³ is
far inside its range) they hold a fraction (1 + o(1))·D·τ(r − 1)/(r − 1) of the primes in W_k. Take
D = (r²k/τ(r − 1))^{1/3}. ∎

**Remarks.**

1. *Twisted introspection.* The same bound holds for (X + a)^N = X^{jN} + a (replace c by jc).
   Twisted identities form a graded monoid: if m₁ has twist j₁ and m₂ has twist j₂, then m₁m₂ has
   twist j₁j₂. Primes have twist 1, which is why TWIST2 accepts nothing, primes included (§8).
2. *What Theorem C does not cover.* It does not cover shapes chosen from N (M3: for fixed p the
   shape varies with q, and a union bound over shapes loses a factor of the number of shapes). It
   does not cover shapes r ≈ n (the "mod" regime), where the bound is not small, or programs other
   than conjunctions of introspection identities. AKS's theorem (ℓ ≈ √r·n values of a and
   ord_r N > n²) is stronger in its own setting: no composite that is not a prime power passes.
3. *Checked* (Part R): exact counts of introspective m ≤ 4·10⁵ against r·⌈L/o⌉, with o the exact
   order of X + 1 in 𝔽_p[X]/(X^r − 1). The bound holds in all seven cases, with worst windows of
   1–4 against bounds of 3–13 (§8.3).

## 7. Korselt-type census

**Families** (`korselt_census.py`; χ = (d/·), N odd, gcd(N, d) = 1). A fullness test asks whether
x^E = 1 for every x in a group G(ℤ/N). By Lagrange, random sampling decides it with one-sided
error. For squarefree N it holds iff exp G(𝔽_p) | E for every p | N.

| family | group, exponent | condition at each p ∣ N |
|---|---|---|
| K1 (Carmichael) | 𝔾_m, E = N − 1 | p − 1 ∣ N − 1 |
| K2 (Lucas–Carmichael) | pure "p + 1" predicate, E = N + 1 | p + 1 ∣ N + 1 |
| T(d), d ∈ {−1, 5, −3} | norm-one torus, E = N + 1 | p − χ(p) ∣ N + 1 |
| L(d), d ∈ {−1, 5, −3} | same torus, E = N − χ(N) | p − χ(p) ∣ N − χ(N) |
| D3 | Fermat pass rate ≥ 1/3 (not full) | ∏_p gcd(N − 1, p − 1)/(p − 1) ≥ 1/3 |

**Proposition K [proved, elementary].** For odd primes p < q not dividing d, and N = pq:

1. K1 and K2 never hold. K1 forces p − 1 | q − 1 and q − 1 | p − 1. K2 forces q + 1 | p − 1, with
   0 < p − 1 < q + 1.
2. T(d) holds iff q = p + 2, (d/q) = 1, and either (d/p) = −1 or p ∈ {3, 5}. L(d) holds iff
   q = p + 2, (d/p) = −1 and (d/q) = 1. In particular T(−3) and L(−3) accept every twin-prime
   product p(p + 2) with p ≥ 5, since then p ≡ 2 and p + 2 ≡ 1 (mod 3). Each accepted pq factors as
   p = √(N + 1) − 1.
3. D3 holds iff q = 2p − 1 or q = 3p − 2.
4. As group statements (x^E = 1 on all of G(ℤ/N)), K1, K2, T(d) and L(d) fail whenever p² | N,
   since G(ℤ/p²) has an element of order p and p ∤ E. D3 accepts N = 9 (pass rate exactly 1/3) and
   no other p².

*Proof of 2.* Let ε = (d/p) and δ = (d/q). Since p ≡ ε (mod p − ε), p − ε | N + 1 becomes
p − ε | εq + 1, and likewise q − δ | δp + 1. If δ = −1, then q + 1 | p − 1 is impossible. If δ = 1,
then q − 1 ≤ p + 1, so q = p + 2. Then p − ε | ε(p + 2) + 1, which holds always for ε = −1 and
means p − 1 | 4 for ε = 1. For L(d), p − ε | N − εδ becomes p − ε | q − δ, and symmetrically
q − δ | p − ε. So p − ε = q − δ, giving q − p = δ − ε = 2. *Proof of 3.* With g = gcd(p − 1, q − 1)
the pass rate is g²/((p − 1)(q − 1)), so ((p − 1)/g)·((q − 1)/g) ≤ 3. ∎

Part B of the script (`census_B.out`, 7 s) checks the enumeration against brute force on every odd
N ≤ 10⁶ (253 Ω = 3 and 107 Ω = 2 hits, identical sets), item 1 (no squarefree pq passes K1 or K2),
and item 4 for non-squarefree Ω = 3 (no p²q passes a fullness family as a group statement).

### 7.1 Census (`korselt_census.py C 1e12`, 266 s)

The pq and pqr columns are the numbers of odd squarefree pq and pqr ≤ X, computed exactly with
Lucy's prime-counting method. The family columns count the pqr ≤ X each family accepts.
Candidates are enumerated through the divisibility condition at the largest prime.

| X | odd sqfree pq | odd sqfree pqr | K1 | K2 | T(−1) | T(5) | T(−3) | L(−1) | L(5) | L(−3) | D3 | union | union/pqr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10⁴ | 1,932 | 820 | 7 | 7 | 13 | 1 | 15 | 22 | 2 | 29 | 13 | 48 | 5.85·10⁻² |
| 10⁵ | 18,181 | 10,618 | 12 | 19 | 27 | 6 | 43 | 50 | 7 | 76 | 29 | 117 | 1.10·10⁻² |
| 10⁶ | 168,330 | 120,807 | 23 | 38 | 69 | 14 | 87 | 116 | 22 | 158 | 60 | 253 | 2.09·10⁻³ |
| 10⁷ | 1,555,366 | 1,290,874 | 47 | 72 | 123 | 29 | 167 | 231 | 50 | 316 | 123 | 517 | 4.01·10⁻⁴ |
| 10⁸ | 14,424,896 | 13,337,070 | 84 | 131 | 251 | 46 | 341 | 476 | 102 | 616 | 217 | 993 | 7.45·10⁻⁵ |
| 10⁹ | 134,429,269 | 135,213,787 | 172 | 232 | 437 | 66 | 595 | 859 | 189 | 1,110 | 388 | 1,781 | 1.32·10⁻⁵ |
| 10¹⁰ | 1,258,812,629 | 1,355,500,206 | 335 | 411 | 780 | 109 | 1,031 | 1,542 | 356 | 1,966 | 710 | 3,165 | 2.33·10⁻⁶ |
| 10¹¹ | 11,840,308,472 | 13,494,766,872 | 590 | 738 | 1,444 | 176 | 1,842 | 2,791 | 633 | 3,474 | 1,220 | 5,572 | 4.13·10⁻⁷ |
| 10¹² | 111,817,802,539 | 133,756,708,806 | 1,000 | 1,291 | 2,590 | 286 | 3,297 | 5,028 | 1,110 | 6,243 | 2,136 | 9,939 | 7.43·10⁻⁸ |

- **Cross-checks.** Brute force over every odd N ≤ 10⁶ gives identical sets. The K1 column (7, 12,
  23, 47, 84, 172, 335, 590, 1000) matches Pinch's published counts of three-prime Carmichael
  numbers (quoted from memory, not re-checked against the source).
- **Growth.** The union grows by a factor of about 1.78 per decade at the top (X^{0.25}), while
  #pqr grows about tenfold. Coverage falls like X^{−0.75}.
- **Ω = 2 side, pq ≤ 10¹².**
  - K1: 0 and K2: 0.
  - T(−1) and L(−1): 4,123 each. T(5) and L(5): 2,734 each. T(−3) and L(−3): 8,168 each. Every
    accepted pq is a twin-prime product, and the union of the tori accepts 8,169, which is every
    twin pair below 10⁶.
  - D3: 15,153, all of the form p(2p − 1) or p(3p − 2).
- **What it calibrates.** These families certify Ω ≥ 3 on a set of density about 10⁻⁷ at 10¹². By
  Theorem B, every certificate is a factorization anyway.

### 7.2 Certificates are factorizations (`korselt_census.py F`, 4.7 min)

Every certificate below 10⁹ was factored from the certificate alone:

| family | certificates | factored |
|---|---|---|
| K1 | 172 | 172 (all completely) |
| K2 | 232 | 232 |
| T(−1), T(5), T(−3) | 437, 66, 595 | all |
| L(−1), L(5), L(−3) | 859, 189, 1,110 | all |
| D3 | 388 | 388 |

- K1 and D3 use Miller with M = N − 1 and M = 6(N − 1). The tori use the torus version of Miller
  with M = N + 1 or N − χ(N). K2 uses a blind search over small d, together with the partial-exponent
  gcd.
- Chernick numbers (6k + 1)(12k + 1)(18k + 1) of 126, 253, 510 and 1,021 bits were completely
  factored from N − 1 alone, in at most 19 ms.
- Twenty 512-bit semiprimes p(2p − 1), with Fermat pass rate exactly 1/2, were factored from
  M = 2(N − 1): 20/20.

## 8. Numerical screens

### 8.1 Exhaustive, every odd N in [1001, 100001] (`growing_screen.py E`, 101 s)

Families, all zero tests mod N in R_N at the AKS shape r(N):

- INTRO1: (X + 1)^N = X^N + 1.
- INTRO123: the same for a = 1, 2, 3.
- FROBCYC: (X + 1)^{N^d} = X + 1 with d = ord_r(N) ("mod" regime only).
- TWIST2: (X + 1)^N = X^{2N} + 1.
- TRACE: the constant coefficients of (X + 1)^N and X^N + 1 agree.
- NORMFERMAT: c^{N−1} = 1 for c = 2^r + 1, the norm of X + 2.
- FERMATB: a^{N−1} = 1 for every a ≤ log₂ N.
- LUCASTORUS: x^{N+1} = 1 for x = (2 + √d)/(2 − √d), d the least d ≥ 3 with (d/N) = −1.
- Controls, which use the factorization: KORSELT (Carmichael) and ORACLE (σ(N) + φ(N) = 2N + 2,
  exactly the squarefree semiprimes).

Class sizes: primes 9,424, pq 17,988, pqr 10,576. "Big cofactor" restricts to N whose every
cofactor N/p is at least r. Below that size the reduction mod X^r − 1 does nothing to (X + 1)^{N/p},
a small-N artefact. That leaves pq 6,902 and pqr 9,387 in the "mod" regime, and pq 22 and pqr 2,835
in the "aks" regime.

| family | regime | primes | pq | pqr | pq, big cofactor | pqr, big cofactor |
|---|---|---|---|---|---|---|
| INTRO1, INTRO123, FERMATB | both | 100% | 0 | 0 | 0 | 0 |
| FROBCYC | mod | 100% | 4 | 0 | 0 | 0 |
| TWIST2 | both | 0 | 0 | 0 | 0 | 0 |
| TRACE | mod | 100% | 2,369 | 87 | 1 | 4 |
| TRACE | aks | 100% | 7,553 | 1,421 | 0 | 111 |
| NORMFERMAT | mod | 100% | 63 | 62 | 46 | 62 |
| NORMFERMAT | aks | 100% | 55 | 50 | 0 | 24 |
| LUCASTORUS | mod / aks | 100% | 64 / 64 | 40 / 40 | 61 / 0 | 40 / 25 |
| KORSELT (control) | — | 0 | 0 | 11 | 0 | 11 / 4 |
| ORACLE (control) | — | 0 | 100% | 0 | 100% | 0 |

- **TRACE's apparent preference for pq is the small-N artefact.** When every cofactor is below r,
  the local verdict is trivially true. In the "aks" regime TRACE accepts all 54 p² and 3,411 of the
  8,569 pq with least prime factor > 13. With big cofactors it accepts no pq and 3.9% of pqr.
- In both regimes no composite passes INTRO1 or INTRO123 (in the "aks" regime this agrees with
  AKS). The first FROBCYC pq is 8367 = 3·2789.

### 8.2 Random balanced inputs (`growing_screen.py R`, 2.4 min)

Primes are drawn of equal size so that N lies in [2^{b−1}, 2^b).

| size, regime | inputs | every family (INTRO1, INTRO123, FROBCYC, TWIST2, TRACE, NORMFERMAT, FERMATB, LUCASTORUS) |
|---|---|---|
| 48-bit, mod | 1000 pq, 1000 pqr | 0 accepted in either class |
| 48-bit, aks | 200 pq, 200 pqr | 0 accepted in either class |
| 62-bit, mod | 1000 pq, 1000 pqr | 0 accepted in either class |

### 8.3 Local checks (`local_checks.py`)

- **V (Lemma L).** 0 mismatches in 299 random programs.
- **D (Prop 0).** N recovered exactly at 64, 256 and 1024 bits. One Φ₁₃ zero test decides a
  congruence predicate.
- **S (§3.2).** The period table above.
- **R (Lemma C).** Exact counts of introspective m ≤ 4·10⁵ for X + 1, against r·⌈L/o⌉:

| p | r | d | o = ord(X + 1) | introspective m ≤ 4·10⁵ | worst window (length L) | bound |
|---|---|---|---|---|---|---|
| 101 | 5 | 1 | 100 | 4,000 | 1 (100) | 5 |
| 101 | 7 | 6 | 7,212,100 | 3 | 3 (4·10⁵) | 7 |
| 103 | 7 | 6 | 1,274,847 | 4 | 4 (4·10⁵) | 7 |
| 107 | 11 | 10 | 154,280,690,366 | 3 | 3 (4·10⁵) | 11 |
| 109 | 13 | 4 | 154,440 | 12 | 4 (154,440) | 13 |
| 113 | 7 | 1 | 112 | 3,572 | 1 (112) | 7 |
| 131 | 3 | 2 | 390 | 2,052 | 2 (390) | 3 |

- **X (cross-characteristic probe).** For six pairs (p, r), the script evaluates 120–320 local
  identities on every m ≤ 2·10⁵: introspection, twisted, Frobenius-twisted, trace, and Legendre of
  trace, for 20 generators each. It compares prime m with m = q₁q₂ (q₁, q₂ > 7, m coprime to
  210·p·r·(p^d − 1)).

| p | r | d | regime | identities | max abs z | abs z > 3 | pass all primes but not all q₁q₂ |
|---|---|---|---|---|---|---|---|
| 101 | 5 | 1 | periodic (p^d ≤ M) | 160 | 1.04 | 0 | 0 |
| 101 | 3 | 2 | periodic | 120 | 1.32 | 0 | 0 |
| 101 | 7 | 6 | aperiodic (p^d > M) | 200 | 2.58 | 0 | 0 |
| 103 | 13 | 2 | periodic | 320 | 2.70 | 0 | 0 |
| 1009 | 7 | 1 | periodic | 200 | 2.08 | 0 | 0 |
| 10007 | 5 | 4 | aperiodic | 160 | 1.88 | 0 | 0 |

  The first run (`local_RX_first_run.out`) excluded only 210·p·r. At (101, 3) it found z = 7.83 for the Legendre-of-trace
  test with g = X + 9. The test has period 3400 = 2³·5²·17 in m. It passes on all 1,403 of the
  q₁q₂ that are multiples of 17, which are 6.6% of the q₁q₂, while no prime is a multiple of 17. Reweighting the q₁q₂ to the primes'
  residue mix mod 17 removes the gap (0.4940 against 0.5008). A prime factor of the period
  dividing m is trial division, which is all the fixed-shape theory leaves (PR #45, Cor 1).

## 9. What is left

1. **Shapes chosen from N (M3) with conjunctions of introspection identities.** Theorem C's proof
   fails there, because the shape varies with the cofactor. Numerically nothing composite passes
   (§8). A proof would need equidistribution of primes modulo the shape-selection classes and the
   introspection classes jointly, at moduli far beyond the window.
2. **Shapes r ≈ n.** Theorem C needs r ≥ n^{1+δ}. Empirically INTRO1 accepts no composite at
   r ≈ log N either.
3. **Single-ring per-size pure programs (M2 without read-out).** Can one ring of poly(n) degree
   decide SEMIPRIME by one zero test? Prop 0 does not apply (remark 3 of §2), and nothing here
   rules it out. This is the honest growing-shape form of C2(a). A proof that it fails would be a
   lower bound for algebraic programs over a single ring, a real restricted model. A positive
   answer would be an AKS-style identity for SEMIPRIME.
4. **Other Korselt-type groups.** Φ_k-tori and CM curves at supersingular primes
   (`rerun-merged.md` §3.4, step 2) were not censused. Theorem B covers every group containing the
   constants, and tori. An elliptic version, where a multiple of the exponent of E(ℤ/N) splits N,
   is not proved here.
5. **Reporting the python-flint hang** upstream. Nothing was posted.

## 10. Prior art and novelty

- **AKS** (Agrawal, Kayal, Saxena, *Ann. Math.* 2004): introspection, the shape rule, and the
  counting lower bound behind Lemma C.
- **Monier** (1980) and **Baillie–Wagstaff** (1980): N has ∏_{p∣N} gcd(N − 1, p − 1) Fermat liars
  (squarefree N), the count behind the bound in Cor B3 (cited from memory).
- **Miller** (1976): a multiple of λ(N) factors N. That Carmichael numbers are easy to factor is
  folklore. Theorem B is a routine extension, and I have not searched for its general form.
- **Korselt** (1899); **Chernick** (1939); **Pinch** (counts of Carmichael numbers, quoted from
  memory). **Williams** (1977) introduced Lucas–Carmichael numbers (from memory).
- **Shoup** (1997): generic lower bounds, relevant to XCP only in the generic model
  (`rerun-algebraic.md` C2).
- Prop 0 is checklist C3 applied to identity programs. I know of no source that states the
  equivalence "growing-shape identities = P", but it is elementary.
- I found no prior statement of Proposition K's twin-prime characterization of the torus tests. It
  is elementary and may well be known.
- Not used here: lower bounds on the order of X + a in 𝔽_p[X]/(Φ_r) (Gao 2001, Popovych, and
  others). Lemma C's elementary bound suffices for Theorem C.

## 11. Checklist compliance

- **C1–C4, C13.** Lemma L says the cofactor is fully present at p once p^d > m. That is
  information, and nothing here treats it as an obstruction. Prop 0 is C3 for identity programs.
- **C7.** SEMIPRIME is Ω = 2. Proposition K item 4 handles p². Prop 0 decides Ω = 2 including p².
- **C14.** The census is C14 at scale.
- **C15.** Theorem C's model accepts every prime, so it cannot compute N mod 3 or the top bit of
  N. Theorem A's model can compute N mod M. Both results are about their identity forms only.
  Theorem B is a reduction, not a lower bound.
- **C17, C18.** Theorem B and Corollary B2 are reductions ("certificate ⇒ factorization"), not
  separations. SEMIPRIME is not claimed to be factoring-equivalent.
- **A.4 (ranges).** Theorem C uses Siegel–Walfisz for moduli r ≤ k³ = (log 2^k)^{O(1)}, inside its
  range, and the prime number theorem on dyadic intervals. Theorem A uses only "infinitely many
  primes" (Chebotarev, Dirichlet), with no ranges.

## 12. Reproduce

Dependencies: Python 3, numpy, python-flint, sympy (`pip install numpy python-flint sympy`).

```
cd work/growing-identity
python3 growing_screen.py E          # §8.1, ~2 min      -> growing_E.out
python3 growing_screen.py R          # §8.2, ~2.5 min    -> growing_R.out
python3 local_checks.py V D S        # §8.3, ~2.5 min    -> local_VDS.out (Part D's 1024-bit case dominates)
python3 local_checks.py R            # §8.3, ~2 s        -> local_R.out
python3 local_checks.py X            # §8.3, ~1.3 min    -> local_X.out
python3 korselt_census.py B          # §7, ~7 s          -> census_B.out
python3 korselt_census.py C 1e12     # §7.1, ~4.5 min, 1.3 GB RAM -> census_C12.out (1e11: ~1 min)
python3 korselt_census.py F          # §7.2, ~5 min      -> census_F.out
python3 b3_kernel_bound.py           # §5 Cor B3, ~1.5 min -> b3_kernel_bound.out
```

`glib.py` holds the shared helpers: labelling by sieve, the AKS shape rule, and ring arithmetic
through flint's `nmod_poly`/`fmpz_mod_poly`. The labelling helpers factor N, and none of the tests
under study does.
