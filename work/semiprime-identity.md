# Semiprime identity search: what an AKS-style identity can and cannot see

*Constructive worker, 2026-11-30. Task: find a poly-time-checkable identity in the spirit of AKS's
(X+a)^N ≡ X^N + a that holds iff N is a semiprime (Ω(N) = 2), or failing that, a single bit that
separates Ω = 2 from Ω = 3. Code and outputs: `work/semiprime-identity/`. Labels follow
REVIEW_CHECKLIST.md: [proved], [proved, restricted model: …], [conditional on …], [numerical],
[heuristic].*

## 0. Result

- **No identity survived.** I screened 41 fixed-shape identities built from the suggested structures
  on every odd N ≤ 30000, plus a 37-test battery of classical fixed-parameter tests. None separates
  Ω = 2 from Ω = 3. The only semiprime bias at small N is trial division by 2, 3 and 5, and it
  disappears on N with no prime factor ≤ 13 (§5.2).
- **Theorem 1 [proved, restricted model: fixed-shape programs].** Take any fixed integer matrices
  (every commutative ring of finite rank over Z is a special case), any expression in which N enters
  only through exponents P(N) with P ∈ Z[x], and any Boolean combination of (i) zero tests of the
  outputs mod N^κ, (ii) Jacobi symbols of output entries, (iii) N mod M₀. For every k ≥ 2 there are
  infinitely many squarefree pairs N | N' with Ω(N) = k and Ω(N') = k + 1 on which **every output
  agrees**. Explicit pairs for the 37-test battery: a 63-bit semiprime and a 468-bit 3-almost-prime
  agree on 37/37 outputs (§5.1).
- **Corollary 1 (the AKS-shaped form).** If a conjunction of fixed-shape identities holds for all
  sufficiently large semiprimes, it holds *identically* for every large N coprime to some fixed M:
  primes, 3-almost-primes, everything. Its only remaining power is trial division by the primes
  dividing M.
- **Why AKS works for primes and stops there: isolated zeros (§3).** For N = p·m, the identity's
  verdict at p is "Π(m) = 0", with the cofactor m substituted for N, evaluated exactly over Z. By
  Skolem–Mahler–Lech the zero set of m ↦ Π(m) is a finite set plus full residue classes. AKS, Fermat,
  Lucas and Frobenius tests use the isolated zero m = 1 ("the cofactor is 1", i.e. N is prime). A
  semiprime identity would need a zero set containing every large prime but no product of two large
  primes, and a finite-plus-periodic set can't do that.
- **Elliptic curves behave the same way (§4).** An explicit fooling pair on the CM curve
  y² = x³ + 2 agrees on 11/11 EC outputs, including Gordon's test [N+1]Q = O. The general EC proof
  needs infinitely many primes with a_p = 2 (Lang–Trotter type, open), so it's labelled conditional.
  One piece is unconditional: a single-point identity [P(N)]Q = O that holds for all large
  semiprimes forces P = 0 (Proposition 2).
- **Random inputs [numerical].** On 5000 random balanced pq and 5000 pqr from the same window
  [2^40, 2^40.5), the 31 zero tests accept nothing in either class, and the 6 Jacobi outputs have
  +1 rates within 0.007 of each other (sd ≈ 0.007 per class) (§5.3).
- **What's left** is exactly what the theorem excludes: identities whose *shape grows with N* (AKS's
  r = r(N) is the model case; Korselt shows that growing conjunctions do carry one-sided count
  information, §5.4) and non-algebraic primitives (integer representatives, size, lattices,
  reciprocity descents for complete sums). §6 states the precise target an identity would have to hit.
- This settles `ideas/semiprime-round.md` **S6** inside the fixed-shape model and answers S6's audit
  flag. Miller–Rabin separates Ω = 1 from Ω ≥ 2 without zero divisors because of the isolated zero,
  and that mechanism provably stops at Ω = 1. It is also the fixed-size case of the "generic-exponent
  lower bound" that `ideas/rerun-algebraic.md` C2(a) asks for. It extends the known-exponent wall of
  `ideas/rerun-fourier.md` F10 (identities α^{E(N)} = σ(α) for all α) to arbitrary fixed-shape tests
  with fixed constants, Jacobi outputs and Boolean combinations. Both idea files landed on main while
  this work was running.

**What Theorem 1 does not say (C15).** The fixed-shape model computes primality and N mod M but not
the top bit of N, and the fooling pairs differ enormously in size. The theorem is about the reach of
AKS-style identities, which is the question asked. It is not evidence that SEMIPRIME is hard, and it
says nothing about algorithms that use size, integer representatives, lattices or growing structures.

## 1. The model

**Definition (fixed-shape program).** The following data are fixed once and for all, independent
of N:

- integer matrices M₁, …, M_J (all d × d);
- integer-valued polynomials P_{kℓ} (exponents, ≥ 1 for large n) and Q_k (coefficients);
- the expression Π(n) = Σ_k Q_k(n) · W_k(n), where each W_k(n) = M_{j(k,1)}^{P_{k1}(n)} ⋯
  M_{j(k,L)}^{P_{kL}(n)} is a word in matrix powers.

On input N, compute Π(N) mod N^κ by square-and-multiply, in poly(log N) time. The outputs are:

- **(Z)** zero tests: "this entry (or every entry) of Π(N) is ≡ 0 mod N^κ";
- **(J)** Jacobi symbols (v/N) of an entry v of Π(N) mod N;
- **(S)** selectors: N mod M₀.

A *fixed-shape test* is any Boolean function of finitely many such outputs. That includes finite
adaptive decision trees.

A commutative ring of rank d over Z embeds in M_d(Z) through its regular representation, so it is a
special case. The structures the coordinator suggested all fall inside the model:

- (Z/N)[X]/(f) for a fixed f, including Kummer rings X^r − c, cyclotomic rings and group rings Z[C_r];
- two-variable rings such as Z[X,Y]/(X³−1, Y⁵−1);
- tensor and exterior powers of a fixed matrix;
- Galois automorphisms composed with N-th powers (σ(g)^N is a program with constant σ(g)), and
  iterated Frobenius g^{N²};
- Z[X]/(X² − N) mod N². Its coordinates mod N² are C(N, j)·2^{N−j}·N^{⌊j/2⌋} for j ≤ 3, a
  Q_k-coefficient program;
- C(N,k) mod N²;
- Lucas, Frobenius and Perrin tests, Adams operations ψ^N on Z[C_r], and Dold traces tr(A^N);
- Miller–Rabin with bounded 2-adic depth (a selector picks the branch).

**Outside the model:**

- shapes that grow with N: AKS's r(N) ≈ log⁵ N, and base sets of growing size;
- feeding an integer representative of a residue back into an exponent or a comparison
  (2^{(3^N mod N)}, floors, size, lattice reduction, the step N ↦ N mod a);
- random bases drawn from Z/N;
- gcd outputs, which factor N.

## 2. Theorem 1

Call a program *pure* if every Q_k is constant and every M_j is semisimple (diagonalizable over Q̄).
AKS, Fermat, Euler, Lucas, Frobenius, Perrin, Adams and Dold identities are pure.

**Theorem 1 [proved, restricted model: fixed-shape programs].** Let T be a fixed-shape test. Assume
its zero tests are mod N, or mod N^κ for pure programs. Then for every k ≥ 2 there are infinitely
many pairs

  N = s·t·u₁⋯u_{k−2},  N' = s·s'·t·u₁⋯u_{k−2}  (distinct primes, so Ω(N) = k, Ω(N') = k + 1),

such that **every output of every program in T is the same on N and N'**. In particular
T(N) = T(N').

Mod N^κ with κ ≥ 2 for programs that are not pure is the one case left out (Remark 2.2).

### 2.1 Three ingredients

Let K be the number field generated by the eigenvalues of all the M_j, and fix S_j ∈ GL_d(K) with
S_j⁻¹M_jS_j in Jordan form. Call a prime ℓ *good* if it avoids a fixed finite set: primes ramified in
K, and primes dividing the norm of a nonzero eigenvalue, the denominators of the Q_k, or the
denominators of the entries of the S_j and S_j⁻¹.

**(F1) Periodicity.** For a good ℓ and κ ≥ 1, the map n ↦ Π(n) mod ℓ^κ is periodic for large n,
with period dividing T_ℓ = ℓ^κ · e_ℓ, where e_ℓ is the exponent of the finite multiplicative monoid
generated by the M_j mod ℓ^κ. This holds because M^{P(n)} mod ℓ^κ depends only on P(n) mod e_ℓ (for
P(n) large), P(n) mod e_ℓ has period e_ℓ in n, and Q(n) mod ℓ^κ has period ℓ^κ.

**(F2) Zero sets (Skolem–Mahler–Lech with polynomial exponents).** The set
Z = {m : Π(m) = 0 exactly} is a finite set together with finitely many full residue classes mod some
M. Every entry of Π(m) is a finite sum Σ_i R_i(m) ∏ β_{ij}^{F_{ij}(m)}, with algebraic β (the
eigenvalues), integer polynomials F (the exponents) and polynomial R (from the Q_k and from Jordan
blocks). Pick an odd unramified prime 𝔩 of K at which every nonzero β is a unit (terms with β = 0 vanish
for F(m) ≥ 1), let e be the exponent of
(O_K/𝔩)^×, and fix a class m = r + e·u. Then β^{F(m)} = β^{F(r)} · exp(G(u) · log β^e) with
G(u) = (F(r + eu) − F(r))/e ∈ Z[u] and log β^e ∈ 𝔩. The expansion of this in u has coefficients
tending to 0 in the 𝔩-adic absolute value, so each entry is an 𝔩-adic analytic function of u ∈ Z_ℓ.
By Strassmann's theorem it has finitely many zeros unless it vanishes identically. Polynomial
exponents change nothing in Skolem's argument.

**(F3) Frobenius trivialization.** Let ℓ be good and split completely in K. For semisimple M, the
reduction mod ℓ is diagonalizable over F_ℓ (conjugate by S_j mod 𝔩), so M^x ≡ M^y mod ℓ whenever
x ≡ y mod (ℓ − 1), x, y ≥ 1. Since P(ℓm) ≡ P(m) mod (ℓ − 1) and Q(ℓm) ≡ Q(0) mod ℓ:

  Π(ℓ·m) ≡ Π⁰(m) mod ℓ,

where Π⁰ is Π with each Q_k frozen to Q_k(0). Jordan blocks are frozen the same way, because their
binomial prefactors C(P(ℓm), j) ≡ C(P(0), j) mod ℓ. For pure programs Π⁰ = Π. This is the exact
form of "the cofactor enters only as an exponent".

### 2.2 Construction

Write Z⁰ for the zero set of Π⁰. Let M be a common SML modulus and F a bound on the finite parts of
all the zero sets involved. Take k = 2 (for larger k, replace t by t·u₁⋯u_{k−2} throughout).

1. **t**: any good prime larger than F.
2. **s**: a good prime that splits completely in K, with s ≡ 1 mod M·M₀, and s ∤ Π⁰(t) whenever
   Π⁰(t) ≠ 0. Chebotarev in K(ζ_{MM₀}) gives infinitely many such s, and the last condition
   excludes finitely many.
   *Verdict at s for N = st:* by (F3), Π(st) ≡ Π⁰(t) mod s, so the zero test passes at s iff
   t ∈ Z⁰. For pure programs mod s^κ the verdict is the same. If t ∈ Z, then st ∈ Z (because
   st ≡ t mod M and both are large), so Π(st) = 0 exactly. Otherwise Π(st) ≢ 0 mod s.
3. **s'**: a good prime that splits completely in K, with
   s' ≡ 1 mod lcm(M, M₀, T_s, T_t, 8|V₁|, …, 8|V_J|), where the V_i ≠ 0 are the entries of
   Π⁰(st) whose Jacobi symbols T reads, and s' ∤ Π⁰(st) whenever Π⁰(st) ≠ 0. Again Chebotarev
   gives infinitely many.
4. **Compare N = st with N' = ss't.**
   - **(S)** N' = N·s' ≡ N mod M₀.
   - **(Z) at s and t.** N' − N = N(s' − 1) ≡ 0 mod T_s and mod T_t, so by (F1),
     Π(N') ≡ Π(N) mod s^κ and mod t^κ.
   - **(Z) at s'.** By (F3), Π(N') = Π(s'·st) ≡ Π⁰(st) mod s', so the verdict at s' is
     [st ∈ Z⁰]. Since st ≡ t mod M, this equals [t ∈ Z⁰], which is the verdict at s. (Pure
     programs mod s'^κ work as in step 2.) A zero test on N' is the AND of its verdicts at s, t
     and s', so it equals the AND of the verdicts at s and t, which is the zero test on N.
   - **(J)** (v'/N') = (v'/s)(v'/t)(v'/s') = (v/s)(v/t)(V/s'), where V is the matching entry of
     Π⁰(st). (V/s') = 1 because s' ≡ 1 mod 8|V| (quadratic reciprocity). If V = 0, then the
     entry of Π⁰(t) also vanishes (st ≡ t mod M), so (v/s) = 0 and both symbols are 0.

So every output agrees, and varying t gives infinitely many pairs. ∎

**Remark 2.1 (where genericity is used).** Only to avoid finitely many primes at each step. No
density statement or GRH is needed. The pairs are worst-case objects. §5.3 checks the distributional
version numerically.

**Remark 2.2 (mod N^κ, κ ≥ 2, non-pure programs).** At s', Π(s'm) mod s'² involves the Fermat
quotients (β^{s'−1} − 1)/s' of the eigenvalues. The verdicts still agree if s' avoids one more
condition on those Fermat quotients. Heuristically all but a density-zero set of admissible s' do,
but proving that some admissible s' does is a non-Wieferich-type question, which is open. So this
case is [heuristic]. The two screen rows of this type, (2+√N)^N and kC(N,k) mod N², turn out to be
identities on all N coprime to 6 and to 30 respectively. Both accept 100% of every class on rough N
(§5.2), which is consistent with the theorem.

**Corollary 1 [proved, restricted model: pure fixed-shape zero tests mod N^κ].** If a conjunction
of pure fixed-shape identities holds for all sufficiently large semiprimes, then Π(m) = 0 exactly for
all large m coprime to some fixed M. The conjunction then holds on every large N coprime to M,
whatever its factorization.

*Proof.* Fix a large prime t. For each of the infinitely many good primes s that split completely
in K, (F3) gives Π(st) ≡ Π(t) mod s, and s | Π(st) by hypothesis. So s | Π(t) for infinitely many
s, i.e. Π(t) = 0 exactly. Thus Z contains every large prime. By (F2), each class mod M meets Z in
either a finite set or the whole class. Every class coprime to M contains infinitely many primes
(Dirichlet), so each such class lies entirely in Z. ∎

**Remark 2.3 (identities "for all g").** An identity g^{E(N)} = 1 for *every* unit g of (Z/N)^×
holds for all semiprimes iff λ(N) | E(N) for all of them. A poly-time E with that property would give
a randomized factoring algorithm (Miller 1976). Universally quantified identities don't escape either.
AKS's conjunction over a ≤ ℓ(N) is the growing-shape middle ground between "fixed constants" and
"all g".

## 3. Isolated zeros: why AKS stops at Ω = 1

The local picture behind Theorem 1: for N = p·m with p good and split, a zero test passes at p iff
Π⁰(m) ≡ 0 mod p. For generic p that means "m ∈ Z⁰". If p is not split, Frobenius twists the
constants, and the verdict reads Π^σ(m) = 0 with σ = Frob_p, which is still a fixed-shape
expression.

- **Primality uses the isolated zero m = 1.** For AKS, Π(m) = (X+a)^m − X^m − a in Z[X]/(X^r − 1),
  and Z = {1} when a ≥ 1, because the coefficient sums give (1+a)^m = 1 + a. Fermat's a^m − a,
  Lucas, Perrin and Frobenius tests are the same. The verdict at p is "the cofactor is 1", which is
  "N is prime". Composites pass only through non-generic accidents (pseudoprimes), and AKS's growing
  r removes those.
- **Semiprimality would need Z to contain every large prime cofactor and no product of two.** By
  (F2) and Dirichlet that is impossible: Z would contain every class coprime to M (Corollary 1), and
  those classes contain products qr as well.
- **This is also the precise version of the Birkhoff intuition.** Equational conditions are
  closed under products, so on their own they can't say "exactly two fields". The exponent N
  couples the CRT components, which is how primality escapes. Theorem 1 shows that this coupling,
  for a fixed shape, reaches only the finite part of Z (cofactor 1, plus trial division). It never
  reaches whether the cofactor is prime.
- **The audit flag on S6.** As S6 points out, the known.md §6 sentence "any generic-ring algorithm
  that does something factorization-dependent must produce a zero-divisor" fails for Miller–Rabin. The correct fixed-shape statement is Theorem 1:
  separation of Ω = 1 from Ω ≥ 2 is possible (isolated zero), and separation of Ω = k from Ω = k + 1
  for k ≥ 2 is not.

## 4. Elliptic curves

Programs here use a fixed curve E/Q and fixed points Q_j ∈ E(Q), computing
R(N) = Σ_j [P_j(N)]Q_j over Z/N in projective coordinates (an x-only ladder needs no inversions).
Outputs are "R(N) = O mod N", "x([P₁(N)]Q) = x([P₂(N)]Q)", Jacobi symbols of x-coordinates, and
selectors.

- **(F1) holds** because E(F_ℓ) is finite.
- **(F2) holds, and more easily:** E(Q) ≅ Z^r ⊕ T, so {n : R(n) = O} is cut out by polynomial
  equations in n plus a congruence. That is a finite set or full classes.
- **(F3) is where EC differs.** It needs [ℓ]·X = X on E(F_ℓ), i.e. the exponent of E(F_ℓ) divides
  ℓ − 1, which forces #E(F_ℓ) = ℓ − 1, i.e. a_ℓ = 2. Theorem 1's construction goes through verbatim
  if there are infinitely many primes with a_ℓ = 2 that are ≡ 1 mod any given modulus.
  - For non-CM curves that is a Lang–Trotter-type statement, which is open.
  - For y² = x³ + D (CM by Z[ζ₃]) the candidates are ℓ = 1 + 3y², and a_ℓ = 2 for about one in six
    of them. Infinitely many primes of that form is Bunyakovsky's conjecture, also open.
  - So the EC version of Theorem 1 is **[conditional on Lang–Trotter / Bunyakovsky-type input]**.
- **Numerics (`escape_routes.py`, Part C).** On E: y² = x³ + 2 with Q = (−1, 1) of infinite order:
  - s = 1 + 3·42636² (a_s = 2);
  - t ≡ 2 mod 3 (supersingular, #E(F_t) = t + 1);
  - s' = 1 + 3(77·L)², 123 bits, a_{s'} = 2, with L = lcm(s − 1, t + 1, 24).

  N = st (64 bits) and N' = ss't (187 bits) agree on **11/11** outputs: [N+1]Q = O (Gordon's
  elliptic pseudoprime test), [N−1]Q = O, [N²−1]Q = O, [2N+1]Q = O, [N]Q = ±Q, [N²]Q = ±Q,
  [N+2]Q = ±[3]Q, three Jacobi symbols of x-coordinates, and N mod 12. The mechanism check
  (x([e(N')]Q) ≡ x([e(N)]Q) mod s and t, and ≡ x([e(st)]Q) mod s') passes.

**Proposition 2 [proved; single-point EC identities].** Let Q ∈ E(Q) have infinite order and
P ∈ Z[x]. If [P(N)]Q ≡ O mod N for all sufficiently large semiprimes N, then P = 0.

*Proof.* For all but finitely many primes r, the r-th term of the elliptic divisibility sequence of
Q has a primitive prime divisor s (Silverman 1988), and then ord_s(Q) = r. Take such a pair with
r > deg P + 1 and r ≠ s. The hypothesis gives r | P(st) for all large primes t ≠ s. As t runs over
primes in every nonzero class mod r (Dirichlet), st runs over every nonzero class, so P has at least
r − 1 > deg P roots mod r. Hence r divides every coefficient of P. This holds for infinitely many r,
so P = 0. ∎

## 5. Numerics

All code is pure Python 3 (numpy only for `screen.py`). Outputs are saved next to the scripts.

### 5.1 Fooling pairs for the classical battery (`fixed_shape_pairs.py`, ~13 s)

The battery has 37 outputs:

- Fermat for bases 2, 3, 5, 7;
- Euler for bases 2, 3, 5;
- Miller–Rabin ± branches for bases 2, 3, 5;
- three quadratic Frobenius tests (discriminants 5, 5, −7);
- Perrin;
- AKS with r ∈ {3, 5, 7} and a ∈ {1, 2, 3, −1};
- Adams ψ^N on Z[C₅];
- the Dold trace of [[1,2],[3,4]];
- six Jacobi symbols of computed values: 2^N+1, 3^{(N+1)/2}+2, 5^N−2, the Lucas V_N + 1, Perrin + 1,
  and a coefficient of (X+1)^N mod X⁵−1, plus 1.

Seed 1, 32-bit primes:

- s = 3427735081 (splits completely in every algebra used, s ≡ 1 mod 8·3·5·7·11·23);
- t = 2272212871;
- s' has 405 bits (found after 17,247 candidates).

N = st (63 bits, Ω = 2) and N' = ss't (468 bits, Ω = 3) give **37/37 identical outputs**. The
mechanism check passes: Π(N') ≡ Π(N) mod s, t and s' for every program. The same construction one
level up gives Ω = 3 (95 bits) vs Ω = 4 (883 bits), again 37/37 identical. The zero-test bits are 0
on both sides, as the theorem predicts for generic s and t. The content of the theorem is that *no*
Boolean combination, including negations, can do better.

### 5.2 Exhaustive screen, all odd N ≤ 30000 (`screen.py`, ~4 min; `screen_30000.out`)

The screen covers 41 fixed-shape identities:

- AKS with r = 2…7 and a = 1…3, and Agrawal's (X−1)^N;
- the two-variable ring X³ = Y⁵ = 1;
- cyclotomic rings Φ₅ and Φ₇, and Kummer rings X²−2, X²−3, X³−2;
- four quadratic Frobenius tests;
- "order-2 Frobenius twice" (X+1)^{N²} = X+1 mod X²−d for d = 2, 3, 5;
- Perrin;
- the matrix tests A^{N²} = A and Dold tr A^N = tr A;
- Adams ψ^N on Z[C₅] and Z[C₇];
- four mod-N² identities.

It also includes two controls: genuine AKS (growing r) and the oracle σ(N) + φ(N) = 2N + 2, which
needs the factorization.

**All odd N** (P = 3241, pq = 5668, p² = 39, Ω=3: 3821, Ω≥4: 2227). Every non-tautological identity
accepts 100% of primes (one matrix row misses a single prime dividing its discriminant) and at most
3% of pq, Ω=3 and Ω≥4, with no preference for pq. The p² class has only 39 members; its largest rate,
5.13%, is 2 numbers. Two rows look semiprime-biased:

| row | pq | Ω=3 | Ω≥4 |
|---|---|---|---|
| (2+√N)^N mod N² | 78.35% | 48.81% | 18.50% |
| kC(N,k) mod N², k ≤ 6 | 64.59% | 25.52% | 3.77% |

**Rough N** (least prime factor > 13; P = 3239, pq = 2349, p² = 34, Ω=3: 132). Both of those rows
become **100% in every class**. They are identities on N coprime to 6 (resp. 30), and the apparent
bias was only trial division: semiprimes are less likely than 3-almost-primes to have a factor 3 or
5. Every other row stays at most 7% in each composite class with no semiprime preference. The
largest rough-N rates, (X+1)^{N²} = X+1 mod X²−2 at 4.04% of pq and 6.82% of Ω=3 (9 of 132), are
small-prime pseudoprime accidents. Genuine AKS rejects every composite. The oracle row accepts
exactly the squarefree semiprimes, as it should: σ(N) + φ(N) = 2N + 2 characterizes them, but
computing it needs the factors.

### 5.3 Random balanced inputs (`escape_routes.py`, Part B, ~50 s)

5000 pq and 5000 pqr were drawn from [2^40, 2^40.5) with balanced factors, the project's
size-matched benchmark. The 31 zero tests accept **0 of 155,000** in each class. Fraction of +1 for
the 6 Jacobi outputs (sd ≈ 0.007 per class):

| output | pq | pqr | diff |
|---|---|---|---|
| J(2^N+1) | 0.503 | 0.508 | −0.004 |
| J(3^{(N+1)/2}+2) | 0.504 | 0.500 | +0.004 |
| J(5^N−2) | 0.497 | 0.493 | +0.004 |
| J(Lucas V_N+1) | 0.501 | 0.496 | +0.006 |
| J(Perrin(N)+1) | 0.500 | 0.507 | −0.007 |
| J(coef₀ (X+1)^N mod X⁵−1, plus 1) | 0.506 | 0.502 | +0.004 |

N mod 8 has the same distribution in both classes. A first run with 1500 per class showed a +0.041
difference on J(Perrin(N)+1). It disappeared at 5000 per class, so it was noise.

### 5.4 Growing conjunctions carry one-sided count information (`escape_routes.py`, Part A, ~1 s)

Odd composites N ≤ 10⁶ passing a^{N−1} ≡ 1 mod N for the listed bases:

| Fermat bases | pq | p² | Ω=3 | Ω≥4 |
|---|---|---|---|---|
| {2} | 107 | 0 | 89 | 49 |
| {2,3} | 13 | 0 | 32 | 21 |
| {2,3,5} | 2 | 0 | 19 | 15 |
| {2,3,5,7} | 1 | 0 | 13 | 5 |
| {2,…,11} | 0 | 0 | 13 | 2 |
| {2,…,13} | 0 | 0 | 8 | 0 |
| **all a coprime to N (Carmichael)** | **0** | **0** | 23 | 20 |

Semiprimes passing several bases include 721801 = 601·1201 (4 bases). By Korselt, a Carmichael
number pq would need p − 1 | q − 1 and q − 1 | p − 1, so p = q. The *growing* family therefore
accepts only primes and numbers with Ω ≥ 3. This is checklist C14 in action. A conjunction whose
length grows with N can carry count information that Theorem 1 rules out for any fixed conjunction.
This is not an algorithm for SEMIPRIME. Testing the Korselt condition is easy: it says a subgroup
is everything, so random bases decide it with one-sided error (`ideas/rerun-algebraic.md` C16). But
its one-sidedness points the wrong way. It rejects every semiprime, and it also rejects almost every
3-almost-prime, because it holds only on a sparse set.

## 6. Escape routes: what an AKS-style semiprime identity would have to do

1. **Growing shape (the live route).** AKS escapes the "isolated zero only" limit by letting r grow.
   For N = p·m and p ∤ r, the automorphism X ↦ X^p of F_p[X]/(X^r − 1) turns the local verdict at p
   into "(X+a)^m ≡ X^m + a in F_p[X]/(X^r − 1)", i.e. "the cofactor m is introspective for X + a at
   p". AKS's counting shows this fails for r ≳ log⁵ N unless m is a power of p. **Target:** a growing
   family whose local verdict at p is "the cofactor m is prime". Inside characteristic p the cofactor
   is visible only as an exponent, i.e. through m mod (p^d − 1) and Frobenius twists. Once d ≥ 2 and
   the factors are balanced, m < p^d − 1, so nothing is lost information-theoretically. What's
   missing is any known algebraic test of "m is prime" phrased in characteristic p. [heuristic
   framing, not a barrier] This is the cross-characteristic primality problem (XCP) of
   `ideas/rerun-algebraic.md` F2/C2; the introspection form of the local verdict is `frobenius.md`
   Thm 3. Guess-indexed families, which try every twist m mod r or every pair (p mod r, q mod r), are
   growing-shape. By `ideas/rerun-algebraic.md` F3, a passing set that depends on p mod r leaks
   residues and factors N, so a useful family needs a guess-independent passing set.
2. **Growing conjunctions (Korselt).** §5.4. Subgroup-fullness conditions like Korselt are
   Lagrange-testable, but they hold only on sparse sets (`ideas/rerun-algebraic.md` C16, which calls
   this the coverage problem). Its probe P9 shows that mixed tori accept twin-prime semiprimes, so the
   one-sidedness has to be proved family by family. The open problem is a family with one-sidedness
   in the useful direction: accept every semiprime and reject a dense set of Ω ≥ 3. I have no
   candidate.
3. **Non-algebraic primitives.** Integer representatives (e.g. 2^{(3^N mod N)}), reciprocity
   descents, size and lattices. The live versions are `ideas/semiprime-round.md` S1 (complete sums;
   its checks already verify Σ_x((x²+c)/N) = μ(N) and Kloosterman 4th moments ≈ 2^ω), S3 (genus
   theory), S5 (lattices) and S9 (Euclid-computable functions). Theorem 1 doesn't constrain any of
   them.
4. **Random bases.** Pass rates over random a ∈ Z/N are products of local densities; see the
   restricted density dichotomy in `semiprime-aks.md`. The Fermat liar group of a squarefree
   semiprime pq is (Z/g)² with g = gcd(p − 1, q − 1), so the liar count is always a perfect square
   (`ideas/rerun-algebraic.md` C12). That is information, not computation: liars have density
   g²/φ(N), which is negligible for balanced N.
5. **Elliptic curves and abelian varieties.** §4: conditional fooling pairs, plus the unconditional
   single-point Proposition 2. Multi-point EC programs and higher-dimensional abelian varieties are
   not covered.

## 7. Prior art and novelty

- **The ingredients are classical:**
  - Skolem's p-adic method (Skolem–Mahler–Lech) and Strassmann's theorem;
  - Chebotarev density;
  - the pseudoprime-construction trick of multiplying by a prime ≡ 1 mod the relevant group
    exponents (Erdős-style Carmichael constructions; Alford–Granville–Pomerance 1994);
  - Korselt's criterion;
  - Miller 1976 (a multiple of λ(N) factors N);
  - Silverman 1988 (primitive divisors in elliptic divisibility sequences, ineffective);
  - Gordon 1989 (elliptic pseudoprimes, [N+1]Q = O on CM curves).
- **What I don't know a published version of:** the statement that fixed-parameter
  probable-prime-style tests (any finite Boolean combination, including Jacobi outputs) cannot
  separate Ω = 2 from Ω = 3, and the isolated-zero explanation in this form. Both look like folklore
  in pieces. [new to the project; the literature search was from memory only, so this needs a proper
  prior-art pass before any claim outside the project]
- **Relation to project results:**
  - `unified-barrier.md` Thm G (generic ring, adaptive poly-size programs, no Jacobi) is a different
    model. Theorem 1 allows Jacobi symbols, which are non-generic, and gives exact fooling pairs, but
    only for fixed shape.
  - `semiprime-aks.md` Thm 2.1 (restricted to multiplicative pass-rate tests) is about random-base
    pass rates. Theorem 1 is about deterministic fixed constants.
  - `ideas/rerun-fourier.md` F10 proves that an identity α^{E(N)} = σ(α) for *all* α holding on
    every semiprime gives a computable multiple of λ and hence factoring. That is the universally
    quantified case (Remark 2.3). Theorem 1 covers fixed constants instead, and adds Jacobi outputs
    and Boolean combinations.
  - `ideas/rerun-algebraic.md` F4 (a group order that is a fixed polynomial in N must be a monomial)
    uses the same "fix p, vary the cofactor over primes" move as Corollary 1. C2(a) there asks for
    exactly this kind of in-model lower bound, with the same C15 caveat. Theorem 1 gives it for
    fixed-size programs; the poly-size version is §6.1.
  - `jacobi-escape.md`'s hatch 3 ("IDZ reads only prime-symmetric predicates") was withdrawn as
    stated (C14). Theorem 1 is a correct restricted version of the same intuition: a fixed-shape zero
    test sees the cofactor only through its residue class, apart from the finite part of the zero set.

## 8. Checklist compliance

- **C1–C4 (information versus computation).** No information-theoretic premise is used. The model is
  defined by what it computes, and the conclusion is about outputs.
- **C7.** Throughout, semiprime means Ω = 2. The fooling pairs are squarefree.
- **C13.** Selectors use a fixed modulus M₀. Jacobi outputs are symbols of program values, not
  congruence functions of N, and the proof handles them directly.
- **C14.** §5.4 shows the growing-conjunction counterexample. Theorem 1 is stated only for fixed
  conjunctions.
- **C15.** The model computes primality and N mod M but not the top bit of N. §0 says so, and the
  theorem is labelled as a restricted-model result.
- **Counterexample checks.** Every claim has a numerical check: `fixed_shape_pairs.out`,
  `escape_routes.out` and `screen_30000.out`.

## 9. Reproduce

```
cd work/semiprime-identity
python3 fixed_shape_pairs.py 32 1      # Thm 1 pairs, Omega 2 vs 3 and 3 vs 4   (~13 s)
python3 screen.py 30000                # 41 identities + 2 controls, N <= 30000 (~4 min, numpy)
python3 escape_routes.py               # Korselt table, random 40-bit inputs, EC pair (~50 s)
```

`silib.py` is the shared big-integer library (Miller–Rabin for labelling only, Jacobi, arithmetic in
(Z/n)[X]/(h)). Labelling helpers that factor N are never used inside a test being studied.
