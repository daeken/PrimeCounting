# Round 3 idea list — new fields, and a new *kind* of invariant

**Thread:** idea generator, round 3. **Target:** a `poly(log N)` method for `ω(N)`
(distinct prime factors) or `Ω(N)` (with multiplicity); conjecture is "in P".

**Why round 3, and what is already closed.** Rounds 1–2 did not just fail to find an
algorithm — they *mapped the failure*. The surviving walls, now proved or boxed:

- **W1 (CRT collapse / uniform-or-split).** Any rank/nullity/ideal invariant computed
  **inside `ℤ/N`** is either identical mod every `p|N` (ω-blind) or its computation
  hits a zero-divisor and outputs a factor. (`frobenius.md` Prop 4; the
  division-free-rank escape of `rank-descent.md` is **resolved negatively**.)
- **W2 (magnitude only).** Any `S(N)=F(log N)` — truncated Dirichlet/Perron/Mellin,
  theta, LLL on `log N` — is a function of the *magnitude*; ω is **not** a function
  of `log N`. (`real-arith.md` §2 barrier 1.) Averages, never pointwise.
- **W3 (counts aren't samplable).** Any `T(N)=N^{o(1)}` target needs `N^{1-o(1)}`
  Monte-Carlo samples; importance sampling needs the structured (=factoring) support.
- **W4 (cheap characters rank 1).** Every **quadratic** character of `(ℤ/N)^×`
  computable without factoring lies in `span{e_p : p|N, p≤T} ∪ {Jacobi}`; after
  smooth-peel, **rank ≤ 1**. Cheap linear measurements of the exponent vector are
  coherence-1 (mod-`m`) or live over `𝔽₂` (syndrome). (`hardness.md` Thm 1;
  `compressed-sensing.md`.)
- **Prime-indexing pincer.** Any rank invariant that leaves `ℤ/N` to dodge W1 lands
  on an operator **indexed by the primes** — the Rédei matrix `(p_i|p_j)`, genus
  characters, Selmer local conditions — which you cannot write a single row of
  without factoring. (`classgroup.md` §3.3: W1 inside, prime-indexing outside, *no
  rank door left open*.)
- **No random self-reduction.** ω lives on the monoid `(ℕ,×)`, which has no group
  action; the unique ω-compatible move (multiply-and-correct) cannot be both
  randomizing and answer-preserving. (`average-case.md` Thm 1.)
- **Counting-oracle separation is OPEN but boxed.** "bare ω/Ω/`2^ω`-oracle ⇒ factor"
  is open, reduced to one distributional statement (GCC), **true in every model where
  proof is currently possible**, and the natural adaptive attacks are empirically
  inert. (`oracle-separation.md`.)

**The honest residue that keeps the conjecture alive** is unchanged: no *bare count*
is known to imply factoring, and the walls are all stated for a *specific invariant
shape* — **magnitude, character, or algebraic rank**. This round pushes into fields
the project has not touched, and its central move is to ask whether there is a
**fourth invariant shape** the walls were never stated for.

> **The organizing idea of round 3 (see §A2).** The project has tried *magnitudes*
> (W2), *characters* (W4), and *algebraic ranks/nullities* (W1-pincer). There is a
> fourth class of integer-valued global invariant it has never used: the
> **topological / index invariant** — winding number, rotation number, spectral
> flow, order-of-vanishing, bound-state count. These are (i) integers, not
> magnitudes (dodge W2 by construction), (ii) not characters (dodge W4), and (iii)
> computed by *continuation / homotopy*, which **never divides or subtracts a ring
> element**, so W1's "elimination stalls at a zero-divisor" mechanism has nothing to
> grip. Whether any such invariant can be *built from `N`* without secretly
> prime-indexing is the one genuinely new question this round opens.

Each idea states mechanism, **which wall it evades and why**, the **cheapest decisive
test**, and a promise tag. §A = best bets, §B = strong framings, §C =
field-completeness / unifying negatives. Ranked within each section.

Not re-proposed (closed or already active): division-free rank over `ℤ/N`;
class-group / genus / Rédei 2-ranks; compressed sensing of the exponent vector;
random self-reduction; doubly-efficient IP; Hecke/theta spectral rank; Lefschetz
`h⁰(Spec ℤ/N)`; adelic place-counting; primon-gas *equilibrium* observables;
factor-hiding ZK certificates; the bare-oracle separation itself.

---

## §A — Best bets (new field, real escape mechanism, cheap decisive test)

### A1. Higher-power reciprocity — does W4's rank-1 ceiling survive beyond the quadratic case?

**Area:** cyclotomic number theory / higher reciprocity laws. **Directly attacks the
scope of a proved theorem.**

**The gap.** `hardness.md` Thm 1 and W4 are proved for **quadratic** characters: the
only cheap one is the Jacobi symbol, rank 1. But the quadratic case is *not the only
cheap character family*. The **`m`-th power residue symbol** `(a/N)_m` is computable
in `poly(log N)` **without factoring `N`**, by higher reciprocity:
- `m=3`: the cubic residue symbol in `ℤ[ζ₃]` (Eisenstein integers, a Euclidean
  domain) is computed by a Jacobi-style gcd reduction using **cubic reciprocity**
  (Eisenstein) — no factorization of `N` needed, exactly as the binary Jacobi
  algorithm needs none.
- `m=4`: quartic residue symbol in `ℤ[i]`; `m=ℓ`: via Kummer/Eisenstein reciprocity
  in `ℤ[ζ_ℓ]`, with primary normalization.

So there are **`poly(log N)` *distinct* cheap character families**, one per modulus
`m`, each invisible to a theorem proved only for `m=2`.

**Mechanism / why it might break W4.** W4 pins quadratic characters to rank 1 because
they factor through `(ℤ/N)^×`'s 2-torsion, where the only cheap functional is
all-ones. For `m>2` the characters live over **`ℤ[ζ_m]/N`**, a ring in which the
rational primes of `N` *split according to their residue mod `m`* (`p≡1 (m)` splits,
`p` inert otherwise). The ω-dimensional target over `ℤ[ζ_m]` is a *different* space,
and the cheap functionals carry mod-`m` splitting data about the primes that the
quadratic symbol throws away. The question W4 never asked:

> Across `m = 2,3,4,5,…,poly(log N)`, do the cheap power-residue characters
> `{(·/N)_m}` jointly span `𝔽`-rank `> 1` over the ω-dimensional per-prime space —
> or do they all collapse, each to "one functional per ring" = congruence data of
> `N`, blind to ω?

**Evades.** W4 (by construction — it's outside the theorem's `m=2` hypothesis); W1
(characters over `ℤ[ζ_m]`, a ring that does **not** decompose along `N`'s *rational*
primes the way `ℤ/N` does — Prop 4's hypothesis fails). W2 (symbols are roots of
unity, not magnitudes).

**Cheapest decisive test.** Implement `(a/N)_m` for `m∈{3,4,5,7}` (Eisenstein/Gaussian
first — code is short and classical). On magnitude-matched ω-classes (semiprime vs
3-prime vs 4-prime, equal-size primes, `log₂N` pinned per `real-arith.md`'s mandatory
size-control), compute the joint rank of the cheap character family and its mutual
coherence (reuse the `compressed-sensing.md` coherence meter). **Predicted** (honest):
each `m` still collapses to one functional (multiplicativity of the symbol in `N`), so
the joint family is congruence data `≈ N mod M`, rank still effectively 1 — in which
case the deliverable is **W4 upgraded from "quadratic, rank 1" to "all power-residue
characters, rank 1"**, a strictly stronger lower bound closing the entire reciprocity
route (not just its quadratic corner). **If any `m` gives joint rank ≥ 2 that tracks
ω**, it is a direct breach of the central wall.

**Promise: HIGH** (cheap, classical, directly tests whether the most-cited wall is an
artifact of the quadratic case; decisive either way — a real theorem or a breach).

---

### A2. ω as a topological / index invariant — the fourth invariant shape

**Area:** index theory / topological dynamics / Iwasawa theory. **The round's
organizing new idea.**

**Mechanism.** Every invariant the project has tried is a magnitude (W2), a character
(W4), or an algebraic rank (W1-pincer). A **topological index** is none of these: it
is an integer read off a *continuous* object by homotopy — and crucially it is
computed by **continuation, which never inverts or subtracts a ring element**, so the
mechanism behind W1 (Gaussian elimination stalls at `gcd(pivot,N)`) has nothing to
act on, and the mechanism behind W2 (`S=F(log N)`) does not apply because an index is
quantized, not a smooth function of magnitude. Three concrete realizations, each in a
field the project hasn't touched, each giving `ω` (or `ω−1`) as an index:

- **(a) Rotation / winding number.** Build an `N`-dependent circle (or interval) map
  `f_N: S¹→S¹` whose **rotation number** or whose winding number of an associated
  section is `ω(N)`. Rotation numbers are the canonical "robust integer, not a
  magnitude" invariant; `real-arith.md` barrier 1 only rules out *smooth functions of
  `log N`*, and a rotation number is a discontinuous (quantized) functional, so it is
  **not** excluded.
- **(b) Order of vanishing of an arithmetic Alexander polynomial** (the arithmetic-
  topology face). In the Mazur–Kapranov–Reznikov dictionary primes are knots and
  `Spec(ℤ/N)` is a `ω(N)`-component link; for a `μ`-component link the Alexander
  polynomial vanishes to order `μ−1` at `t=1`. The arithmetic analog is the
  **Iwasawa polynomial** (char. poly. of the Iwasawa module), and "number of
  components" ↔ an **order of vanishing at `T=0`** — an integer read by multiplicity,
  not magnitude.
- **(c) Bound-state count (Levinson's theorem).** Build an `N`-dependent Schrödinger
  potential whose **number of bound states** is `ω(N)`. Levinson's theorem equates
  the bound-state count with the **scattering phase shift at threshold / π** — again a
  winding/index, read from a phase, not a magnitude.

**Evades.** W2 (quantized integer, not `F(log N)`); W4 (not a character); W1 (computed
by continuation — no division, no zero-divisor to leak a factor). **The one risk** is
the pincer's *other* jaw: does the construction of `f_N` / the potential / the Iwasawa
module secretly require the primes (prime-indexing, like Rédei)? That is exactly the
decisive question, and it is **new** — no round-1/2 wall addresses index invariants.

**Cheapest decisive test.** Rank the three realizations by *constructibility from `N`*
(can you write the object from `N` alone, no prime named?) and attack the most
constructible first. Concretely for (a): take a cheap `N`-family of interval maps
(e.g. the Gauss-map / continued-fraction transfer operator twisted by `N`, or a
Farey/Stern–Brocot map seeded by `N mod` small), compute the rotation number
numerically, and test against `ω(N)` at matched size with the `log₂N` control. The
decisive outcome is binary: **either** an index tracks ω while remaining
constructible-from-`N` (a genuine new door — the first invariant to evade all of
W1/W2/W4), **or** every constructible index telescopes to a magnitude / congruence
(W2/W4 in disguise) **or** needs the primes (pincer) — which would be the project's
**fourth wall**: "index invariants prime-index too," a major structural addition.

**Promise: MEDIUM-HIGH** (the single genuinely new invariant *category*; even the
negative is a fourth wall worth a theorem, and the search space — which `N`-family of
maps is both cheap and ω-reading — is unexplored).

---

### A3. Algebraic proof systems — the SOS/Lasserre degree of "`ω(N) ≤ 2`"

**Area:** proof complexity / semidefinite programming. **Untouched field; sharp tie to
the count-vs-witness cliff.**

**Mechanism.** Encode factorization feasibility as a polynomial system: variables for
the bits of two claimed factors `u,v>1`, constraints `u·v = N` (and `u,v≠1,N`). "`N`
is **not** a semiprime / has `≥3` factors" is a statement about this system's solution
structure. The **sum-of-squares (Lasserre) hierarchy** asks for the least degree `d`
at which an SOS certificate separates the yes/no cases; a degree-`d` SOS certificate is
found (or refuted) by an SDP of size `n^{O(d)}`, so **constant-degree SOS certifying
`ω(N)≤2` would be a `poly(log N)` algorithm**. The dual object — a **pseudo-
expectation** `Ẽ` that satisfies all degree-`d` constraints without a real
factorization — is *exactly* the count-vs-witness cliff made into a concrete
mathematical object: a "pseudo-distribution over factorizations" that fools the
low-degree verifier **while naming no prime**. The project has repeatedly observed
"you can count without a witness"; SOS is the tool that makes "fool the witness at
degree `d`" a provable statement.

**Evades.** W1–W4 all bound *measurements* of `N`; a proof system is not a measurement.
This is the algebraic-proof-complexity cousin of A2's certificate idea from round 2,
but **quantitative** (a degree, runnable now) rather than a class placement.

**Cheapest decisive test.** Set up the degree-2 and degree-4 Lasserre relaxation of
`u·v=N, u,v≥2` at small bit-sizes (16–40 bits, where ground-truth ω is free), on
magnitude-matched semiprime vs 3-almost-prime instances. Measure: (i) does low-degree
SOS *certify* non-semiprimality (separate the classes)? (ii) if not, construct the
degree-4 pseudo-expectation explicitly — a `poly(log N)`-describable `Ẽ` that fools
degree 4 is the first concrete "count without witness at bounded degree" witness and
likely generalizes to an SOS **lower bound** `deg ≥ ω(n)` (the expected, publishable
outcome: factor-counting is SOS-hard, formalizing the cliff). **Predicted:** SOS
degree grows with size (hardness), yielding the first proof-complexity lower bound for
factor counting; the upside is a surprising constant-degree certificate.

**Promise: MEDIUM-HIGH** (runnable immediately, imports the mature SOS lower-bound /
pseudo-calibration toolbox, and turns the project's informal "count ≠ witness" into a
degree bound either way).

---

## §B — Strong framings (new field, real content, outcome likely negative-but-sharp)

### B4. Tropical / min-plus linear algebra — the one arithmetic where W1 *cannot* fire

**Area:** tropical geometry / semiring computation. **Attacks W1's proof mechanism, not
its conclusion.**

**Mechanism.** W1 (and the negative resolution of division-free rank) rests on a fact
about **rings**: row-reduction either inverts a unit or stalls at a zero-divisor whose
`gcd` with `N` is a factor. The **tropical (min-plus) semiring** has *no subtraction
and no division* — "addition" is `min`, "multiplication" is `+`. Tropical rank
(Kapranov rank, tropical determinant = min-weight matching) is a **combinatorial**
quantity computed with no inversion anywhere. So the single lever W1's proof pulls —
"a stalled pivot is a factor" — **has nothing to pull**: there is no pivot, no
inverse, no zero-divisor event. A tropical-rank invariant of an `N`-dependent matrix
therefore sits *outside the hypothesis of W1 entirely*.

**Evades (conditionally).** W1's *proof* (structurally — no ring operation that could
leak a factor). **The real obstruction becomes W2 instead:** to tropicalize you need a
**valuation**, and the only cheap valuations are (i) archimedean `log|·|` → the whole
thing becomes a function of `log N` = W2, or (ii) a *small* prime `v_q`, which sees
nothing about the large `p|N`. The decisive question is whether there is a cheap
**non-archimedean, non-small-prime** tropicalization — e.g. a valuation on a function
field or a Berkovich-analytic structure attached to `N` — under which a tropical
matrix built from `N` has tropical nullity `ω`.

**Cheapest decisive test.** Two parts. (i) **Theory, decisive and cheap:** prove the
dichotomy "any cheap valuation used to tropicalize is archimedean (⇒W2) or supported
on small primes (⇒blind)" — this is a short argument and, if it holds, *cleanly
explains* why tropical can't help while **sharpening W1** into "W1 needs a ring with
subtraction; min-plus removes the mechanism but the valuation requirement reintroduces
W2." (ii) If (i) has a loophole, build the candidate tropical Frobenius matrix and test
its nullity vs ω. **Predicted:** (i) closes it; the value is the sharpened statement of
*exactly which algebraic feature* (subtraction) every W1-style barrier secretly needs.

**Promise: MEDIUM** (likely a sharp negative that improves W1's statement; small but
real chance a function-field/Berkovich tropicalization is both cheap and ω-reading —
genuinely unexamined).

### B5. Root numbers of `N`-attached curves ≡ a cheap Liouville bit; Selmer = Rédei

> **Correction 2026-11-30** ([`rerun-fourier.md`](rerun-fourier.md) F13; [`rerun-merged.md`](rerun-merged.md) §3.1). The prediction that N-attached root numbers telescope to a congruence on N is false. E_N: y² = x³ + x² − N has split multiplicative reduction at every p | N, and its root number carries (−1)^{ω(N)} up to computable factors (empirical, all odd N < 6000). The conclusion below stands: this is the Liouville-type parity problem, and no way to compute the root number without the factors, or with an approximate functional equation shorter than about √rad(N), is known.

**Area:** elliptic curves / `L`-functions. **Unifies the EC field with the Liouville-
parity open problem and the class-group pincer.**

**Mechanism.** The coordinator flagged Selmer ranks and root numbers as cheap global
invariants. Two sharp facts:
- **Root numbers are signs, not magnitudes** (so they dodge W2!), and the global root
  number `w(E)=∏_v w_v` of a curve attached to `N` (e.g. the congruent-number curve
  `E_N: y²=x³−N²x`, or quadratic twists `E^{(N)}`) is a product of local signs over
  the bad primes `p|N`. For the congruent-number family the classical **Birch–
  Stephens** formula gives `w(E_N)` as a function of `N mod 8` — **W4-blind to ω**
  (the Jacobi collapse: `∏_{p|N}(local sign)` telescopes to a congruence on `N`). The
  sharp content: *any* cheap global root number computing a nonconstant function of ω
  would compute `(−1)^{#\{p|N:\text{condition}\}}` — a **cheap Liouville/λ-type parity
  bit**, which is believed as hard as factoring but, note, **also not proven to imply
  factoring** (same gap as the count oracle, `known.md` §6). So the EC-root-number
  route is *precisely* the Liouville-parity open problem wearing an elliptic-curve
  mask: a believed-hard, unproven target, not an opening.
- **2-Selmer ranks are the class-group pincer in disguise.** `dim_{𝔽₂} Sel₂(E)` is
  computed from a matrix of **local conditions = Legendre symbols `(p_i|p_j)`** —
  the *same Rédei/Cassels–Tate matrix* that `classgroup.md` §3.3 showed is
  prime-indexed. Selmer descent and genus theory share the Rédei matrix; the Selmer
  route therefore **inherits the already-proven prime-indexing closure**. (This is a
  dedup the novelty checker should record: "Selmer 2-rank" ≡ "class-group Rédei
  rank," already closed.)

**Evades.** Root numbers dodge W2 (signs); but reduce to W4/congruence or to the
Liouville-parity wall. Selmer dodges W1 (lives outside `ℤ/N`) but dies by prime-
indexing (pincer).

**Cheapest decisive test.** (i) For root numbers: search `N`-attached families
(congruent-number twists, and twists of a fixed conductor-1-ish curve) for *any* whose
root number depends on ω beyond a congruence on `N`; predict none, by the telescoping
argument, which pins the route to "= cheap Liouville." (ii) For Selmer: verify on small
`N` that the `Sel₂` local-conditions matrix equals the Rédei matrix of `classgroup.py`,
confirming the dedup. **Deliverable:** the EC field mapped — root numbers = Liouville-
parity (open, believed hard), Selmer = Rédei (closed) — so no EC door is open that
isn't already a named project-wide door.

**Promise: MEDIUM** (mostly unifying/negative, but it collapses an entire requested
field onto two already-mapped problems, which is exactly a novelty-checker's job; the
root-number ↔ Liouville identification is a genuinely useful new link).

---

## §C — Field-completeness and unifying negatives (cite-don't-resink)

### C6. Functorial count-vs-find: the `2^ω` wall holds for *every* group scheme over `ℤ`

**Area:** scheme theory (unifies units, class group, elliptic curves). The project
keeps rediscovering the same wall in different groups: `(ℤ/N)^×` (round 1,
`2^ω=\#\sqrt1`), `Cl(−4N)` (round 2, ambiguous forms), and now `E(ℤ/N)` (ECM). The
unifying statement:

> **For any finite-type commutative group scheme `G/ℤ`,** `G(ℤ/N)=∏_{p|N}G(ℤ/p^{a})`
> by CRT, so the number of CRT blocks is `ω(N)`, **but** exhibiting a single block =
> producing an element in the kernel of one reduction map = a nontrivial `gcd` with
> `N` = **factoring**. (`G=𝔾_m`: nontrivial `√1`. `G=` class group: ambiguous form =
> SQUFOF. `G=E`: a point of anomalous order = **Lenstra's ECM**.)

So "count the CRT blocks of `G(ℤ/N)`" `=ω` and "exhibit a block" `=` factoring, **for
every `G`** — the `2^ω` count-vs-find cliff is a *functorial* fact, not a feature of
any one group. This explains in one theorem why units, class groups, and elliptic
curves all reproduce the wall, and tells future "try group `G`" ideas the outcome in
advance. **Decisive test:** none needed — it's a one-paragraph proof from CRT +
kernel-of-reduction. **Deliverable:** the functorial lemma for `known.md`, retiring
"try a different group scheme" as a class. **Promise: MEDIUM** (clean unifying theorem;
organizes a third of the project's negatives under one statement).

### C7. Arithmetic topology — the arithmetic linking form *is* the Rédei matrix; higher Milnor is the only gap

**Area:** arithmetic topology (primes as knots). Making the MKR dictionary
computational: the mod-2 **arithmetic linking number** `lk(p,q)=` the Legendre symbol
`(p|q)`, so the pairwise linking matrix of the link `Spec(ℤ/N)` **is exactly the Rédei
matrix** — already closed (prime-indexed, `classgroup.md`). The number of link
components is `ω(N)`; reading it from pairwise linking needs the components = the
primes. **The one unclosed sub-question:** *non-abelian* / higher invariants — triple
**Rédei symbols** `[p,q,r]` (= mod-2 Milnor `μ̄`-invariants / Massey products), or a
hypothetical "arithmetic Jones polynomial" — which detect **global** linking without a
basis of components. Knot *quantum* invariants (Jones, Reshetikhin–Turaev) are
famously *not* additive over components and can see linking a pairwise form misses;
whether an arithmetic analog aggregates component-*count* without naming components is
a long shot but is the knot-theory face of A2's index invariants (a Massey-product
order of vanishing). **Decisive test:** check whether the triple-symbol tensor adds any
`ω`-information beyond the pairwise Rédei rank on small `N` (predict: no — still
prime-indexed). **Deliverable:** "primes as knots" unified with class groups and Selmer
as **one linking-form obstruction**; higher-Milnor flagged as the sole residue.
**Promise: MEDIUM-LOW** (satisfying unification — classgroup + Selmer + knots are the
*same* linking form; higher-Milnor is a genuine but faint long shot).

### C8. Dynamical zeta / iteration mod `N` — Artin–Mazur = divisor sums; Pollard-ρ = count-vs-find

**Area:** arithmetic dynamics. Iterating a cheap map mod `N` reproduces known walls:
the **Artin–Mazur zeta** of `x↦x^k mod N` has periodic-point counts
`\#\{x:x^k=x\}=∏_{p|N}(1+\gcd(k-1,p-1))` = a **divisor/`φ`-type sum** = factoring
(W1); and a **cycle collision** in `x↦x²+c mod N` is **Pollard-ρ** = a `gcd` factor
(count-vs-find). So *equilibrium* dynamics mod `N` adds nothing. **The live residue is
not the zeta but the conjugacy invariant** — the rotation/winding number of the
dynamics, which is **A2(a)**, where it belongs. **Deliverable:** record that
iteration-mod-`N` (AM zeta, functional-graph trace, Pollard-ρ) = W1 + count-vs-find,
and route the one non-collapsing dynamical object (rotation number) to A2.
**Promise: LOW** (calibration; confirms the dynamical field reduces to known walls
except for the index invariant already promoted to §A).

---

## Ranked summary

| # | Idea | New field | Wall it attacks | Promise | What a win gives |
|---|---|---|---|---|---|
| A1 | Higher-power reciprocity (cubic/quartic/ℓ chars) | cyclotomic / higher reciprocity | **W4** (beyond quadratic) | **HIGH** | breach, or W4 upgraded to all power-residue chars |
| A2 | ω as a topological **index** (rotation #, order-of-vanishing, Levinson) | index theory / arith. topology / scattering | **W1+W2+W4** (new shape) | **MED-HIGH** | the first all-wall-evading invariant, or a 4th wall |
| A3 | SOS/Lasserre degree of `ω(N)≤2` | proof complexity / SDP | **count-vs-witness** (quantitative) | **MED-HIGH** | constant-degree cert (=algorithm), or an SOS lower bound |
| B4 | Tropical / min-plus rank (no subtraction ⇒ no W1 leak) | tropical geometry | **W1's mechanism** | **MED** | sharpens W1 to "needs subtraction"; faint Berkovich upside |
| B5 | Root numbers ≡ cheap Liouville; Selmer = Rédei | elliptic curves / `L`-functions | W2(signs)→W4/λ; pincer | **MED** | maps the EC field onto Liouville-parity + Rédei |
| C6 | Functorial count-vs-find over any group scheme `G/ℤ` | scheme theory | **W1** (unification) | **MED** | one theorem retiring "try another group" |
| C7 | Arithmetic linking form = Rédei; higher Milnor gap | arithmetic topology | pincer (unification) | **MED-LOW** | classgroup+Selmer+knots = one obstruction |
| C8 | Dynamical zeta = divisor sums; ρ = count-vs-find | arithmetic dynamics | W1 (calibration) | **LOW** | retires equilibrium dynamics; routes index to A2 |

**Through-line.** Round 2 asked for a **division-free global integer** (closed, W1-
pincer) or a change of **question** (certify/reduce/place). Round 3's wager is a change
of **invariant shape**: the walls are each stated for a magnitude, a character, or an
algebraic rank, and the one class of global integer *none* of them was written for is
the **topological index** (A2), computed by continuation rather than by any ring
operation that could stall on a zero-divisor or collapse to `log N`. A1 attacks the
most-cited wall at its unexamined boundary (the quadratic hypothesis), A3 turns the
count-vs-witness cliff into a provable SOS degree, and B4 isolates the exact algebraic
feature (subtraction) every W1-style barrier secretly requires. The §C ideas are the
honest accounting: three requested fields (elliptic curves via Selmer, arithmetic
topology, dynamics) collapse — cleanly and unifiably — onto walls already on the map,
which is itself a result worth recording. **The four genuinely new questions are A1's
rank-of-higher-characters, A2's constructible-index search, A3's pseudo-expectation at
bounded degree, and B4's cheap non-archimedean valuation — each decidable by a modest
experiment or a short proof.**
