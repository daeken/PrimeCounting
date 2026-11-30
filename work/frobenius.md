# Frobenius / AKS-style invariants of (Z/N)[X]/(X^r − 1): what they measure

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Prop 4 (uniform-or-split) is restricted to ℤ/N nullity readouts. The experiments stand within their scope.

Worker report on idea A4 (`ideas/algebraic.md` #4) with the C1 baseline (#9) folded in.
Code and reproduction commands are in `work/frobenius/`.

## Verdict

**The idea fails as posed, for a reason that can be stated and proved.** No invariant in this family that is
computable in poly(log N) tracks ω(N) or Ω(N) on the hard core.

1. The *linear* map X ↦ X^N has a fixed space whose rank depends only on `N mod r`. It carries zero information about ω (Theorem 1).
2. The *non-linear* map f ↦ f^N has a fixed **set** whose size is an exact ω-indexed product (Theorem 2), and the idempotent
   count is `2^{Σ_{p|N} κ_r(p)}`, a weighted version of the `2^ω` wall. But these are counts of exponentially sparse sets, not ranks,
   and the only ways to get at them (sampling, linear algebra) are blocked by the two dichotomies below.
3. The AKS-introspective set {f : f(X)^N = f(X^N)} also has an exact product formula (Theorem 3). It depends only on the
   distinct primes and on how each prime interacts with its cofactor.
4. **Uniform-or-split dichotomy** (Proposition 4): any rank/kernel/image invariant of any Z/N-linear map either is identical
   modulo every prime of N (so ω-blind) or its computation hands you a proper divisor of N.
5. **Density dichotomy** (Proposition 5): any pass-rate statistic of an equational test whose value is informative about ω
   already factors N with comparable probability.
6. Empirically, 55 naive features of the *integer lifts* of AKS defects (the only place left to look) show no separation
   between ω = 2, 3, 4 on equal-size hard-core inputs (max |AUC − ½| = 0.020 at noise sd 0.007).

What the invariants actually measure: **for each prime p | N separately, the interaction of p with its cofactor m_p = N/p^k**,
through `gcd(N − 1, p^o − 1)` (o = ord_d(p), d | r) and through the subgroup ⟨p, m_p⟩ ≤ (Z/d)^*. The *number* of primes enters
only as the number of terms in a product that cannot be read without splitting it.

Novelty: essentially all of this is a repackaging of known material (see "Novelty" below). The clean statements of
Propositions 4 and 5 as project-level barriers are, I think, the useful output; they should be added to the quick-reject list.

---

## Setup

`R = R_{N,r} = (Z/N)[X]/(X^r − 1)`, `gcd(N, r) = 1` throughout, `N = ∏ p^{k_p}`, `m_p = N / p^{k_p}`.
CRT gives `R = ∏_p R_{p^k}`, and modulo p, `R_p = ∏_{d | r} (F_{p^{o_d}})^{φ(d)/o_d}` with `o_d = ord_d(p)`.
Write `κ_r(p) = Σ_{d|r} φ(d)/ord_d(p)` for the number of irreducible factors of X^r − 1 mod p.

Three maps are in play:

- `σ_N : f(X) ↦ f(X^N)`, a Z/N-algebra automorphism (linear).
- `F : f ↦ f^N`, multiplicative, **not additive** unless N is prime.
- the AKS defect `D(f) = f(X)^N − f(X^N)`, which vanishes identically iff N is prime (this is AKS).

## Theorem 1 (the linear map sees only N mod r)

`Fix(σ_N)` is a free Z/N-module with basis the orbit sums of `i ↦ N·i` on Z/r. Its rank is `Σ_{d|r} φ(d)/ord_d(N)`,
and the characteristic polynomial of σ_N is `∏_{orbits} (T^{len} − 1)`.

*Proof.* σ_N permutes the basis {X^i}. A vector is fixed iff its coefficients are constant on cycles. Elements of additive
order d in Z/r form φ(d)/ord_d(N) cycles. ∎

Every invariant of σ_N as a linear map is a function of `N mod r`. Since integers with any given ω equidistribute over residue
classes coprime to r, this is exactly as informative as knowing N mod r, i.e. not at all. **The "dimension of the Frobenius fixed
space" hope dies here**: the map whose fixed space has a dimension is the wrong map, and the right map has no dimension.

## Theorem 2 (fixed points of f ↦ f^N)

For `gcd(N, r) = 1`, including non-squarefree N:

```
#{ f ∈ R : f^N = f }  =  ∏_{p | N}  ∏_{d | r}  ( 1 + gcd(N − 1, p^{o_d(p)} − 1) )^{ φ(d) / o_d(p) }
```

*Proof.* By CRT work in one local factor `A = GR(p^k, o)` (Galois ring with residue field F_q, q = p^o). If f is a non-unit,
f ∈ pA and f^N ∈ p^N A = 0, so f = 0. If f is a unit, f^{N−1} = 1; `A^* ≅ C_{q−1} × (1 + pA)` with the second factor a p-group,
and p ∤ N − 1, so there are exactly gcd(N − 1, q − 1) solutions. ∎

Consequences:

- r = 1 is the classical Monier / Baillie–Wagstaff Fermat-liar count `∏ gcd(N−1, p−1)` (plus 0 in each coordinate).
- Idempotents (`f² = f`): exactly `2^{Σ_{p|N} κ_r(p)}`. For r = 1 this is the `2^ω` wall. For general r each prime gets weight
  `κ_r(p) ∈ [τ(r), r]`, determined by `p mod r`.
- `#Fix ≥ 3^{ω·τ(r)}` for odd N, with no upper bound in terms of ω. Multiplicities k_p do not appear at all: this family is
  blind to Ω − ω.
- Fixed points are exponentially sparse. Over odd N near 10^6 the median of `log #Fix / log |R|` is 0.30 (r = 1), 0.29 (r = 3), 0.20 (r = 5),
  so a random f is fixed with probability about `|R|^{−0.7}`.

Brute force (`exp_bruteforce.py`): formula for #Fix and for idempotents confirmed on all 1,594 pairs (N, r) with
r = 1 (N ≤ 1500), r = 2 (N ≤ 120), r = 3 (N ≤ 34), r = 4 (N ≤ 15), r = 5 (N ≤ 9). Zero mismatches.

Does log #Fix track ω? (`exp_fixcount_vs_omega.py`, exact formula, odd N in [10^6, 10^6 + 40000)):

| r | Spearman(log #Fix, ω) | Spearman(log #idempotents, ω) | median log₂#Fix for ω = 1, 2, 3, 4, 5 |
|---|---|---|---|
| 1 | −0.002 | 1.000 | 20.0, 3.2, 5.5, 7.8, 8.7 |
| 3 | −0.293 | 0.938 | 40.0, 11.7, 18.1, 25.6, 30.9 |
| 5 | −0.210 | 0.793 | 40.0, 13.4, 20.2, 24.1, 28.7 |

Among composites the median rises with ω (the floor is exactly ω·τ(r)·log₂3), but the spread within each ω class
(e.g. 3.2 to 18.4 bits for ω = 2, r = 1) swamps it: the size is driven by `gcd(N−1, p^o−1)`, not by the number of factors.
The idempotent count *is* a clean ω-statistic, and is exactly the object nobody can count without finding an idempotent
(a non-trivial idempotent of R splits N or splits X^r − 1 mod N non-uniformly).

## Theorem 3 (the AKS-introspective set)

Let `I(N, r) = { f ∈ R : f(X)^N = f(X^N) }` (a multiplicative monoid; all of R iff N is prime). Then

```
#I(N, r) = ∏_{p | N} J_p ,   J_p = ∏_{d | r} ( 1 + G_d(p, m_p) )^{ φ(d) / |⟨p, m_p⟩_d| }   if m_p > 1,    J_p = p^r   if m_p = 1,
G_d(p, m) = gcd{ p^i m^j − 1 :  i, j ≥ 0,  p^i m^j ≡ 1 (mod d) }
```

where ⟨p, m⟩_d is the subgroup of (Z/d)^* generated by p and m.

*Proof.* (mod p) With N = p^k m: `f(X)^N = f(X^{p^k})^m` in R_p, and `f(X^N) = f((X^{p^k})^m)`. Since X ↦ X^{p^k} is an
automorphism of R_p, the condition is `f(Y)^m = f(Y^m)`: "the cofactor m is introspective for f modulo p". An element of R_p is a
function φ on μ_r(F̄_p) with φ(ζ^p) = φ(ζ)^p; the condition adds φ(ζ^m) = φ(ζ)^m. On each ⟨p, m⟩-orbit of roots of order d, φ is
determined by one value v, subject to `v^e = v` for every e = p^i m^j ≡ 1 (mod d). Since p^{o_d} is such an e, v ∈ F_{p^{o_d}}
and the number of admissible v is 1 + G_d.
(lifting to p^k) `T(f) = σ_N^{−1}(f^N)` satisfies f ≡ g (mod p^j) ⇒ T(f) ≡ T(g) (mod p^{j+k}) because p^k | N. So two fixed
points congruent mod p are equal mod p^k, and iterating T from any lift of a mod-p fixed point converges to a fixed point. Hence
reduction mod p is a bijection on fixed points. ∎

Brute force: confirmed on all squarefree cases of the 1,594 pairs via the formula, and on every non-squarefree case in range
(e.g. N = 45, r = 2: 225 = 15²; N = 28, r = 3: 512; N = p^k: p^r).

Reading: `#I` depends only on rad-level data. For a prime power it is `rad(N)^r`, which is how AKS can separate primes from prime
powers only with the extra perfect-power step. For everything else the factor at p measures how far the pair (p, m_p) is from
being multiplicatively dependent, which is exactly the AKS proof, read as a counting formula. The number of primes is the
number of factors in the product and nothing else.

## Proposition 4 (uniform-or-split: linear algebra over Z/N is ω-blind)

Let A be any matrix over Z/N (for instance the matrix of multiplication by an AKS defect, of σ_N − 1, or of anything built from
poly(log N) ring operations). Run Gaussian elimination, choosing unit pivots and taking gcd(entry, N) on each candidate.
Then exactly one of the following happens:

- some entry e has `1 < gcd(e, N) < N`: **a proper divisor of N is output**; or
- every entry met is 0 or a unit: A has a reduced echelon form with unit pivots, so ker A and im A are free direct summands
  whose rank is **the same modulo every prime power of N**.

*Proof.* A non-zero non-unit e of Z/N has 1 < gcd(e, N) < N. If none occurs, elimination proceeds exactly as over a field. ∎

So the rank of Ann(D(f)), `deg gcd(D(f), X^r − 1)`, Smith/Howell invariants, and so on, are all either uniform across the primes
or a factoring event. This is Lenstra's "pretend N is prime; a failure is a factor" principle, used as a no-go statement.

**Corollary 4′ (Howell/Smith forms and Fitting ideals; answer to the PI's question).** Two parts.

- *If the per-prime nullities differ, a factor is necessarily exposed.* This is the first branch of Proposition 4: unequal ranks
  mod p and mod q force some pivot candidate to be 0 mod one and non-zero mod the other. Howell form (Storjohann–Mulders) makes this
  canonical: it runs in poly time without factoring, and its diagonal entries are divisors of N; unequal local ranks mean some
  diagonal entry is a proper divisor.
- *If they are equal, no division-free invariant of the module sees ω.* Every ideal of Z/N is (g) for a divisor g | N, and g is
  computable from generators by gcds. So any **ideal-valued** invariant (Fitting ideals = ideals of minors, determinantal ideals,
  annihilators, the Smith invariants) is a divisor of N: either trivial (1 or N, uniform across primes) or a proper divisor (a
  factoring event). An **element-valued** invariant (a determinant, a trace, a coefficient of a characteristic polynomial) is a
  residue x ∈ Z/N; ring operations can only test it for zero or take gcd(x, N), which is the same dichotomy. Its remaining content
  is its integer lift, which is the non-generic gap discussed below.

So an operator M(N) over Z/N "whose nullity tracks ω" cannot exist in the useful sense: nullity over Z/N is a per-prime vector, and
ω would be its *length*, which is visible only when the entries disagree, i.e. only by splitting N. An operator whose nullity is a
function of ω would have to live over a ring that does not decompose along the primes of N (Z, Q, F_ℓ with ℓ ∤ N), and then the
question becomes how N enters its entries, which is the lift question again.

How often is it a factoring event? (`exp_sideexit.py`: N = pq with p, q of b bits, random f ∈ R, Euclid on gcd(h, X^r − 1) with
h = f^N − f ("fermat") or h = f(X)^N − f(X^N) ("aks"), 4000 trials per cell; the two kinds agree within noise, "aks" shown.)

| b (bits per prime) | r = 1 | r = 2 | r = 3 | r = 4 | r = 6 |
|---|---|---|---|---|---|
| 6  | 14.5% | 29.9% | 25.2% | 36.9% | 38.9% |
| 8  | 5.6% | 13.3% | 10.5% | 14.9% | 18.8% |
| 10 | 3.3% | 5.3% | 4.6% | 7.1% | 9.2% |
| 12 | 0.65% | 1.2% | 1.3% | 1.9% | 2.2% |
| 14 | 0.20% | 0.38% | 0.50% | 0.70% | 0.78% |
| 16 | 0.10% | 0.17% | 0.05% | 0.12% | 0.30% |

The rate is `≈ c_r · gcd-factor / p`: roughly halving per extra bit, i.e. exponentially small in the bit length. Mechanism: a
component of R_p over a root of order d is killed iff `f(ζ)^{N−1} = 1` in F_{p^o}, probability `gcd(N−1, p^o−1)/p^o`. Forcing it by
replacing N − 1 with a smooth exponent is the Bach–Shallit cyclotomic (Φ_d(p)) factoring method, so the side exit is a known
exponential-time factoring algorithm, not a new window.

## Proposition 5 (density dichotomy: informative pass rates already factor)

Let g be any straight-line program over Z/N and call a "passing" if g(a) = 0 in Z/N. With ρ_p the local pass probability
modulo p^{k_p}, CRT gives `Pr[pass] = ∏ ρ_p`, which would read off ω if the ρ_p were known constants in (0, 1) (as in
`#{x² = 1}/#units`-type identities). But for any prime p₀ | N,

```
Pr[ gcd(g(a), N) is a proper divisor ]  ≥  (1 − ρ_{p₀}) · ∏_{p ≠ p₀} ρ_p  ≥  (1 − ρ_{p₀}) · Pr[pass].
```

So if the pass rate is large enough to estimate (≥ 1/poly) and some local rate is bounded away from 1 (otherwise the statistic
says nothing), a random a splits N with probability ≥ 1/poly. *Equational pass-rate statistics estimate ω only where they
factor N.* This covers "estimate #Fix(F)/|R| by sampling", "fraction of a passing the AKS congruence for small r", Fermat and
Miller–Rabin liar densities, and their analogues in R.

## The only gap: integer lifts

Propositions 4 and 5 are statements about ring operations plus zero-tests/gcds. They say nothing about algorithms that use the
integer representative of an element of Z/N, and that gap is real: the Jacobi symbol lives there (it is provably hard for generic
ring algorithms yet easy via reciprocity). So I tested whether the lifts of AKS defects carry any ω signal.

`exp_features.py`: N in the common window [2^46, 2^46.5), product of k equal-size primes, k = 2, 3, 4; 3000 samples per class;
r ∈ {5, 7, 8, 9}, defects of X + 1 and X + 2. 55 features: mean coefficient / N, c₀/N, sum of coefficients mod N, sum of Jacobi
symbols (c_i / N), number of zero coefficients, popcount of a normalised coefficient, 2^{N−1} mod N and its Jacobi symbol, orbit counts.

- max |AUC − ½| over the 55 features: **0.020** (k = 2 vs 3) and **0.025** (k = 2 vs 4), with noise sd ≈ 0.007. Consistent with the
  maximum of 55 nulls.
- The most deviant feature (sum of Jacobi symbols, r = 8, a = 1) was re-run on 12,000 fresh samples per class
  (`exp_replicate.py`): AUC 0.499 and 0.492. No effect for 2 vs 3; the 2 vs 4 number is about 2σ and I read it as noise, but it
  is not excluded as a tiny small-prime effect (the k = 4 class has 12-bit primes).
- Side exits (content gcd) per class: 0, 0, 24 out of 24,000 tests each. They track the size of the smallest prime, not ω.
- Cautionary note: a first run without the common N-window showed popcount "signals" at AUC 0.45. That was the size of N
  leaking, and vanished once the window was fixed. Any future lift-feature experiment needs this control.

This is weak evidence (naive features, modest N), but it is the outcome the theory predicts for anything not built on a
reciprocity law.

## Baseline (idea C1 / #9): smooth-peel + primality + perfect power

`baseline.py` strips all primes ≤ B, then returns exact (ω, Ω) if the cofactor is 1, a prime, or a prime power, else `None`.
(Primality uses BPSW as a stand-in for AKS: same decision, practical speed.) Validated against full factorisation on 3000 random
40-bit N: 1853 resolved, 0 wrong, 0 wrongly unresolved.

Fraction of random n-bit integers resolved (2000 samples per cell), with u = log N / log B:

| bits | B = 10³ | B = 10⁶ | u (B = 10⁶) | e^γ / u (B = 10⁶) |
|---|---|---|---|---|
| 32 | 0.807 | 1.000 | 1.6 | 1 |
| 64 | 0.343 | 0.805 | 3.2 | 0.555 |
| 128 | 0.164 | 0.349 | 6.4 | 0.277 |
| 256 | 0.072 | 0.152 | 12.8 | 0.139 |
| 512 | 0.037 | 0.066 | 25.7 | 0.069 |
| 1024 | 0.015 | 0.036 | 51.4 | 0.035 |

Heuristic: the resolved set is essentially {smooth · prime}, of density `Σ_{s B-smooth} 1/(s·log(N/s)) ≈ e^γ log B / log N = e^γ/u`
(Mertens), and the table matches this for u ≳ 10. **With any B = poly(log N) the baseline resolves a vanishing fraction,
Θ(log log N / log N), of inputs.** So "exact on a large class" needs qualifying: the class is explicit but has density zero, and the
hard core (cofactor with ≥ 2 distinct primes > B) is asymptotically everything.

## Novelty (from memory; not re-checked against sources in this thread)

- Theorem 1: trivial. Theorem 2: Monier (1980) / Baillie–Wagstaff (1980) liar counts transplanted to the cyclotomic ring; same
  shape as liar counts for Grantham's Frobenius pseudoprimes. Theorem 3: the AKS group-size argument stated as an exact count; I have not seen it
  written as a formula, but it is a corollary of the AKS proof, not a new idea.
- Proposition 4: Lenstra's side-exit principle; Howell-form linear algebra over Z/N. Side-exit mechanism: Bach–Shallit,
  "Factoring with cyclotomic polynomials" (1989).
- Proposition 5: folklore in the Miller–Rabin / "square roots of 1" tradition; I have not seen it stated at this generality.
- Generic-ring context: Aggarwal–Maurer (2009), and Jager–Schwenk on the Jacobi symbol being hard for generic ring algorithms.
  The latter is the standard warning that generic barriers do not transfer to algorithms using integer lifts.

Classification for the literature thread: **known / dead end for ring-operation methods**, with two reusable quick-reject lemmas.

## Suggestions for the coordinator

1. Add Propositions 4 and 5 to the dead-end list as tests any proposed invariant must pass: "is it a rank over Z/N?" and "is it
   the pass rate of an equation?" Either answer yes ⇒ ω-blind or factoring.
2. The surviving direction is non-generic use of lifts with a reciprocity law. In this ring the natural object is the r-th power
   residue symbol in Z[ζ_r] (poly-time via Eisenstein reciprocity). It is a character, so it gives ∏ χ(p)^{k_p} with χ(p)
   depending on p; the question worth one worker is whether any *family* of such symbols can be combined to cancel the dependence
   on p (the "g(p) = ζ for all p" target in the analytic notes). I expect not, but it is the only door this probe leaves open.
3. Semiprime vs 3-prime at equal size, in a common N-window, is a good standard benchmark for every future empirical claim.

## Reproduce

```
cd work/frobenius
python3 exp_bruteforce.py out.json      # Theorems 2, 3 (16 s)
python3 exp_fixcount_vs_omega.py        # log #Fix vs omega
python3 exp_sideexit.py                 # Proposition 4 side-exit rates (~2 min)
python3 exp_features.py 3000 out.json   # lift features, AUC (1 min)
python3 exp_replicate.py                # replication of the most deviant feature
python3 baseline.py 2000                # baseline resolved fraction (50 s)
```
Requires `sympy`.
