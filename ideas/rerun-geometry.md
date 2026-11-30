# Geometry and dynamics ideation rerun

*Idea-generator thread "Ideate: geometry and dynamics tests", 2026-11-30. Lens: elliptic curves and
abelian varieties mod N, isogeny graphs, modular curves, dynamics of maps on ℤ/N (cycle structure,
permutation signs), and topology or cohomology of objects built from N. Target: SEMIPRIME (Ω(N) = 2)
and k-almost-primality. Labels follow `SYNTHESIS.md` §0, and every claim was run against
[`REVIEW_CHECKLIST.md`](../REVIEW_CHECKLIST.md).*

**Method.** Part A was written before reading `ideas/`, `work/` or `SYNTHESIS.md` (started
13:31 UTC, finished 13:33 UTC). It is reproduced unchanged except for two bracketed markers, one
correction and one clarification. Part B maps each idea onto the existing notes. Part C reports four numeric checks
(scripts in [`rerun-geometry/`](rerun-geometry/), stdlib only, under 15 s in total). Part D gives
verdicts and what to do next.

## Summary

- **Most of the lens lands in hubs the project already has.** Nine of the twelve ideas are covered:
  permutation signs (`work/permutation-sign.md`), cusps and the Fricke trace (`rerun-fourier.md` F9),
  class numbers and genus theory (R3, `semiprime-round.md` S3), bare counts and modular-form
  coefficients (S2), descent values (R1), and the vcd and Euler characteristic of SL₂(ℤ[1/N])
  (`rerun-algebraic.md` C5). By checklist A.8 this is not evidence that the map is complete; it says
  this lens, as I applied it, found no new mechanism.
- **New, small, proved: an elliptic Zolotarev sign.** For E over ℤ/N with #E(𝔽_p) odd at every
  p | N and gcd(m, #E(ℤ/N)) = 1, the permutation P ↦ [m]P of E(ℤ/N) has sign (m / #E(ℤ/N)), a Jacobi
  symbol of the hidden group order. That puts E(ℤ/N) beside the Dickson family in the class "Jacobi
  symbol of a hidden integer" (`permutation-sign.md` Thm 4.3, Question 6.5). **[proved, elementary;
  the abelian-group lemma is classical, prior-art check pending]** Checked on 471 single-prime and 73
  two-prime cases (C2).
- **New, small, proved: Presburger signs are periodic.** A permutation family of [0, N) defined by one
  fixed Presburger formula has an eventually periodic sign in N (Woods's quasi-polynomiality theorem).
  So no such family has sign μ(N) or λ(N); this is the mechanism behind the congruence case of the
  permutation-sign dichotomy. **[proved, given Woods 2015]**
- **New, closed avatar: isogeny graphs over ℤ/N.** Root counts of modular polynomials, closed-walk
  counts and Hecke-orbit counts over ℤ/N are CRT products of local counts, so they reduce to the 2^ω
  census or to class-number sums. **[proved, elementary]** No worker needed.
- **The queued descent search for class-number sums (S3(b)) is null on the forms tested.** For
  H(x, D) = Σ_{0<a<x} (a/D), no one-step Euclid descent with congruence side data, and no function of
  the continued-fraction digits of D/x mod 4 or mod 8, determines H(x, D) mod 8. In well-populated
  groups at least 1.88 of 2 bits (D prime) and 2.91 of 3 bits (D squarefree composite) stay
  undetermined, while the same test recovers the Jacobi symbol exactly. **[empirical, D ≤ 2001,
  feature families listed in C3]**
- **One correction to my own blind draft.** G11 said cheap Euler characteristics are ω-blind. That
  holds for Tate's Galois-cohomology Euler characteristic, but χ(SL₂(ℤ[1/N])) = −(1/12)∏_{p|N}(1 − p)
  carries μ(N)·φ(N) for squarefree N, which is factoring-hard; `rerun-algebraic.md` C5 already says so.
- **The fake Frobenius x ↦ x^N** (G1) has sign −μ(N) on squarefree N ≡ 3 (mod 4) and +1 on N ≡ 1
  (mod 4), checked on all 1,875 valid N < 6000. It is the case k = N of `permutation-sign.md` Thm 2.1,
  so it is a μ-oracle in disguise, not a new route.

## Part A. Blind draft (written before reading ideas/, work/ or SYNTHESIS.md)

Notation: N odd, not a perfect power (both are poly-time pre-tests). SEMIPRIME means Ω(N) = 2.
For squarefree N the target is ω(N) = 2. Every idea states (i) what information is present,
(ii) what is known to be computable, (iii) the cheapest decisive test.

### G1. The fake-Frobenius sign: sgn(x ↦ x^N on Z/N)

For prime N the map x ↦ x^N is the identity (Fermat). For composite N it is a permutation of Z/N
exactly when gcd(N, p−1) = 1 for every p | N, and on the Z/p factor it acts as x ↦ x^{N/p}
(because N ≡ N/p mod p−1). Hand derivation: the sign of x ↦ x^u on Z/p equals the sign of
multiplication by u on Z/(p−1), which localizes to the 2-part Z/2^a (a = ν₂(p−1)), and there it is
−1 iff a ≥ 2 and u ≡ 3 mod 4. Summing over p | N gives, for squarefree N:

* N ≡ 1 mod 4: sign = +1.
* N ≡ 3 mod 4: sign = (−1)^{#{p | N : p ≡ 1 mod 4}} = −μ(N).

So the most natural "Frobenius of a composite" has a sign that is information-complete for μ(N) on
N ≡ 3 mod 4 and carries nothing on N ≡ 1 mod 4. Present: μ. Computable: no reciprocity is known for
signs of power maps, and the local factor p ↦ −χ₋₄(p) is not a character (see G2), so no reciprocity
law can produce it. Test: verify the formula numerically (cheap), then treat the sign as a μ-oracle,
not as a new route.

### G2. Sign-mixing lemma and the parity ceiling (filter)

Lemma (elementary). If σ = ∏_p σ_p acts on a CRT product S = ∏_p S_p, then
sgn σ = ∏_p sgn(σ_p)^{∏_{p'≠p} |S_{p'}|}. Hence: all |S_p| odd ⇒ sign is multiplicative over p;
exactly one |S_p| even ⇒ sign is that one local sign; two or more even ⇒ sign is +1.
Consequences. (a) Signs of permutations of Z/N, (Z/N)^d, (Z/N)^×, P¹(Z/N), E(Z/N) that commute with
CRT are multiplicative over p | N or degenerate; they never mix primes non-multiplicatively. *[Clarified in Part B.]*
(b) A multiplicative sign ∏_p g(p) is cheap by reciprocity only when g is a character of a fixed
abelian Galois group; then it is a Jacobi-type symbol of N. If g is a character times −1, the
product is μ(N)·(Jacobi), which is the believed-hard parity.
(c) Parity ceiling: even a μ- or λ-oracle does not decide SEMIPRIME (Ω = 2 and Ω = 4 have the same
parity). Any sign or parity route must be combined with something that reads Ω mod 4 or 2^ω mod 8.
Test: confirm the lemma on random permutations and on x^k, P¹(Z/N), E(Z/N) maps (cheap).

### G3. The 2^ω census and the mod-8 criterion

For squarefree odd N, these counts all equal 2^ω(N) (or 2^{ω−1}): idempotents of Z/N;
solutions of x² ≡ 1; cusps of Γ₀(N); the Atkin–Lehner group W(N); ambiguous classes and genera of
discriminant −4N (2^{ω−1}, genus theory); r₂(N)/4 when every p | N is 1 mod 4.
So SEMIPRIME for squarefree N is equivalent to "any one of these counts is 4 mod 8". This turns the
target into a residue question: we need the count mod 8, not the count, and not any witness.
A positive route would be a Lefschetz-type realization: a poly(log N)-size operator T(N), buildable
without factoring, whose trace is ≡ 2^ω mod 8. Present: yes (each count determines ω). Computable:
none known; Burnside counting of orbits produces divisor sums (Wall B). Test: for each census item,
write down the cheapest known formula and check whether it is a divisor sum; any item that is not a
divisor sum is a lead.

### G4. Fricke-involution Lefschetz: the one Atkin–Lehner operator that needs no factors

W_N = [[0, −1], [N, 0]] is writable from N alone, unlike W_Q for Q ‖ N. Its fixed points on X₀(N)
are CM points; for N > 4 their number is h(−4N) + h(−N)·[N ≡ 3 mod 4] (Fricke/Ogg). Lefschetz gives
\#Fix(w_N) = 2 − 2·tr(w_N | S₂(Γ₀(N))). Genus theory: 2^{ω−1} divides h(−4N), and h(−4N)/2^{ω−1} is
odd iff the 4-rank (Rédei) is zero. So tr(w_N | S₂(Γ₀(N))) mod 8 would give a one-sided SEMIPRIME
certificate: if ν₂(h(−4N)) = 1 then ω ≤ 2. Present: yes. Computable: computing this trace is
computing class numbers; best known algorithms are subexponential (Hafner–McCurley) and do not use
factors, but are not polynomial. Test: measure, for semiprimes vs 3-almost-primes, how often
ν₂(h(−4N)) = ω − 1 holds (certificate rate), so the payoff of a cheap class-number-mod-8 is known.

### G5. The order channel: incomplete Jacobi sums and a Euclid descent

The only non-CRT information a computation mod N can use is archimedean (the order on 0..N−1) or an
integral lift. The order channel already gives one arithmetic invariant cheaply: Gauss's lemma
(Jenkins's Jacobi version) writes (a/N) as the parity of #{x < N/2 : ax mod N > N/2}, and the floor
sum Σ_x ⌊(ax+b)/N⌋ is computed by a Euclid-style descent in O(log N). The next object up is the
incomplete Jacobi sum S(M, N) = Σ_{0<x<M} (x/N). For squarefree N ≡ 3 mod 4, N > 3,
S(N/2, N) = (2 − (2/N))·h(−N). By G4, h(−N) mod 4 or mod 8 is a one-sided SEMIPRIME certificate.
Question: does S(M, N) obey any descent (N, M) → (M, N mod M) like floor sums do?
Present: yes (via class numbers). Computable: no descent is known; Pólya–Vinogradov only bounds it.
Test: fit candidate two-term reciprocity relations on exact S(M, N) tables (small N), and check the
2-adic certificate rate numerically. A clean failure narrows the order channel; a fit is a lead.

### G6. Presburger-sign periodicity (filter on the order channel)

Claim. Fix a Presburger formula φ(x, y; N) whose solution set for each N is the graph of a
permutation π_N of [0, N). Then the inversion count of π_N is a Presburger counting function in the
single parameter N, hence an eventually quasi-polynomial function of N (Woods; Barvinok for fixed
dimension), so sgn(π_N) is eventually periodic in N. μ(N) and λ(N) are not eventually periodic, so
no one-parameter Presburger permutation family has sign μ or λ. Jacobi symbols escape only because
(a, N) enter jointly through multiplication a·x, which is outside Presburger and is handled by the
Euclid descent instead. Consequence: the order channel must use two growing parameters coupled by a
Euclid-like recursion; G5 is the natural next candidate. Test: none needed beyond citing the
quasi-polynomiality theorem and checking it on two toy families.

### G7. Modular-form coefficients at composite N

r₂(N)/4 = Σ_{d|N} χ₋₄(d) equals 2^ω when every p | N is 1 mod 4: the N-th coefficient of the weight-1
form θ². More generally a_N of an Eisenstein series is a twisted divisor sum, and a_N of a cusp
eigenform is multiplicative in the prime factors. Edixhoven–Couveignes compute a_p (for example
Ramanujan τ(p)) in poly(log p) through mod-ℓ Galois representations, but only at primes: there is
no "Frob_N" for composite N, only its determinant N mod ℓ. Bach–Charles ("The hardness of computing
an eigenform") show coefficients of cusp eigenforms at RSA moduli are as hard as factoring.
Open spot: the Eisenstein / theta case, where the Galois representation is reducible (1 ⊕ χ), and
only a_N mod 8 is needed (G3). Present: yes. Computable: unknown; the determinant (abelian) part is
cheap, the trace (non-abelian or reducible-sum) part is the problem. Test: literature check of
Bach–Charles's scope and of Shallit–Shamir (equivalences with the number of divisors).

### G8. Isogeny graphs and Brandt matrices over Z/N (filter)

Roots of Φ_ℓ(j, Y) mod N, closed walks in the ℓ-isogeny graph over Z/N, and orbit counts of Hecke
correspondences are all CRT products of local counts, so each is a multiplicative function of the
local data and reduces to the census of G3 (root counts are 2^ω-type) or to class-number sums
(Brandt-matrix traces are Eichler–Selberg class-number sums, as in G4). Supersingular objects do
not exist over Z/N for composite N. Expected verdict: no new channel; the isogeny lens re-derives
G3/G4. Test: one table showing #roots of Φ₂(j, Y) mod N equals the product of local root counts.

### G9. Kummer and Miller-function Jacobi symbols on E(Z/N) (filter)

Put a point on E by construction (choose x₀, y₀, a and set b = y₀² − x₀³ − a·x₀, so no square root
mod N is needed). With E: y² = (x − e₁)(x − e₂)(x − e₃), the Jacobi symbols ((x_P − e_i)/N) and the
symbols of Miller-function values (f_{m,P}(Q)/N) are cheap (group law mod N, then reciprocity), and
each equals the product over p | N of the local 2-descent (Kummer) image or local pairing value.
They are multiplicative over p, so by G2(b) they are Jacobi-type products of Frobenius-class
characters; they cannot carry (−1)^ω. Expected verdict: the elliptic version of the quadratic
character family, rank 1. Test: a short table confirming multiplicativity.

### G10. Real-quadratic infrastructure: the continued fraction of √N

The CF expansion of √N is a non-CRT (archimedean) dynamical system on reduced forms of discriminant
4N. Its period parity decides the negative Pell equation x² − Ny² = −1, which needs every odd p | N
to be 1 mod 4 and then depends on the Rédei 4-rank; ambiguous forms on the principal cycle factor N
(SQUFOF). So the period parity is an ω-sensitive 2-adic invariant, but every known way to read it
walks the cycle (length ≈ regulator, up to √N). Present: partially (a 4-rank statistic, not ω).
Computable: not known. Test: tabulate solvability of the negative Pell equation by ω for N with
all p ≡ 1 mod 4, to see how much ω information it carries even if it were free.

### G11. Euler-characteristic filter, and why the function-field mirror escapes

Topological lens: Spec Z[1/N] behaves like a 3-manifold with a link of ω(N) components removed, and
ω appears in individual Betti numbers (dim H¹ét(Spec Z[1/N], F₂) = ω + O(1)). But the invariants a
cohomology theory makes cheap are alternating sums (Tate's global Euler characteristic, Lefschetz
numbers), and in Tate's formula finite places contribute zero, so these are ω-blind. *[Corrected in Part B: true for Tate's formula, false for Euler characteristics of S-arithmetic groups.]* Lefschetz
numbers of CRT-compatible maps are products of local traces (multiplicative, G2). In F_q[t] the
analogue of ω is cheap because Frobenius is F_q-linear on F_q[t]/(f) and Berlekamp's fixed space has
dimension ω. Over Z/N, x ↦ x^N is not additive; its additivity defect is exactly where AKS lives.
Expected verdict: framing only; it names the gap ("a linear Frobenius over Z/N").
Test: none beyond the literature.

### G12. Z/8-valued Gauss-sum invariants as the natural target type

G3 says SEMIPRIME needs 2^ω mod 8, a Z/8-valued quantity. The cheap Z/8-valued invariants in
arithmetic are Gauss-sum phases (Milgram/Brown: Σ_{x∈A} e(q(x)) = √|A|·e^{2πiσ/8}). For the 2-torsion
group T = {x : x² ≡ 1 mod N} ≅ (Z/2)^ω, a Gauss sum of a quadratic refinement on T has modulus
2^{ω/2} and Brown invariant in Z/8, so it would read ω. Obstruction to test: cheap complete sums over
Z/N factor into local sums over Z/p of modulus √p, while a sum over T needs local sums supported on
{±1 mod p}; no weight that is cheap mod N restricts to {±1} at every p without enumerating.
Expected verdict: a precise "support obstruction" statement; positive only if some cheap weight
concentrates on T. Test: search small weight families numerically for concentration on T.

## Part B. Overlap check

Read after Part A: `SYNTHESIS.md`, `ideas/rerun-merged.md`, the relevant parts of
`work/permutation-sign.md`, `work/bare-counts.md`, `ideas/rerun-fourier.md`, `ideas/rerun-algebraic.md`,
`ideas/semiprime-round.md`, and keyword searches over `ideas/`, `work/` and `literature/`.

| idea | where the repo already has it | verdict |
|---|---|---|
| G1 fake-Frobenius sign | `permutation-sign.md` Thm 2.1 (every valid exponent k); §6.3 notes that x ↦ x^N on ℤ/k is +1 for prime k | **covered**: k = N is a valid exponent exactly when gcd(N, p − 1) = 1 for all p ∣ N. Formula confirmed numerically (C1). |
| G2 sign mixing, parity ceiling | `permutation-sign.md` (CRT sign product, congruence criterion, Cor 3.3, Prop 6.4); SYNTHESIS §6.1 | **covered**. The new use is G2 applied to E(ℤ/N): see C2 and D.1. |
| G3 2^ω census, mod-8 target | cusps = T-orbits on P¹(ℤ/N) (`rerun-fourier.md` F9); r_D(N) and bare counts (S2); √1 counts unsamplable (`semiprime-aks.md`); h mod 2^{r+1} (S3) | **covered** as facts. The "one count mod 8 decides squarefree SEMIPRIME" phrasing is a restatement, not a result. |
| G4 Fricke Lefschetz | F9: "Fricke trace = class number, routes into F4"; `rerun-merged.md` §3.2 | **covered**. |
| G5 incomplete Jacobi sums, descent | `rerun-merged.md` §3.2 step 2 and SYNTHESIS §6.4 queue exactly this search (S3(b)) | **covered as a question, not yet run**. Run here as C3; null on the forms tested. |
| G6 Presburger-sign periodicity | `bare-counts.md` Thm C (Ehrhart/Barvinok counts are quasi-polynomials in N) | **partly new**: the application to permutation signs and its link to the congruence case of the sign dichotomy are not in the repo (D.2). |
| G7 modular-form coefficients | `semiprime-round.md` S2; `rerun-merged.md` §3.2 step 3 (Bach–Charles, Edixhoven–Couveignes) | **covered**; the literature check is already queued. |
| G8 isogeny graphs, Brandt matrices | no match for "isogen", "Brandt" or "modular polynomial" | **new avatar, closed by CRT** (D.3). |
| G9 Kummer / Miller-function Jacobi symbols | R1 (every descent value is a product of local characters) | **covered**. |
| G10 continued fraction of √N, negative Pell | `semiprime-round.md` (negative Pell is a face of the genus hub S3); W7's CF classifier (`rerun-wildcard.md`, SYNTHESIS §6.5) | **covered**. |
| G11 Euler characteristic, function-field mirror | `rerun-algebraic.md` C5 (vcd = 1 + ω; χ(SL₂(ℤ[1/N])) gives φ) and C3 (function-field mirror) | **covered, and my blind claim was wrong** (see the correction below). |
| G12 Z/8 Gauss sums on the 2-torsion | no match for "Milgram" or "Brown invariant"; R4 (moments) and S2 (r_D(N) = a sum over Hall divisors) are the nearest | **framing only**; the support obstruction stays a heuristic (D.4). |

**Correction to G11 (marked in Part A).** "Invariants a cohomology theory makes cheap are ω-blind"
is false as a general statement. It holds for Tate's global Euler characteristic of G_S-modules, where
finite places contribute nothing. It fails for Euler characteristics of S-arithmetic groups:
χ(SL₂(ℤ[1/N])) = −(1/12)∏_{p|N}(1 − p) (Serre), which for squarefree N equals −(1/12)·μ(N)·φ(N), and
χ(Γ₀(N)) = −ψ(N)/12 with ψ(pq) = N + p + q + 1. Both are information-complete and factoring-hard
(φ and ψ each give p + q for N = pq). The corrected filter is: **an Euler characteristic of a level-N
arithmetic object is either ω-blind or carries a size-like local product such as φ or ψ, which factors
N.** That is a restatement of `rerun-algebraic.md` C5, labeled **[sketch]** as a general claim.

**Clarification to G2(a) (marked in Part A).** The list "ℤ/N, (ℤ/N)^d, (ℤ/N)^×, P¹(ℤ/N), E(ℤ/N)"
mixes cases: on (ℤ/N)^× and P¹(ℤ/N) every local factor has even size, so a CRT-product permutation
has sign +1 as soon as two odd primes divide N; on E(ℤ/N) the local sizes #E(𝔽_p) can be odd or
even, and that is what makes C2 non-trivial.

## Part C. Numeric checks

All scripts are in [`rerun-geometry/`](rerun-geometry/), use only the Python standard library, and have their outputs saved beside them (`*.out`).

**C1. Fake-Frobenius sign (G1).** `signs.py`. Every odd squarefree N < 6000 with gcd(N, p − 1) = 1 for
all p ∣ N (1,875 values, primes included): x ↦ x^N is a permutation of ℤ/N and its sign is +1 for
N ≡ 1 (mod 4) and −μ(N) for N ≡ 3 (mod 4). No mismatches. Counts by (ω, N mod 4, sign):
ω = 2: (1, +1) 462 and (3, −1) 463; ω = 3: (1, +1) 83 and (3, +1) 84; ω = 4: (1, +1) 1.
**[proved: case k = N of `permutation-sign.md` Thm 2.1; checked]**

**C2. Elliptic Zolotarev (G2, G9).** `signs.py`. Sixty random curves y² = x³ + ax + b over 𝔽_p,
11 ≤ p < 140, with #E(𝔽_p) odd; for every m in 2..11 coprime to #E the sign of P ↦ [m]P on E(𝔽_p)
equals (m / #E(𝔽_p)) in all 471 cases. For pairs of such curves at distinct primes the sign of
[m] on the product set E(𝔽_p) × E(𝔽_q), computed directly as one permutation, equals
(m / #E(𝔽_p)·#E(𝔽_q)) in all 73 cases. **[proved, elementary (D.1); checked]**

**C3. One-step Euclid descent for H(x, D) mod 8 (G5; queued S3(b)).** `descent_search.py`, output in
`descent_search_2001.out`. Here H(x, D) = Σ_{0<a<x} (a/D). For every odd D ≤ 2001 and odd x in [3, D)
with r = D mod x ≠ 0, I grouped the instances by the data a step (x, D) → (r, x) could carry and
measured the conditional entropy of H(x, D) mod 8:

| side data (D ≤ 2001) | D prime: bits left of 2.0 (all groups / groups with ≥ 30 members) | D squarefree composite: bits left of 3.0 |
|---|---|---|
| positive control: (x/D) from (r/x) and D, x, r mod 8 | 0.000 / 0.000 (of 1.0) | 0.000 / 0.000 (of 1.55) |
| A: D, x, ⌊D/x⌋ mod 8 and H(r, x) mod 8 | 1.979 / 1.984 | 2.972 / 2.974 |
| B: A plus r mod 8, (x/D), (r/x), H(x mod r, r), H(x − r, x) | 1.847 / 1.976 | 2.738 / 2.943 |
| C: D, x, ⌊D/x⌋, r mod 16, H(r, x) mod 8, (x/D) | 1.784 / 1.955 | 2.634 / 2.913 |

The drop in the "all groups" column is a small-sample effect: it shrinks as D grows (row B, primes:
1.716 bits at D ≤ 1201, 1.847 at D ≤ 2001) and nearly vanishes in groups with at least 30 members.
For prime D, H(x, D) ≡ x − 1 (mod 2), which is why the target has 2 bits rather than 3.

**C3b. Any function of the continued-fraction digits (G5, G6).** Same script with a second argument,
output in `descent_cf_2001.out`. For prime D ≤ 2001 and odd x coprime to D, I keyed each instance by
(D mod 8, x mod 8, the full sequence of partial quotients of D/x reduced mod m). Any procedure that
reads only those digits mod m, finite-state or not, would make H(x, D) mod 8 a function of the key.

| m | Jacobi control: bits left (groups ≥ 30) | H(x, D) mod 8: bits left of 2.0 (groups ≥ 30) | share of data in groups ≥ 30 |
|---|---|---|---|
| 2 | 0.688 | 1.967 | 0.77 |
| 4 | 0.000 | 1.936 | 0.33 |
| 8 | 0.000 | 1.880 | 0.13 |

The Jacobi symbol is a function of the digits mod 4, as reciprocity predicts, and H(x, D) mod 8 is
not close to one. **[empirical, scoped]** The null covers descents whose state is the listed side
data or the digit sequence mod 2, 4 or 8, at D ≤ 2001. It does not cover descents that carry the
digits' full values, extra integer state, or several auxiliary sums at once (as floor-sum recursions
do), and it says nothing about algorithms that are not descents.
At m = 8 only 13% of instances sit in groups of 30 or more, and those are biased toward short
expansions, so the m = 8 row is the weakest of the three.

**C4. Lucas factorization of Hasse-type polynomials (D.5).** `hasse_lucas.py`. For
H_n(λ) = Σ_k C((n − 1)/2, k)²·λ^k, every odd composite n < 700, every prime p ∣ n and λ ∈ [−3, 5]:
H_n(λ) ≡ H_p(λ)·H_{n/p}(λ) (mod p) in all 4,203 cases. **[proved, elementary: Lucas's theorem; checked]**

## Part D. Verdicts and next steps

### D.1 Elliptic Zolotarev: a second hidden-integer sign family

**Lemma [known in substance: Frobenius–Zolotarev for abelian groups].** Let A be a finite abelian
group of odd order and gcd(m, |A|) = 1. Then x ↦ mx has sign (m / |A|) (Jacobi symbol).
*Proof.* Write A ≅ ⊕ ℤ/n_i with every n_i odd. For a product permutation σ_B × σ_C on B × C,
sgn = sgn(σ_B)^{|C|}·sgn(σ_C)^{|B|}, which is sgn(σ_B)·sgn(σ_C) when both sizes are odd. On ℤ/n with
n odd, multiplication by m has sign (m/n) (Frobenius's extension of Zolotarev's lemma). The Jacobi
symbol is multiplicative in the modulus, so the product is (m / ∏ n_i) = (m / |A|). ∎

**Corollary [proved, elementary].** Let N be squarefree and coprime to 6·disc(E), so that
E(ℤ/N) ≅ ∏_{p|N} E(𝔽_p). If #E(𝔽_p) is odd for every p ∣ N and gcd(m, #E(ℤ/N)) = 1, then
sgn(P ↦ [m]P on E(ℤ/N)) = (m / #E(ℤ/N)). If exactly one #E(𝔽_p) is even, the sign is the local sign at
that p; if two or more are even, it is +1 (G2).

**What it means.** The local sign at p is (m / (p + 1 − a_p(E))), which depends on the Frobenius trace
and not on p modulo any fixed M, so by the exact criterion of `permutation-sign.md` this is not a
congruence family. It joins the Dickson family (Ψ(N)/k) as a Jacobi symbol of a hidden integer, with
one difference: the curve can be varied, so an oracle returns Jacobi symbols of many different hidden
integers M_E = ∏_p (p + 1 − a_p(E)). Computing M_E itself is factoring-equivalent (Kunihiro–Koyama
1998, details to verify). **Open question (oracle reduction, in the sense of checklist A.6):** does
FACTOR reduce in randomized polynomial time to an oracle for (E, m) ↦ sgn([m] on E(ℤ/N))?
No efficient way to compute this sign is known.

### D.2 Presburger signs are eventually periodic

**Proposition [proved, given Woods 2015].** Fix a Presburger formula φ(x, y; N). Let V be the set of
N for which φ defines the graph of a permutation π_N of [0, N). Then sgn(π_N) is an eventually
periodic function on V. Consequently, for every eventually periodic ε: ℕ → {±1}, the sign differs
from ε(N)·μ(N) and from ε(N)·λ(N) on infinitely many N ∈ V, unless V is finite.
*Proof.* The inversion count #{(x, y, u, v): φ(x, u; N), φ(y, v; N), x < y, u > v} is a Presburger
counting function of the single parameter N, hence eventually a quasi-polynomial in N (Woods,
"Presburger arithmetic, rational generating functions, and quasi-polynomials", J. Symb. Logic 2015;
`bare-counts.md` Thm C is the polytope case). On each residue class it is an integer-valued
polynomial, whose parity is periodic, so the sign is eventually periodic. V is Presburger-definable,
so it is eventually periodic, and if infinite it contains an arithmetic progression a + Mt. Write
g = gcd(a, M). By Dirichlet's theorem the progression contains infinitely many g·ℓ and g·ℓ₁ℓ₂ with
primes ℓ, ℓ₁, ℓ₂ ∤ gM, so λ takes both values infinitely often on it, and so does μ when g is
squarefree; when g is not squarefree, μ = 0 there while the sign is ±1. Neither is eventually
periodic on the progression. ∎

**What it means.** This is the mechanism behind the congruence case of the sign dichotomy: a family
defined with addition, order and a fixed modulus can only produce congruence functions of N.
Jacobi symbols (a/N) with a and N both growing escape Presburger through the product a·x, and the
Euclid descent computes them; power maps escape through x·x, and no descent is known. This is a
statement about one-parameter families only. It says nothing about families with a second growing
parameter (C13).

### D.3 Isogeny graphs over ℤ/N: closed

For squarefree N coprime to ℓ and to the relevant discriminants, (ℤ/N)[Y]/(Φ_ℓ(j, Y)) splits by CRT,
so the number of roots of Φ_ℓ(j, Y) mod N is the product of the local root counts. The ℓ-isogeny
graph on ℤ/N (edges where Φ_ℓ(j, j′) ≡ 0) is the tensor product of the local graphs, so its adjacency
matrix is a Kronecker product and closed-walk counts multiply. Traces of Brandt matrices are
Eichler–Selberg class-number sums (the G4 hub), and supersingularity has no meaning over ℤ/N for
composite N. **[proved, elementary]** Every statistic here is either a census count of the G3 type
(information present, no extraction known) or a class-number sum (§6.4). No worker needed.

### D.4 Z/8 targets (G12): framing only

Deciding SEMIPRIME for squarefree N needs 2^ω mod 8, and Gauss-sum phases (Milgram, Brown) are the
cheap Z/8-valued invariants in arithmetic. The obstruction stated in G12, that cheap complete sums
over ℤ/N have local factors of modulus √p rather than sums over {±1 mod p}, is a heuristic, not a
theorem. It is close to R4's statement that a count needs a local term with the same value at every
prime. Not worth a worker on its own.

### D.5 Observation for the growing-shape question (R2)

SYNTHESIS §6.1 notes that in the AKS ring the cofactor survives only as an exponent:
(X + a)^N = (X^p + a)^m in 𝔽_p[X], with m = N/p. Hasse-type objects behave differently. For
H_n(λ) = Σ_k C((n − 1)/2, k)²·λ^k, which for prime n is the Hasse invariant of the Legendre curve
y² = x(x − 1)(x − λ) up to sign, Lucas's theorem gives H_N(λ) ≡ H_p(λ)·H_m(λ) (mod p) (C4). So for
N = pq with p ≠ q, H_N(λ) ≡ H_p(λ)·H_q(λ) (mod N): the cofactor enters as the truncation index of a second
polynomial of the same family, a multiplicative split. This is information, not an algorithm: H_N(λ)
mod N is, up to the sign (−1)^{(N−1)/2}, the coefficient of x^{N−1} in (x(x − 1)(x − λ))^{(N−1)/2},
and the known ways to compute it
(holonomic recurrences with baby-step giant-step) take about N^{1/2} operations, as for factorials
mod N. It is offered as one more structure a growing-shape model should be able to express, not as a
lead.

### D.6 Ranking and next steps

1. **Literature check, then file D.1 next to Question 6.5 of `permutation-sign.md`** (cheap). Check
   Brunyate–Clark (2015) and other Zolotarev-for-groups sources for the lemma, and Kunihiro–Koyama for
   the point-count equivalence. Then state the oracle question for (E, m) ↦ sgn([m] on E(ℤ/N)) beside
   the Dickson question. Neither question is likely to be settled quickly, so this is bookkeeping, not
   a worker task.
2. **Mark S3(b) as run (null on the tested forms).** The composite Mordell congruence (SYNTHESIS §6.4)
   stays the decisive calculation in the class-number hub. If anyone extends C3, the next form is a
   vector-state descent carrying several auxiliary sums and the full partial quotients, as the
   floor-sum recursion does.
3. **No new worker from this lens.** D.2, D.3 and the G11 correction narrow the map; they do not open a
   route.
