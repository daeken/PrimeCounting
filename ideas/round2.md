# Round 2 idea list — beyond the CRT wall

**Thread:** idea generator, round 2. **Target:** a `poly(log N)` method for `ω(N)`
(distinct prime factors) or `Ω(N)` (with multiplicity); conjecture is "in P".

**Why a round 2 is needed.** Round 1 closed almost every scalar/character/sampling
route and crystallised **four walls** every naive attack dies on:

- **W1 (CRT collapse).** Any rank / nullity / ideal / idempotent invariant of a
  `ℤ/N`-linear object is *either* identical modulo every prime of `N` (so
  ω-blind) *or* its computation outputs a proper divisor of `N`. Ideals of `ℤ/N`
  are just divisors. (`work/frobenius.md` Uniform-or-split lemma.)
- **W2 (averages, not pointwise).** Dirichlet/Perron/Mellin/circle-method/
  Selberg–Delange give `(1/x)Σ_{n≤x} f(n)`, never `f(N)`. Normal order of ω is
  `log log N`; all the signal is the `O(√log log N)` fluctuation. (`known.md` §5.)
- **W3 (small counts aren't samplable).** Any target `T(N)=N^{o(1)}` (ω ≤ log N,
  `2^ω ≤ d(N)=N^{o(1)}`) cannot be read as a `poly(log N)`-sample average/
  autocorrelation of a cheap bounded `g`: the mean summand is `N^{-1+o(1)}`, so
  Monte-Carlo needs `N^{1-o(1)}` samples; importance sampling needs the heavy
  (=structured=factoring) support. (`fourier-ideas-resolved.md` reusable lemma.)
- **W4 (cheap characters are rank 1).** The ω-dimensional `𝔽₂`-space of quadratic
  characters mod `N` has exactly **one** poly-computable element — the Jacobi
  symbol `(a|N)`, the all-ones functional. Scalar magnitude is pinned at `√N`,
  character-rank at 1. Resolving anything finer = localising at a prime =
  factoring. (`work/reciprocity.md` Thm 1, `work/rank-descent.md` Lemma.)

**The honest structural fact that keeps hope alive** (`triage.md` §3.4): every
oracle *proven* to factor (`φ, σ, λ, ord_N, #E(𝔽_p)`) reveals **multiplicative
structure**; **no** result factors from a bare *count* (`ω, Ω, d, 2^ω`). The
count-vs-witness cliff is real and unexploited. So the escape must come from
**outside `ℤ/N`-arithmetic** (W1), be **pointwise and exact** (W2), carry a
**sparsity/structure prior instead of sampling** (W3), and read a **global
integer invariant rather than a per-prime character** (W4).

Each idea below states its mechanism, says explicitly how it attacks all four
walls (or which one it concedes and why it's still worth a lemma), gives a first
experiment/theorem target, and a promise tag. Ranked §A (best bets) → §C
(framings worth a clean negative lemma). §D lists refinements of round-1 ideas
from a new angle. §E is shared instrumentation.

Assigned elsewhere this round, **not** duplicated here: class-group 2-ranks /
genus theory; real/log-precision arithmetic over `ℤ`; bare-ω-oracle ⇒ factor
separation.

---

## §A — Best bets (tractable *and* genuinely wall-evading)

### A1. Division-free rank over `ℤ/N` — settle the one unrefuted path

**Area:** algebraic complexity / computational linear algebra.
**Refines:** `rank-descent.md` §3 + `frobenius.md`. New angle: attack the *linear-
algebra* question head-on instead of the number theory.

**Mechanism.** Over a field `𝔽_q`, `#irreducible factors of f = n − rank(Frob − I)`
on `𝔽_q[x]/(f)` — a **global** integer (nullity), not a per-prime bit. `rank-
descent.md` reduced the entire surviving rank program to one crisp question:

> Is there a `poly(log N)`-size matrix `M(N)` over `ℤ/N` whose **nullity = ω(N)**,
> whose rank can be computed by a **division-free / fraction-free** method
> (Bareiss, Faddeev–LeVerrier char-poly, Berkowitz) that **never inverts a
> zero-divisor**?

This is the precise fork of **W1**: Gaussian elimination over `ℤ/N` stalls iff it
hits `gcd(pivot,N) ∉ {1,N}` — *and that stall is itself a factor*. Division-free
algorithms (Berkowitz' is even in `NC²`, pure `±,×`) never divide, so they *cannot*
leak a factor — which means **either** they compute a rank that is ω (escape!)
**or** the rank they compute provably *isn't* ω over `ℤ/N`. There is no third option,
so the question is decidable by analysis, not luck.

**Four walls.** W1: a division-free global integer is exactly the object W1's
dichotomy was stated for rank/nullity — but W1 as proved assumes the invariant is
*computed by localisation*; a Berkowitz char-poly is computed by `±,×` only, so
**the dichotomy's hypothesis fails** and it must be re-examined (this is the gap).
W2: linear algebra on an explicit matrix is exact and pointwise. W3: no sampling.
W4: nullity is not a character/QR bit.

**First target (theorem, decisive either way).** Take the companion/Frobenius
matrix of `X ↦ X^N` on `(ℤ/N)[X]/(X^r−1)` (or the Berlekamp matrix `Q−I`). Compute
its characteristic polynomial over `ℤ/N` by Berkowitz (division-free) for many
`(N,r)` with known factorisations; test whether `deg gcd`-free invariants
(nullity = multiplicity of eigenvalue structure) track ω rather than the
order-pattern of `p_i mod r`. Predict from `frobenius.md`: it tracks the
*order-pattern*, giving a clean theorem "division-free nullity over `ℤ/N` of the
AKS-Frobenius matrix = `Σ_p κ_r(p)`, not ω". **If that prediction fails for any
family, it's a breakthrough.** Either outcome is a publishable result and closes
or opens the rank route for good.

**Promise: HIGH** (most decisive; converts "open" into a theorem with modest compute).

---

### A2. A short certificate for `ω(N) ≤ k` with no factors named

**Area:** proof complexity / structural complexity. **Novel framing.**

**Mechanism.** The cliff in `triage.md` §3.4 is *count vs witness*. Reframe it as
**certificate length**:
- `ω(N) ≥ k`: a partial factorisation into `k` coprime nontrivial parts is a short
  NP-witness (verify by multiplication + pairwise gcd). Easy direction.
- `ω(N) ≤ k`: **is there any `poly(log N)` certificate that `N` has at most `k`
  prime factors, verifiable without revealing a prime?** A full factorisation
  certifies it but *names the primes*. The open question: does a *factor-hiding*
  upper-bound certificate exist?

This is exactly the coNP side of factor-counting, and it is **not** the bare-oracle
question (that's about computation; this is about *verifiable proof length* and
*what the proof must reveal*). `SEMIPRIME` ∈ P is open; but `SEMIPRIME ∈ NP ∩ coNP`
with *factor-hiding* certificates is a cleaner, possibly-separable sub-question
with zero-knowledge flavour.

**Four walls.** W1–W4 are all about *computing* ω; this idea sidesteps all four by
asking about *certifying* it — a proof needs no CRT split, no average, no sample,
no character. The content is: *what is the minimum information a proof of
`ω(N)≤k` must leak?*

**First target.** Two concrete sub-questions. (i) Does `ω(N)≤k` have a
**statistical zero-knowledge** proof? (`N` squarefree with ≤k factors — relate to
the SZK-complete statistical-difference problem via the distribution of `a^((N-1)/2)
mod N`.) (ii) Is there an **MA** certificate for `ω(N)=2` (semiprime) that a
`poly(log N)` verifier checks against a random challenge without learning `p,q`?
Model it on the GMR quadratic-residuosity ZK proof. A *positive* answer puts
`SEMIPRIME ∈ MA ∩ coMA` with hiding — strong evidence it sits below factoring; a
*proven* obstruction (any upper-bound certificate reveals a factor) would be the
first real lower-bound tying count to witness.

**Promise: HIGH** (clean, genuinely open, connects count-vs-witness to ZK/SZK — a
large toolbox nobody has pointed at ω).

---

### A3. Compressed sensing of the exponent vector

**Area:** sparse recovery / high-dimensional geometry. **Reframes W4 quantitatively.**

**Mechanism.** Write `N = ∏_p p^{a_p}`. The exponent vector `a = (a_p)` is **sparse**:
only `ω(N)` nonzeros, and `ω ≤ log₂ N`. Compressed sensing recovers a `k`-sparse
vector from `O(k log(n/k))` **incoherent linear measurements** — here `k=ω`,
`n = π(N)`, so `O(ω·log N) = poly(log N)` measurements would suffice *if we had
incoherent cheap ones*. A "measurement" is a cheap linear functional of `a`:
- `log N = Σ_p a_p log p` (one real measurement, weights `log p`);
- `(a|N) ≡ Σ_p a_p·[a is QR mod p] (mod 2)` — Jacobi symbol = **one `𝔽₂`
  measurement**, weights = quadratic characters.

**The exact obstruction, now quantitative.** `rank-descent.md` W4 says: *all* cheap
measurements are **coherent** — they collapse onto the all-ones functional (Jacobi)
plus `N mod small`. CS needs an **incoherent / RIP** measurement family; we have
measurement *multiplicity* 1. So the idea reframes the whole project as:

> **Exhibit `ω·poly(log N)` cheap linear measurements of `(a_p)` with bounded
> coherence (an RIP / incoherence certificate), or prove none exist.**

**Four walls.** W2/W3: CS is the *anti-sampling* paradigm — it exploits the
**sparsity prior** (ω small) that W3 says blocks averaging, turning the smallness
of ω from an obstacle into the structural assumption that makes recovery possible
*in principle*. W4: this is W4 restated as an incoherence budget — valuable because
it imports matched-filter / mutual-coherence / restricted-isometry lower bounds,
which may let us **prove** cheap measurements can't be incoherent (a real W4
theorem) rather than observe rank 1 empirically. W1: measurements like `log p`
weights live over `ℝ`, outside `ℤ/N`.

**First target.** Formalise "cheap linear functional of `a`" (poly(log N)-evaluable,
no factoring) and compute the **mutual coherence** of the full cheap family
(Jacobi over varying moduli, `log N`, `N mod m`). Conjecture from W4: coherence = 1
(all parallel). Proving it = a clean "no incoherent cheap measurement" theorem =
W4 upgraded from character-counting to a measurement-geometry lower bound that
covers *non-character* cheap functionals too.

**Promise: HIGH** (imports a mature toolbox; likely yields a stronger-than-W4
lower bound; small chance an overlooked cheap measurement family is incoherent).

---

### A4. Random self-reduction: is ω worst-case ≡ average-case hard?

**Area:** average-case complexity. **Novel structural lever.**

**Mechanism.** We can sample `M` *together with its factorisation* (pick random
primes). So the **average case with planted factorisation is trivial** — yet random
*semiprimes* (RSA moduli) are believed hard. Resolve the paradox with a
**worst-case-to-average-case reduction** for ω:

Given worst-case `N`: trial-divide primes `≤ B`, record their contribution; let `N'`
be the `B`-rough part. Pick random `s = ∏ (known small/medium primes)` coprime to
`N'` (guaranteed by `B`-roughness), form `M = N'·s`. Then
`ω(N') = ω(M) − ω(s)` **provided** `gcd(N',s)=1`, which roughness ensures. `M` is a
*randomised* instance. If computing ω on *random* `M` of this shape were easy, we'd
solve worst-case `N`.

**Why it matters.** This would show ω is **random-self-reducible**, so
worst-case ω ∈ P `⟺` average-case ω ∈ P over the induced distribution. Combined
with the empirical wall (we can't do random semiprimes), it tells us *where* to
push: either find an average-case algorithm (instant worst-case win) or prove
average-case hardness (which then transfers to worst case). It also sharpens the
hardness side: a worst-case-to-average-case reduction is the standard route to
cryptographic hardness and to **Impagliazzo-style** dichotomies.

**Four walls.** Orthogonal to all four — it's a reduction between instances, not a
computation of ω. Its *value* is routing effort to the (possibly easier)
average case and importing average-case lower-bound machinery.

**First target.** Make the reduction rigorous (handle the distribution of `M`,
ensure the induced distribution is natural/dense, control the blow-up in `log M`).
Then state the dichotomy cleanly and check whether the induced distribution matches
any distribution for which factoring/counting is *known* average-case hard
(e.g. relate to the hardness of factoring random `pq`). Deliverable: a theorem
"ω is randomly self-reducible; worst-case = average-case for ω" + a map of which
average-case assumption it plugs into.

**Promise: MEDIUM-HIGH** (likely provable; reframes the whole difficulty and
imports average-case theory; doesn't itself give an algorithm).

---

## §B — Strong framings (new lenses, real content, outcome uncertain)

### B5. Doubly-efficient interactive proofs: locate ω in the IP hierarchy

**Area:** interactive proofs. **New lens on count-vs-witness.**

**Mechanism.** `2^{ω(N)} = #{x : x² ≡ 1 mod N}` is a **counting** quantity over an
explicit predicate — a `#P`-flavoured object with a natural **sumcheck**. So
`2^ω` (hence ω) has an interactive proof with a `poly(log N)` **verifier** and an
all-powerful prover (it's in `P^{#P} ⊆ IP`). The sharp question (Goldwasser–Kalai–
Rothblum **doubly-efficient** IP): **can the prover be made `poly(log N)`-time?**
A deIP for ω with an efficient prover would essentially place ω in `BPP`-adjacent
territory; its *impossibility* under standard assumptions would be a conditional
lower bound. Either way it pins ω's location precisely.

**Four walls.** The sumcheck is over the Boolean/arithmetic predicate `x²≡1`,
verified by `poly(log N)` random challenges — no CRT split (W1), exact not averaged
(W2), no Monte-Carlo (W3: the prover does the counting, the verifier checks), no
character rank (W4). The verifier never factors. The whole content is: *how
powerful must the prover be?*

**First target.** Write the explicit sumcheck/GKR circuit computing
`#{x<N : x²≡1 mod N}` (arithmetise `x²−1 ≡ 0` over a prime field `> N`). Measure the
honest prover's cost. Then ask: is there a prover shortcut using the group structure
of `(ℤ/N)^×` that is `poly(log N)` *without* knowing the factorisation? That
shortcut, if it exists, is close to the algorithm itself; proving it can't exist
(under e.g. factoring hardness) is a conditional barrier. Connects to A2
(certificates) — deIP ≈ interactive certificate.

**Promise: MEDIUM** (precise placement; the efficient-prover question is the
algorithm in disguise, but the framing surfaces the group-shortcut target cleanly).

### B6. ω as a cohomological / Lefschetz count on `Spec(ℤ/N)`

**Area:** arithmetic geometry. **New angle on `rank-descent`'s "global integer".**

**Mechanism.** `Spec(ℤ/N)` is a **finite discrete scheme with exactly ω(N) closed
points** (one per maximal ideal = prime factor). So `ω(N) = #Spec(ℤ/N) = dim H⁰`
(the number of connected components / rank of the idempotent algebra). The dream:
compute this `h⁰` via a **trace/Lefschetz formula** — `#points = Σ (−1)^i Tr(F | H^i)`
— so that ω appears as an *alternating trace of Frobenius*, a globally computable
number, rather than by exhibiting the idempotents (= factoring, W1).

**Four walls.** W1 is exactly the obstruction (idempotents = divisors), but the
Lefschetz framing asks whether the *count* `h⁰` has a Frobenius-trace expression
that **sums over something cheap** rather than over the points themselves. W2/W3:
a trace formula is exact and finite. W4: a cohomological trace is not a quadratic
character.

**First target / honest check.** `ℤ/N` is not a variety over a finite field, so
Grothendieck–Lefschetz doesn't apply directly; the right object is the étale site
of `Spec ℤ[1/·]` or a **Weil-étale / Arakelov** count of places. Concretely: does
the "number of connected components" of `Spec(ℤ/N)` admit a formula as a trace of
an operator built from `N` without the idempotents? Predict: no (it is the
`h⁰`-collapse = W1), but the deliverable is to identify *precisely* which cohomology/
trace would be needed and show it requires the idempotents — a clean geometric
restatement of W1 that tells future geometric ideas the exact locked door. Small
chance: a motivic/Euler-characteristic identity (`Σ_p 1 = ω`) that factors through
a cheap global degree.

**Promise: MEDIUM** (most likely a sharp geometric restatement of W1; the one-in-
twenty upside is a genuine trace formula for `h⁰`).

### B7. Modular descent × rank: Hecke/theta operators as ω-readers (not their trace)

**Area:** modular forms. **Refines round-1 analytic #8 (descent) × #10 (rank); the
exact bet `reciprocity.md` §7 flagged as non-redundant.**

**Mechanism.** Theta/Hecke objects produce **matrices** (Hecke operators `T_N`,
theta kernels), where ω might live in a **rank/eigenvalue-multiplicity**, escaping
the scalar collapse of `reciprocity.md` Thm 1. The trap to avoid: `Tr T_N` and most
Hecke eigenvalues contain a **divisor-sum term** `Σ_{dd'=N} …` (Eichler–Selberg) =
factoring. New angle: read ω not from the trace but from a **division-free spectral
invariant** — the degree/structure of the characteristic polynomial of `T_N` on a
small space, or the **nilpotency index** of a theta-descent operator — which may not
expose the divisor sum.

**Four walls.** W2: Hecke action on a *finite* explicit basis is exact linear
algebra, not a contour average. W4: eigenvalue multiplicity is a rank, not a
character. W1/W3 are the risk: if every spectral invariant reduces to the
Eichler–Selberg divisor sum, it collapses — the job is to find one that doesn't,
or prove all do.

**First target.** For a fixed small space `S_k(Γ₀(M))`, compute the characteristic
polynomial of `T_N` (division-free) and test whether any coefficient/degree
invariant correlates with `ω(N)` after regressing out the known divisor-sum trace
term. Tie to A1 (both are "division-free spectral invariant, is it ω or a divisor
sum?"). Deliverable: either a Hecke invariant tracking ω (breakthrough) or a lemma
"all poly-computable Hecke spectral data of `T_N` factor through `σ`-type divisor
sums" (closes the modular route).

**Promise: MEDIUM** (the reciprocity-flagged bet; likely a clean negative lemma,
shares machinery with A1 so cheap to run).

---

## §C — Framings worth a clean negative lemma (likely collapse, cite-don't-resink)

### C8. Adelic place-counting: ω = number of nontrivial places

**Area:** p-adic / adelic (and tropical). `ω(N) = #{p : |N|_p ≠ 1}` by the product
formula `∏_v |N|_v = 1`. Escape would be a **global invariant counting ramified
places without naming them** (a conductor exponent sum, an adelic Euler
characteristic). Obstruction (expect W1): every such invariant we can write
(`conductor`, `discriminant`, `rad(N)`) needs the places. **Deliverable:** lemma
that any adelic/height invariant counting places either equals a divisor sum or
needs the valuations = factoring. Sub-hook with teeth: **squarefull detection** —
`ω < Ω` iff some `v_p(N) ≥ 2`; a *place-blind* test for "`N` has a repeated factor"
(the `Ω>ω` wedge) is the minimal open sub-case (ties to C10, D-refinements).
**Promise: LOW-MEDIUM** (clean lemma; squarefull wedge is the live residue).

### C9. Classical Jacobi-circuit analogue for squarefull `N`

**Area:** elliptic curves / low-resource factoring. The 2024 *Jacobi Factoring
Circuit* quantumly factors `N = p²q`-type moduli cheaply by exploiting repeated-
factor structure via Jacobi symbols. **Question:** does the *classical* Jacobi-
symbol / 2-descent data leak the **repeated-factor** structure (hence `Ω−ω`) even
when it can't factor squarefree `N`? I.e. is squarefull/powerful structure
classically more visible than squarefree? **Four walls:** targets W1 at its
weakest point (repeated factors change the local ring `ℤ/p^a`, not just the point
count). **First target:** compare the distribution of `a^{(N−1)/2} mod N` and
higher power-residue symbols on `p·q` vs `p²·q` vs `p³` at matched size; look for a
squarefull-sensitive statistic. **Promise: LOW-MEDIUM** (narrow to `Ω−ω`, but that
*is* the open squarefree sub-problem — a positive even partial result is real).

### C10. Primon-gas observable: count occupied modes via a resolvent trace

**Area:** statistical mechanics analogy. In the primon gas, `|N⟩` is a Fock state
with `Ω(N)` quanta across `ω(N)` occupied modes (primes). Ω = number operator
eigenvalue; ω = support size. **Question:** is there an observable/resolvent
`Tr[(z−H)^{-1}]` whose response at "energy `log N`" reads the number of occupied
modes cheaply? **Obstruction (expect W3/W2):** the partition function `Z(s)=ζ(s)`
and any equilibrium correlator is an *average* (W2); a resolvent pole-count over
modes is a *divisor sum* (W1). **The one non-trivial escape to test:** a
**quench / out-of-equilibrium** observable (spectral form factor of a Hamiltonian
with a `log N` drive) is not an equilibrium average and not obviously a divisor
sum — long shot, but it's the only primon-gas object W2/W3 don't immediately kill.
**Promise: LOW** (mostly a restatement; include for the quench long shot and as
calibration against the physics-minded reader).

---

## §D — Refinements of round-1 ideas, from a new angle

- **D-a (new angle on analytic #5/#8, the reciprocity moonshot):** stop looking for
  a reciprocity that lowers `N` toward its primes; `reciprocity.md` proved the engine
  runs on *residue-dependence* and ω lives in prime-*flat* functions. New angle:
  seek a descent on a **second, auxiliary parameter** whose fixed points encode ω —
  i.e. a two-variable reciprocity `R(a,N)` where the **ω-information is in the length
  of the Euclidean descent on `a`, not in `N`**. Promise LOW but cheap to state.
- **D-b (new angle on the squarefree sub-target, `known.md` §9):** attack the
  **excess `E(N)=Ω(N)−ω(N)`** directly (0 iff squarefree) rather than either count.
  `E` is supported only on repeated primes; a lifting-the-exponent / `p`-adic
  valuation handle on `E` might be easier than ω itself. Ties C8/C9. Promise MEDIUM
  as a *sub-target* (squarefree testing is the recognised open problem).
- **D-c (new angle on Frobenius `frobenius.md`):** fold entirely into **A1** — the
  division-free-rank question is the sharp residue of the Frobenius probe; don't
  re-run the empirical feature search (it was negative), run the Berkowitz
  char-poly analysis instead.

---

## §E — Shared instrumentation (run once, not a bet)

1. **Normal-order harness:** always report `S(N) − log log N` vs true `ω − log log N`;
   no correlation ⇒ `S` captures only the trivial main term (W2 check).
2. **Equal-size benchmark:** compare ω-classes in one narrow `N`-window
   (e.g. `[2^46, 2^46.5)`) so size-of-`N` doesn't leak into bit features and fake a
   signal (`frobenius.md` hygiene note). Standard pair: semiprime `pq` vs 3-prime,
   equal-size primes.
3. **Division-free linear-algebra kit:** a Berkowitz/Bareiss char-poly over `ℤ/N`
   (no inversion) — shared by A1 and B7; build once.
4. **Coherence meter:** mutual-coherence / RIP estimator for a family of cheap
   linear functionals of `(a_p)` — for A3 and as a quantitative W4 check.

---

## Ranked summary

| # | Idea | Area | Promise | What a win gives |
|---|---|---|---|---|
| A1 | Division-free rank over `ℤ/N` (Berkowitz nullity = ω?) | algebraic complexity | **HIGH** | settles the one unrefuted path, either way |
| A2 | Factor-hiding certificate for `ω(N)≤k` | proof complexity / ZK | **HIGH** | count-vs-witness as proof length; SEMIPRIME∈MA? |
| A3 | Compressed sensing of exponent vector | sparse recovery | **HIGH** | W4 upgraded to a measurement-geometry bound |
| A4 | Random self-reduction (worst ≡ average) | average-case | MED-HIGH | reroutes difficulty; imports avg-case theory |
| B5 | Doubly-efficient IP for `2^ω` | interactive proofs | MED | exact placement; surfaces the group shortcut |
| B7 | Hecke/theta rank (not trace) | modular forms | MED | the reciprocity-flagged descent×rank bet |
| B6 | `ω = h⁰(Spec ℤ/N)` Lefschetz count | arithmetic geometry | MED | geometric restatement of W1; trace-formula upside |
| C8 | Adelic place-counting / squarefull wedge | p-adic / tropical | LOW-MED | `Ω−ω` sub-target lemma |
| C9 | Classical Jacobi-circuit for squarefull `N` | elliptic / descent | LOW-MED | repeated-factor visibility (`Ω−ω`) |
| C10 | Primon-gas quench observable | physics analogy | LOW | long-shot non-equilibrium escape |

**Through-line:** every idea either (i) reads a **division-free global integer**
(A1, B6, B7 — the only kind W1 might let through), (ii) changes the **question**
from *compute* to *certify / reduce / place* (A2, A4, B5 — sidestepping W1–W4),
or (iii) imports a **sparsity/structure prior** to beat the sampling wall (A3,
and the squarefull wedge C8/C9/D-b). The four highest-value bets (A1–A4) are all
tractable enough to produce a theorem — positive or a sharpened barrier — within a
single worker thread.
