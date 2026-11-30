# Rerun: wildcard ideation

Thread "Ideate: wildcard approaches", 2026-11-30. A fresh rerun of the ideation phase. Lens: lattices and
Diophantine approximation, certificates and interactive proofs, derandomization, algebraic and proof complexity,
dynamics, arithmetic topology, physics analogies.

Targets: a poly(log N) algorithm for Ω(N) or ω(N), especially SEMIPRIME (Ω(N) = 2) and Ω(N) = k, or a correctly
scoped hardness result.

Method: Part A (11 candidates, 3 short notes) was written blind, before reading `ideas/`, `work/` or `SYNTHESIS.md`;
Part B holds the numerics (`ideas/rerun-wildcard/`); Part C marks overlaps after reading the repo, including the two
sibling reruns `rerun-algebraic.md` and `rerun-fourier.md`; Part D ranks what survives.

## Summary

- **New identity (W1):** for odd squarefree N and a prime k ≡ 3 (mod 4) with k > N, the permutation x ↦ x^k of Z/N
  has sign μ(N)·(−1/N). So μ(N), which separates squarefree pq from pqr, is poly-time equivalent to the sign of one
  explicit permutation. This **refutes** the "permutation signs are Dirichlet characters" lemma conjectured in
  `rerun-algebraic.md` C4 (its probe P8 tested periodicity in p, which is weaker than being a character).
- **New restricted theorem (W3):** formulas in x = log N of bounded Pfaffian complexity (or any fixed o-minimal
  family) provably cannot decide SEMIPRIME, because 1[Ω(N) ≤ 2] switches ≍ 2^n·log n/n times per bit window
  (measured). This is a correct, explicitly restricted replacement for the withdrawn `real-arith.md` Lemma 0.
- **SZK placement (W4):** ω(N) = H(x) − H(x² mod N) on units, so {N : ω(N) ≤ k} ∈ SZK for every k via Entropy
  Difference. This answers the SZK half of `average-case.md` A2. Hiding factors is free; only *dense*
  certificates would matter, and those are equivalent to a randomized algorithm.
- **Rigorous algorithmic gap (W2, mostly known):** Ω, ω, μ and SEMIPRIME are in deterministic Õ(N^{1/6}), while
  the best deterministic factoring is Õ(N^{1/5}).
- Several blind candidates (W5, W6, W7, W9, W10, W11) landed on ground the repo or the sibling reruns already cover.
  Part C records which.

## Part A. Candidates (written before reading the repo)

Every candidate below was drafted before opening `ideas/`, `work/` or `SYNTHESIS.md`. Overlaps are marked
afterwards in Part C. Conventions: n = bit length of N; "information present" and "efficiently
extractable" are kept separate throughout; restricted-model statements are labelled as such.

---

### W1. Multiplicative Zolotarev: the sign of the RSA permutation is the Möbius function

**Identity.** Let N be odd and squarefree, and let k be coprime to λ(N) (any prime k > N works for every N).
Let σ_k be the permutation x ↦ x^k of Z/N. Then

  sgn(σ_k) = (−1)^{ω₁(N)·(k−1)/2},  where ω₁(N) = #{p | N : p ≡ 1 mod 4}.

So for k ≡ 3 (mod 4): **μ(N) = (−1/N) · sgn(σ_k).** For squarefree N, μ separates Ω = 2 (+1) from Ω = 3 (−1).
Verified exhaustively: all 5,697 pairs (N, k) with N < 3000 odd squarefree, k ∈ {3,5,7,11,13, nextprime(N)},
zero mismatches (`ideas/rerun-wildcard/sign_check.py`).

**Proof.** CRT gives σ_k = ∏_p σ_k^(p) acting on ∏ Z/p. The sign of a product permutation α×β on A×B is
sgn(α)^{|B|} sgn(β)^{|A|}; all |Z/p| are odd, so local signs multiply. On Z/p, 0 is fixed and discrete log
conjugates x ↦ x^k on F_p^* to y ↦ ky on Z/(p−1). The sign of multiplication by odd k on Z/m is +1 when
m ≡ 2 (mod 4) and (−1)^{(k−1)/2} when 4 | m (write Z/m = Z/2^s × Z/m′; the odd part enters to an even power).

**Why it matters.** Zolotarev (1872) and Frobenius (1914): the sign of the *additively* linear map x ↦ ax on
Z/N is the Jacobi symbol (a/N), which reciprocity computes in poly time. Swap additive linearity for
*multiplicative* linearity (x ↦ x^k is Z-linear on the unit group) and the sign becomes μ(N)·(−1/N). This is an
"AKS-style characterization in another algebraic structure" (the symmetric group S_N) of exactly the bit that
separates pq from pqr. It is a characterization, not a test: unlike AKS, the identity is not checkable in poly time.

**Computational form.** sgn(σ_k) is the parity of the inversion count of the sequence (x^k mod N), x < N, a
"degree-k Dedekind sum". For linear maps the inversion count is a Dedekind sum (Meyer 1957), computable by
Dedekind reciprocity, which needs a symmetric pair (a, N) to swap. A power map has no second integer argument
to swap with N, so the Euclidean descent has nothing to act on. For prime N the sign is algebraic
(Vandermonde ratio V(x^k)/V(x), a Schur polynomial evaluated at F_p); for composite N the non-unit differences
break this route.

**Mechanism toward P.** Find any permutation family f_N (explicit from N, poly-time forward map) whose sign
is computable by an algebraic or reciprocity route *and* whose local sign p ↦ s_p(f) is not a Dirichlet
character in p. Every family whose sign is known to be computable (affine maps; linear maps on (Z/N)^d, where
Frobenius–Zolotarev gives (det/N)) has character-valued local signs. Power maps, Dickson polynomials D_k(x, a)
and Rédei functions have non-character local signs.

**Plausibility.** Low for an algorithm. Conjecture worth stating ("sign dichotomy"): the sign of a succinct
CRT-product permutation is poly-time computable iff its local sign is a Dirichlet character in p.

**Obstruction.** Information present, extraction unknown. The inverse σ_k^{−1} is the RSA trapdoor, so
reversible-circuit sign tricks are unavailable. On units only the sign is +1 whenever ω ≥ 2 (a Gauss–Wilson
phenomenon), so the zero divisors carry the signal.

**Cheapest decisive test.** (a) Done: identity verified. (b) Literature: Lerch 1896, Frobenius 1914,
Brunyate–Clark (Zolotarev–Frobenius extensions); is the μ corollary already stated? (c) For 5 permutation
families, compute p ↦ s_p(f) for p < 10^4 and test whether it is a character mod small M. A non-character family
with a closed-form composite sign would be decisive and very large; otherwise the dichotomy gets evidence.
*Run after drafting (Part B):* x^3, x^7, x^11 give −χ₋₄(p) (minus a character); Dickson D₅(x,1) gives a character
mod 40, so its composite sign is χ(N) and computable; D₇(x,1) is periodic mod 168 but not ± a character.
**[Corrected 2026-11-30, `work/permutation-sign.md` §5.]** Two of these classifications ignored the domain. On its
domain (p ≡ 2 mod 3), x^3 has the character (3/p) as local sign, so its composite sign is the computable (3/N′).
D₅(x,1) is not a character: no product of two domain classes (p ≡ ±2 mod 5) lies in the domain, so the
multiplicativity check compared nothing, and the composite sign (Ψ(N)/5) takes opposite values on 13 and
3·7·13 ≡ 13 (mod 20). The identity above holds for every valid k (k > N is not needed) and extends to all odd N
through Liouville's λ(N). Read on the domain, the sign dichotomy holds at the congruence level (Thm 5.1 there).

---

### W2. Counting already beats the best known deterministic factoring: Ω(N) in deterministic Õ(N^{1/6})

**Mechanism.** If Ω(N) ≥ 3 then N has a prime factor ≤ N^{1/3}. Pollard–Strassen deterministically finds all
prime factors ≤ B in Õ(B^{1/2}). With B = N^{1/3}: strip those factors (counting multiplicity); the cofactor M
has all prime factors > N^{1/3} ≥ M^{1/3}, so Ω(M) ∈ {0, 1, 2}, decided by AKS plus a perfect-square test.
Hence **Ω, ω, μ and SEMIPRIME are all in deterministic Õ(N^{1/6})**, while the best known deterministic factoring
is Õ(N^{1/5}) (Harvey 2021; Harvey–Hittmeir 2022). This is a rigorous gap between best known *algorithms*, not a
lower bound. SEMIPRIME needs a single factorial value: with g = gcd(⌊N^{1/3}⌋! mod N, N), N is a semiprime iff either
g = 1 and N is composite, or g and N/g are both prime. Factoring by factorials needs a binary search over many.

**Sharpening target.** The bottleneck is detecting a prime in (N^{1/4}, N^{1/3}] when all other prime factors are
larger (factors ≤ N^{1/4} cost only Õ(N^{1/8})). Lehman and the Hittmeir/Harvey baby-step giant-step methods are
tuned to factors in [N^{1/3}, N^{1/2}]. Any detection method for (N^{1/4}, N^{1/3}] in Õ(N^{1/6−δ}) lowers the
counting exponent: for example computing ∏_{p ∈ I} p mod N, or a factorial ratio mod N, faster than Õ(|I|^{1/2}).

**Plausibility.** The N^{1/6} bound is certain (elementary). Further exponent gains: moderate, since this is an
active area. Polynomial time: no.

**Obstruction.** Exponential time. In the heuristic world NFS (L_N[1/3]) erases the gap. ECM finds
N^{1/3}-size factors in L_{N^{1/3}}[1/2, √2], still asymptotically behind NFS.

**Cheapest test.** Literature check (trial division to N^{1/3} for Ω is folklore; is the Pollard–Strassen
N^{1/6} versus Harvey N^{1/5} comparison written down?). Then ask whether Harvey's exponent-1/5 machinery
specializes to detection in (N^{1/4}, N^{1/3}] with exponent below 1/6.

---

### W3. A correct replacement for the withdrawn log-N barrier: tame formulas in log N provably fail

**Setting.** The review showed that log N to O(n) bits recovers N, so "functions of log N" means all functions.
The meaningful question is which *computations* on x = log N can track Ω.

**Oscillation fact.** On [2^{n−1}, 2^n] the indicator 1[Ω(N) ≤ 2] switches value ≍ 2^n · log n / n times
(both classes have density ≍ log log N / log N). So any real F whose sign at x = log N matches
sign(2.5 − Ω(N)) on that window has ≫ 2^n log n / n zeros in an interval of length ln 2.

**Restricted theorem.** By Khovanskii (Fewnomials, 1991; Gabrielov–Vorobjov for Pfaffian complexity), a
Pfaffian function with chain length r, chain degree α and polynomial degree β has at most
2^{r(r−1)/2} β(α+β)^r isolated zeros. With β, α = poly(n) this forces r ≥ Ω(min(√n, n/log n)). More cleanly, any
*fixed* family definable in an o-minimal structure (R_an,exp, parameters allowed) has uniformly bounded zero
counts, so it **cannot decide SEMIPRIME on n-bit inputs for large n**. This is a restricted-model statement and is
labelled as one.

**Dichotomy it yields.** To escape, a formula needs exponentially many oscillations per unit of log N, i.e.
terms like sin(π e^x / m), which are residue computations (N mod m) in disguise. So: tame Archimedean
computation is provably dead; oscillatory computation is residue arithmetic, which the review reopened.
Smooth sieve weights (Selberg's Λ₂, which vanishes exactly when ω ≥ 3) are covered by the same bound.

**Plausibility.** High as a theorem (short proof given Khovanskii). Algorithmic value: none; this is a scoping
tool that replaces an invalid lemma with a true restricted one.

**Obstruction to over-reading.** It says nothing about bit-level computation on log N, which is computation on N.

**Cheapest test.** (a) Count switches numerically for n ≤ 24. (b) Check the exact Khovanskii /
Gabrielov–Vorobjov bound. (c) Write the one-page proof.

---

### W4. Certificates: SZK placement, factor-hiding proofs, and why only *density* would matter

**Facts.** For odd N and x a unit, x² has exactly 2^{ω(N)} square roots, so
H(x) − H(x² mod N) = ω(N) for x uniform on (Z/N)^*. Strip factors of 2 and trial-divide to n², so that a random
x ∈ Z/N is a unit except with probability at most ω/n²; map non-units injectively (x ↦ (⊥, x)) so they add no
entropy loss. Then H(x) − H(x²) = (φ(N)/N)·ω with φ(N)/N ≥ 1 − 1/n. Taking four copies and padding the squared
side with 4k + 2 random bits makes "ω(N) ≤ k versus ω(N) ≥ k+1" an Entropy Difference instance with gap ≥ 1 (for
k < n/4 − 1, which covers every k that can occur). Entropy Difference is SZK-complete (Goldreich–Vadhan), and
ω is integer-valued, so no promise is needed: **{N : ω(N) ≤ k} ∈ SZK for every k**, and likewise its complement. Equivalent density form, for odd N that is not a square: |J_N| / |QR_N| = 2^{ω(N)−1}, where
J_N is the Jacobi-(+1) units.

**Factor-hiding certificates already exist.** van de Graaf–Peralta 1987 (Blum integers), Boyar–Friedl–Lund
1989 (squarefree), Gennaro–Micciancio–Rabin 1998 (two quasi-safe primes), Camenisch–Michels 1999 (two safe
primes), Goldberg–Reyzin–Sagga–Baldimtsi 2019 (non-interactive, squarefree and more). Their soundness is
exactly the density fact: if ω ≥ 3, at most 1/4 of J_N are squares, so a prover cannot supply roots for half of
publicly random Jacobi-(+1) elements.

**What they imply: nothing about P,** since SEMIPRIME ∈ NP ∩ coNP already. The answer to "could SEMIPRIME have
a short factor-hiding certificate, and what would that imply" is: yes, cryptography already builds them, and
hiding factors costs nothing. What would matter is **density**: if accepting certificates have probability
≥ 1/poly under a distribution samplable without factors, then SEMIPRIME ∈ RP or coRP. The precise lemma: dense
certificates exist iff a randomized algorithm exists. Hiding is free; density is the whole problem.

**A principle worth turning into a lemma ("conservation of hiddenness").** Every c^ω-type statistic I know is
one of: (i) the density of a set we can sample but cannot test (QR_N inside J_N); (ii) the density of a set we
can test but cannot sample (μ₂(Z/N), the 2^ω square roots of 1); (iii) a statistic whose ω-signal is
exponentially faint relative to sampling noise. Faintness ledger: Euclid-length averages over units mod N
(Heilbronn–Porter) see Σ_{p|N} log p / p, faint like N^{−1/2}; strong-liar density
∏ gcd(·, p−1)/φ(N) is typically ≈ N^{−1}; SQUFOF square forms appear at rate ≈ 2^{ω}·N^{−1/4}. A possible formal
version: for an affine group scheme G over Z, if G(Z/N) is samplable without factoring, the per-prime factor of
any fixed-point or commuting density tends to p^{−c} (the connected part); constant per-prime factors (c^ω) come
from finite étale parts whose Z/N-points are not samplable.

**[Corrected 2026-11-30, `work/multiplication-representations.md` §4.7 and E4.]** The Euclid-length average
over *units* mod N has no divisor term: by Porter's theorem it is A ln N + C + O(N^{−1/6+ε}), and exact means at
N ≈ 2·10⁵ sit within 0.0021 of that, where a term −A·Σ_{d∣N} Λ(d)/d would shift them by 0.023–0.58. The term is
in the average over *all* residues a, and the non-units carry it entirely, through the exact identity
mean_all(N) = (1/(N − 1))·Σ_{d∣N, d<N} φ(N/d)·mean_units(N/d). Each non-unit gives a factor by one gcd. So this
ledger entry is witness-borne rather than faint, and the conclusion (no help from this statistic) is unchanged.

**Average case.** Distinguishing random balanced pq from random balanced pqr is not known to follow from
factoring hardness, and no worst-to-average reduction is visible: multiplying by known primes shifts Ω but
cannot re-randomize the hidden factors.

**Plausibility.** Placement result: high (likely folklore; worth writing correctly). Algorithmic upside: low.

**Cheapest test.** Write the Entropy Difference reduction carefully (gcd events, N a square); literature
check; finish the faintness ledger with exact exponents; try to prove the group-scheme sampling lemma.

---

### W5. Link components are prime factors: order of vanishing as the canonical additive invariant

**Topology.** For a link with μ components the Conway polynomial ∇_L(z) is divisible by z^{μ−1}, and Hoste
(1985) shows the coefficient of z^{μ−1} is a Kirchhoff spanning-tree sum of products of linking numbers. The
number of components is an order of vanishing.

**Arithmetic (Mazur–Kapranov–Reznikov–Morishita dictionary).** Primes are knots, Legendre symbols are mod-2
linking numbers, Rédei symbols are triple Milnor invariants. Euler-system norm relations send θ_N to
(1 − Frob_ℓ^{−1})·θ_{N/ℓ}, and each such factor lies in the augmentation ideal I. Gross-type refined
conjectures and Mazur–Tate predict that Stickelberger-type elements of conductor N lie in I^r, r counting the
primes of N that split, with leading term a regulator of local logarithms: an arithmetic Hoste formula.

**Analytic shadow.** D_N(s) = Σ_{d|N} μ(d) d^{−s} = ∏_{p|N}(1 − p^{−s}) vanishes at s = 0 to order exactly ω(N);
equivalently the generalized von Mangoldt function Λ_k(N) = Σ_{d|N} μ(d) log^k(N/d) is zero iff k < ω(N)
(Λ₂ is Selberg's sieve weight). The coprime zeta L_N(s) = Σ_{(n,N)=1} n^{−s} = ζ(s)·D_N(s) has a zero of order
ω(N) at s = 0 and **poly-time computable Dirichlet coefficients** (a gcd each). Order of vanishing is the one
natural mechanism that turns multiplicative CRT structure (c^ω) into additive structure (c·ω), since
ord(fg) = ord f + ord g. This is the shape the project's "additive-in-primes" target needs.

**Where it should die (prediction).** (i) Group-ring versions live in Z[(Z/N)^*], of exponential size. The one
computable quotient, via the Jacobi character Z[G] → Z[C₂], keeps the order (the image is −B_{1,χ}·(t − 1), and
genus theory gives 2^{ω−1} | h), but computing B_{1,χ_N} is computing a class number, so this collapses to the
2-part of a class group (ambiguous forms, which factor N). (ii) Continuing L_N(s) to s = 0 needs the main term
(φ(N)/N)·X^{1−s}/(1−s) exactly, i.e. φ(N), which factors N; information about p enters the partial sums only
for n > p.

**Plausibility.** Low for an algorithm; high as the canonical statement of what an additive invariant must be.

**Cheapest test.** Compute the I-adic order of an integral Stickelberger element for N ≤ 300 to confirm
order = ω or ω − 1; confirm the Jacobi-quotient image equals the class-number term; list which subgroups of
(Z/N)^* are nameable without factoring (Jacobi kernels, ⟨−1⟩, ⟨a⟩ of unknown order) and hence which quotients
are computable at all.

---

### W6. Conductor probes via the explicit formula (Booker–Hiary–Keating), and their exact reach

**Precedent.** Booker, Hiary and Keating ("Detecting squarefree numbers", 2015) certify that N is not
squarefull without factoring it. The conductor of a twist by χ_N is a non-congruence invariant (it tracks the
squarefree kernel), and Weil's explicit formula with a test function whose Fourier transform is nonnegative
turns a short prime sum Σ_{p ≤ X} χ_N(p)·w(p) into a one-sided bound on log(conductor). The terms are Jacobi
symbols, computable without factors. It is the main published precedent for certifying a factorization-pattern
predicate without factoring, so it is the right reference point for "AKS-like for SEMIPRIME".

**Reach for SEMIPRIME.** We need an L-function with factor-free coefficients whose *shape* (conductor, degree,
gamma factors, order at a point) depends on Ω. Checked mentally: the conductor of χ_N tracks the squarefree
kernel and is Ω-blind on squarefree N; L_N(s) above has order ω at s = 0 but no functional equation (its zeros on
Re s = 0 at 2πik/log p *are* the primes); the genus-field Dedekind zeta has degree 2^ω but needs the factors.
Why BHK works and SEMIPRIME does not: squarefull numbers are sparse (≍ √N), so a large-conductor certificate can
exclude them, whereas squarefree pq and pqr have the same conductor behaviour.

**Information versus extraction, stated carefully.** For π(X) ≫ n the Legendre vector (χ_N(p))_{p ≤ X}
generically determines N, so no blindness claim is made. The restricted claim is only that explicit-formula
*inequalities* are linear threshold functions of that vector whose main term is log(conductor). Recovering N
from its Legendre vector is a separate, natural hard-looking problem (close to pseudosquare search, Lukes–
Patterson–Williams, and to key recovery for the Legendre PRF).

**GRH scope.** Per the audit, the Dirichlet-only proof covers χ_N twists of ζ but not twists of modular forms.

**Plausibility.** Low for SEMIPRIME; high value as the reference precedent and a list of what an Ω-sensitive
shape parameter would need.

**Cheapest test.** Read BHK: which L-functions, which GRH, what runtime. Then a one-page search for any
Ω-sensitive shape parameter with factor-free coefficients.

---

### W7. Lattices and Diophantine approximation: where LLL actually sits

**Known lattice primitives.** Coppersmith small roots (monic degree-d f mod N, roots below N^{1/d});
Howgrave-Graham approximate divisors (gcd(N, a + x) ≥ N^β for |x| ≤ N^{β²}); Lenstra 1984 divisors in residue
classes (all d | N with d ≡ r mod s, s ≥ N^{1/3}, in poly time; Coppersmith–Howgrave-Graham–Nagaraj lower this to
s ≥ N^{1/4}); Boneh–Durfee–Howgrave-Graham for p^r q.

**What they give for the decision problem.** Ω ≥ 3 is the existence of a divisor in (1, N^{1/3}]. Lattice methods
need a hint of about a quarter of a factor's bits. Enumerating hints (all r mod s with s ≈ N^{1/4}) costs
N^{1/4}, worse than Pollard–Strassen's N^{1/6} from W2. A random hint is good with probability about
2^{ω}·N^{−1/4}: dense certificates fail again (W4).

**Diophantine side.** The continued fraction of √N (or √(kN)) walks the class-group infrastructure. Square forms
(SQUFOF) appear at a rate that grows with the number of ambiguous classes, 2^{ω−1}, but the first one is about
N^{1/4} steps out. The first poly(n) partial quotients should follow Gauss–Kuzmin-type Archimedean statistics.

**Proposed placement claim.** Without a hint, poly-time LLL and continued-fraction computations on N-only
lattices behave Archimedean (magnitude-like). With a hint they become a split primitive. This is the one standard
poly-time primitive the earlier taxonomy did not classify.

**Plausibility.** Low for an algorithm; useful as a classification.

**Cheapest test.** A classifier on poly-time features (first 10^4 partial quotients of √N and √(kN) for small k;
Gram–Schmidt log-norm profiles of Coppersmith lattices built for f(x) = x + ⌊N^{1/3}⌋) on size-matched balanced pq
versus pqr. Prediction: chance accuracy. An afternoon.

---

### W8. Proof complexity: SEMIPRIME as a disjoint NP pair

**Mechanism.** Both SEMIPRIME and its complement are in NP (factorization plus primality certificates), and they
partition the inputs. For a proof system S with feasible interpolation (resolution, cutting planes), poly-size
S-proofs of the disjointness tautologies DISJ_n ("N = pq with p, q certified prime, and N = abc with a, b, c ≥ 2,
cannot both hold") would yield a poly-time separator, i.e. SEMIPRIME ∈ P.

**Hardness transfer (correctly scoped).** Contrapositive: if SEMIPRIME ∉ P, no interpolating system has short
proofs of DISJ_n, which encode unique-factorization facts. This is the SEMIPRIME analogue of Krajíček–Pudlák's
RSA-based non-interpolation for Extended Frege. An unconditional restricted target: resolution lower bounds for the
unsatisfiable multiplier CNF "N = a·b·c, a, b, c ≥ 2" for semiprime N.

**Caveat that must travel with any such result.** Resolution lower bounds for "N = a·b" with N prime would also hold
(primality is in P), so these results say nothing about P. They belong in the restricted-model column.

**Plausibility.** The conditional transfer is essentially formal (high). Value: low to medium.

**Cheapest test.** Run CaDiCaL or Kissat on multiplier CNFs at 20–40 bits: refute N = abc for semiprimes against
N = ab for primes, and compare growth rates. One to two hours.

---

### W9. Why AKS does not generalize: the characteristic-mismatch obstruction

**Setup.** AKS checks (x + a)^N ≡ x^N + a in (Z/N)[x]/(x^r − 1). Any identity there is checked componentwise in
F_p[x]/(x^r − 1) for p | N (N squarefree). In the p-component N enters twice: as 0 in the coefficients, and as an
exponent, x^N = (x^p)^{N/p}, i.e. Frobenius followed by the cofactor power. So the local truth of any identity
template at p is a predicate P(p, N/p) in which the cofactor appears only through exponent arithmetic in
F_{p^d}^*, i.e. through N/p modulo divisors of p^d − 1.

**The obstruction.** A uniform template for SEMIPRIME needs a local predicate meaning roughly "the cofactor is
prime". Primality of q is a property of arithmetic modulo q, but the p-component only performs characteristic-p
arithmetic with q as an exponent. Exponent arithmetic can test congruences of q modulo group orders, not primality
of q. Information is present (once p^d − 1 > q the residue is q itself); what is missing is a primality test that
runs inside a group whose order has nothing to do with q.

**Escape routes and why they fail at poly rank.** In F_p[x]/(x^N − 1) = F_p[x]/((x^q − 1)^p) the cofactor appears as
a cyclotomic order, and its divisors show up in the factorization of x^q − 1, but the ring has rank N. In Z/N² or
Witt vectors the cofactor is a unit, so nothing changes. The obstruction is "characteristic mismatch at polynomial
rank".

**Plausibility.** Algorithm: very low. Value: a precise, falsifiable statement of why AKS does not extend.

**Cheapest test.** (a) Define identity templates (straight-line programs over (Z/N)[x]/(x^r − 1) with exponents
from a fixed polynomial family in N) and prove the local-predicate lemma. (b) Brute-force about 10^4 small templates
on squarefree odd N < 10^6 and report any whose truth set separates Ω = 2 from Ω = 3 beyond what primality, Jacobi
symbols and perfect-power tests explain. Prediction: none.

---

### W10. The product formula as an arithmetic index theorem: μ(N) is a ramification bit at infinity

**Mechanism.** Hilbert reciprocity, ∏_v (a, b)_v = 1, is why the Jacobi symbol is computable: a product of local
symbols over the hidden places p | N equals a product over visible places (∞, 2, primes dividing a). It is the
arithmetic analogue of an index theorem, a global count over hidden data computed from visible local data.

**μ as a ramification parity.** For squarefree N, the quaternion algebra B_N whose finite ramification set is exactly
{p | N} exists, and the product formula forces it to be ramified at ∞ iff ω(N) is odd. So μ(N) = −1 iff B_N is
definite. Given an explicit pair (a, b) realizing B_N, the sign at ∞ is read off directly, which would compute μ.

**Construction problem.** For odd p ∤ a, (a, N)_p = (a/p). So we need a with (a/p) = −1 for every p | N, a
simultaneous non-residue; then (a/N) = (−1)^{ω(N)} = μ(N). Such a are dense (probability 2^{−ω}, so 1/4 for
semiprimes), but deciding whether a given a qualifies is a quadratic-residuosity question: the same "samplable but
untestable" pattern as W4.

**Shared dichotomy with W1.** For explicitly constructed elements, ∏_{p|N} (u, v)_p is computable by the product
formula and is a Dirichlet character in the hidden primes. μ needs local symbols aligned with each hidden prime, and
explicit constructions never provide that.

**Plausibility.** Low for an algorithm; high clarity. **Cheapest test.** Run through explicit objects built from N
(ternary forms ⟨1, 1, N⟩, the algebra (−1, −N), even Clifford algebras of forms of discriminant N, Eichler orders)
and compute their ramification; prediction: always a Jacobi-type character, never rad(N).

---

### W11. The square-relation space: ω(N) as the codimension of a poly-size F₂-subspace (a legitimate GRH use)

**Mechanism.** Bach's bound says (Z/N)^* is generated by the primes ℓ ≤ 2 log² N. Its proof uses GRH for
Dirichlet characters modulo the single modulus N, so it falls inside the announced Dirichlet-GRH theorem (a use the
audit's single-modulus criterion permits). Let S be those primes and
Λ_N = {e ∈ F₂^S : ∏ ℓ^{e_ℓ} is a square mod N}. Since S generates (Z/N)^* and (Z/N)^*/squares ≅ (Z/2)^{ω(N)} for
odd N, **codim Λ_N = ω(N)**: SEMIPRIME (squarefree, odd, non-square) is "codimension exactly 2" for a
subspace of F₂^{poly(n)}. One defining equation is known for free, the Jacobi character e ↦ ∏ (ℓ/N)^{e_ℓ}; the other
ω − 1 are the hidden characters.

**Obstruction.** Membership in Λ_N is quadratic residuosity; producing elements of Λ_N is quadratic-sieve
relation-finding (subexponential, needs smooth values of x² − kN). This is classical factoring folklore (each
dependency splits N with probability 1 − 2^{1−ω}); the new points are only that the generation step is now
unconditional and that the decision problem needs the *dimension*, not any element.

**Plausibility.** Low. **Cheapest test.** Check whether any dimension-estimation idea for hidden subspaces works with
neither a membership oracle nor samples (e.g., via the distribution of Jacobi-symbol patterns on structured products,
which by construction only see the one known equation). Expected: none, which would make "codimension estimation
with zero access" the clean statement of the barrier for this view.

---

### Short notes (triaged before reading the repo)

**Physics analogies.** In the primon gas (Julia) and Bost–Connes, Ω is particle number, μ is (−1)^F and the Witten
index is 1/ζ(β). Physics measures particle number by coupling to a chemical potential, a sum over states, i.e. a
Dirichlet-series average rather than an evaluation at one N. The index-theorem instinct is real but lands on W10
(product formula). One-clean-qubit trace estimation of modular multiplication gives gcd(a^k − 1, N)/N, which is
classical; power-map unitaries need the RSA trapdoor. Triaged out.

**Derandomization.** SEMIPRIME has no known BPP algorithm, so there is nothing to derandomize. The AM/SZK protocols
of W4 derandomize (assuming circuit lower bounds, AM = NP) only into NP ∩ coNP, already known. One legitimate
consequence of the announced Dirichlet-GRH: Miller's test with Bach's bound becomes an unconditional deterministic
primality test. That concerns primality, not SEMIPRIME.

**Function-field transfer.** In F_q[t], ω(f) is deterministic poly-time: Berlekamp's fixed space ker(Frob − 1) on
F_q[t]/(f) has F_q-dimension ω(f) for squarefree f. The ingredients are a constant field shared by all local factors
and an F_q-linear Frobenius. Z has no constant field (every F_p differs), the "F₁ problem". An integer analogue must
supply a common field over which some linear operator has an ω-dimensional fixed space at poly rank.

---

### Draft ranking (before reading the repo)

1. **W1** multiplicative Zolotarev (new verified identity; clean dichotomy conjecture; cheap next tests).
2. **W9** characteristic mismatch (the precise reason AKS does not extend; falsifiable by template search).
3. **W2** Ω in deterministic Õ(N^{1/6}) versus best deterministic factoring Õ(N^{1/5}) (rigorous; sharpenable).
4. **W3** tame-versus-oscillatory log-N theorem (correct restricted replacement for the withdrawn lemma).
5. **W4** certificates: hiding is free, density is everything (answers the certificate question; SZK placement).

Next tier: W6 (Booker–Hiary–Keating precedent), W11, W10, W5, W8, W7.

---

## Part B. Numerics (run after Part A was written)

Scripts in `ideas/rerun-wildcard/`, pure Python plus sympy/numpy, each under a minute.

| Script | Check | Result |
|---|---|---|
| `sign_check.py` | W1 identity, all odd squarefree N < 3000, k ∈ {3, 5, 7, 11, 13, nextprime(N)} with gcd(k, λ(N)) = 1 | 5,697 / 5,697 pairs match; μ(N) = (−1/N)·sgn for every k ≡ 3 (mod 4) |
| `sign_check.py` (pair) | Is the global sign a congruence function? k = 103 | N = 13, 41, 69, 377 are all ≡ 13 (mod 28); signs −1, −1, +1, +1 |
| `dickson.py` | Local sign p ↦ sgn(f on F_p) for primes p < 1500: is it ± a Dirichlet character? | x^3, x^7, x^11: −χ₋₄(p) (minus a character, the μ-type case). Dickson D₅(x,1): a character mod 40 (computable side). [Corrected 2026-11-30: x^3 and D₅ are misclassified, and the character test passes vacuously when no product of two domain classes is in the domain; see W1(c).] D₇(x,1): periodic mod 168 but not ± a character. D₁₁, D₁₃: inconclusive (too few primes per class mod 1680) |
| `oscillation.py` | W3 switch count of 1[Ω(N) ≤ 2] on [2^{n−1}, 2^n) | n = 10…22: 348 … 984,064 switches; ratio to 2^n·log n/n rises slowly from 1.48 to 1.67 |

---

## Part C. Overlap map (written after reading the repo)

Read: `SYNTHESIS.md`, `literature/known.md` §9, `work/average-case.md` §4, `work/real-arith.md`,
`ideas/semiprime-round.md`, `ideas/rerun-algebraic.md`, `ideas/rerun-fourier.md`, plus keyword sweeps of all of
`ideas/`, `work/` and `literature/`.

| Candidate | Where the repo already has it | Verdict and increment |
|---|---|---|
| W1 power-map sign | `rerun-algebraic.md` C4 (linear Zolotarev, total non-residues, quaternions; conjectures that signs of algebraic permutation families are Dirichlet characters, so the global sign is χ(N)); P8 checked only that the sign depends on p mod 4k. `rerun-fourier.md` F1 asks for ∏_{p\|N} ψ(p) with ψ not a character. | **New and corrective.** Power maps are an explicit family whose local sign −χ₋₄(p) is periodic but not a character, and whose global sign μ(N)·(−1/N) is not a congruence function. C4's lemma is false for power maps. Its reduction "μ ≤ sample a total non-residue" is superseded by the equivalence μ ≡ sgn(x ↦ x^k mod N) on odd squarefree N. F1's "missing law" is exactly the sign of one explicit nonlinear permutation. |
| W2 N^{1/6} counting | `SYNTHESIS.md` §1 (N^{1/3} reduction, proved); `known.md` §9 (Pollard–Strassen N^{1/6} for squarefreeness); `semiprime-round.md` S5, S10 | **Mostly known.** Increment: state explicitly that Ω, ω, μ and SEMIPRIME are in deterministic Õ(N^{1/6}) against Harvey's Õ(N^{1/5}) for factoring, and name the sharpening target (detection in (N^{1/4}, N^{1/3}]). |
| W3 tame log-N | `real-arith.md` Lemma 0 withdrawn (checklist C1); `SYNTHESIS.md` reopens log, analytic and Fourier. No Khovanskii, Pfaffian or o-minimal material anywhere. | **New.** The correct restricted statement that should replace Lemma 0. |
| W4 certificates | `average-case.md` §4 (ZK survey; promise ω = 2 in SZK via Gennaro–Micciancio–Rabin and Camenisch–Michels; A2 "can ω ≤ k be certified in SZK?" open); `round2.md` SZK proposal; `rerun-algebraic.md` C7 (collision principle) | **Partly new.** The Entropy Difference reduction puts {N : ω(N) ≤ k} in SZK for every k, with no promise needed since ω is integer-valued; this answers A2's SZK half. The "dense certificates iff RP/coRP" lemma is a new framing. "Conservation of hiddenness" is C7 plus F4 (covered). |
| W5 order of vanishing | `round3.md` (b) and `round7-hatch4.md` (order of vanishing of an arithmetic Alexander/Iwasawa polynomial); `integer-rank.md` (Stickelberger); `rerun-algebraic.md` C3, C4 | **Covered.** Increment: the coprime zeta Σ_{(n,N)=1} n^{−s} has factor-free coefficients and a zero of order ω at s = 0, but continuing it needs φ(N) exactly. |
| W6 conductor probes | `known.md` §9 (Booker–Hiary–Keating); `semiprime-round.md` S10 | **Covered.** Increment: the density explanation of why BHK reaches "not squarefull" but cannot reach Ω. |
| W7 lattices | `semiprime-round.md` S5; `rerun-algebraic.md` C10, C11; `lattice-hatch4.md` | **Covered** except a minor continued-fraction/LLL feature classifier. |
| W8 proof complexity | Nothing beyond passing mentions | **New to the project**, low-to-medium value, restricted column only. |
| W9 characteristic mismatch | `rerun-algebraic.md` C1, C2 (the cross-characteristic primality problem, XCP); `rerun-fourier.md` F10 | **Covered:** the same obstruction, found independently. Increment: the x^N − 1 cyclotomic escape needs rank N. |
| W10 product formula | `rerun-algebraic.md` C4 | **Covered.** |
| W11 square-relation space | `rerun-algebraic.md` C7, C16 (Bach under Dirichlet GRH) | **Covered.** Only the codimension phrasing is new. |
| Notes | `rerun-fourier.md` F9, F11; `rerun-algebraic.md` C3 | **Covered.** |

W9 ≈ C2 and W10 ≈ C4 were reached independently by two blind generators. Per the audit, that shows these are
natural ideas, not that the map is complete.

---

## Part D. Ranking after overlaps

1. **W1, multiplicative Zolotarev.** New identity; corrects C4; recasts μ(N) as the sign of an explicit permutation.
   Next: prove or refute the sign dichotomy for polynomial permutation families ("poly-time computable sign iff the
   local sign is a Dirichlet character"); literature check (Lerch 1896, Frobenius 1914, Brunyate–Clark).
2. **W3, Khovanskii restricted theorem.** Next: a one-page proof, inserted into `real-arith.md` as the replacement
   for Lemma 0, labelled restricted.
3. **W4, {ω ≤ k} ∈ SZK; hiding is free, density is the problem.** Next: write the reduction with the gcd, even-N and
   square-N edge cases; literature check for folklore.
4. **W2, deterministic counting Õ(N^{1/6}) against factoring Õ(N^{1/5}).** Next: ask whether the Harvey–Hittmeir
   machinery specializes to *detecting* a prime in (N^{1/4}, N^{1/3}] below exponent 1/6.
5. **W8, proof-complexity transfer.** Next: the CDCL experiment, kept in the restricted column.

## Flags for other threads

- `rerun-algebraic.md` C4: the "signs are Dirichlet characters" lemma is false for power maps (Part B pair: 13, 41,
  69, 377, all ≡ 13 mod 28, signs −, −, +, + at k = 103). P8 tested periodicity, which is weaker. The audit thread
  should amend C4 and its top-5 entry.
- `rerun-fourier.md` F1: the requested non-character product ∏ ψ(p) is realized by an explicit permutation sign.
- `average-case.md` A2: its SZK half is answered by the entropy-deficit reduction (W4).
