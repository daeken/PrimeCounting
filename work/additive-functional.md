# Hunting an additive-in-primes functional — the additive fork, and why `log` is the only free one

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). §1 (Cauchy) stands as a reformulation. **Theorem 2 (the additive fork) is withdrawn** (C8: g ≡ 1 is a congruence weight with F = ω; g = 1[p ≡ 1 mod 4] gives F(65) = 2, F(21) = 0 with 65 ≡ 21 mod 4; the LEAK and COLLAPSE questions are information questions). The arithmetic-derivative leak N′ = p + q stands (folklore). **Theorem 3 is correct (with the μ-fix) and is prior art: Coons 2010, Thm 3.4.**

**Round 9, constructive mandate (SYNTHESIS §8, direction 3).** Every closed approach in this
project computed something *multiplicative* across the primes of `N`: pass rates `∏_p dens_p`,
Jacobi/Dirichlet characters, 2-ranks giving `2^ω`, companion-matrix orders giving `lcm`/`∏`. The
one shape never closed is a functional that is **additive** over the primes,

> `F(N) = Σ_{p | N} g(p)`   (or with multiplicity, `Σ_{p^a ‖ N} a·g(p)`),

with weight `g ≈ const`, so `F(N) ≈ c·ω(N)` (or `c·Ω(N)`) — **not** `c^ω`, **not** rank-1. If a
`poly(log N)` algorithm for `ω` exists at all, `semiprime-aks.md §6` and SYNTHESIS §8.3 locate it
here (the elusive hatch 4). This note gives that shape a bounded, ruthless, honest attempt.

**Bottom line (what's new here).** The additive shape gives **no free lunch**: "poly additive
functional `≈ c·ω`" is *equivalent* to `ω ∈ P`, not weaker. More usefully, the additive shape
admits a sharp **four-cell fork** on its weight `g`, and every cell except one is a known wall;
the surviving cell is exactly hatch 4, and I pin a new necessary condition on it. As a lower-bound
complement I settle the round-8 B-i diagnostic: **`ω` and `Ω` are not `k`-regular for any `k`**
(no finite-state transducer computes them) — unconditional for `Ω` via Müllner's theorem,
numerically confirmed for both by a `k`-kernel rank blow-up. Honest scope: this produces **no
algorithm** and the finite-state bound is diagnostic/modest, likely weaker than Green's AC⁰ result
on a different axis. Reproducible: `work/additive-functional/{probe,kernel}.py`.

---

## 1. The homomorphism dichotomy: additivity alone buys nothing

A **completely additive** function `f` (`f(mn) = f(m)+f(n)` for *all* `m,n`) is exactly a group
homomorphism from `(ℚ_{>0}^×, ·)` to `(ℝ, +)`. Since `ℚ_{>0}^×` is the **free abelian group on
the primes**, such an `f` is determined by *arbitrary* values `f(p)` on primes, and
`f(N) = Σ_{p^a ‖ N} a·f(p)`. (`ω` is additive but not completely additive; `Ω` is completely
additive with `Ω(p)=1`. Everything below adapts to `ω` by reading "distinct primes".)

Two of these homomorphisms are the poles of the whole project:

| `f` | weight `f(p)` | what it is | poly-computable from `N`? |
|---|---|---|---|
| `log N` | `log p` | the **continuous** homomorphism `ℝ_{>0} → ℝ` | **yes** — it's the magnitude of `N` |
| `Ω(N)` | `1` (constant) | the **counting** homomorphism `p ↦ 1` | **this is the open question** |

**Lemma 1 (uniqueness of the free one).** The *only* completely additive `f` that is a
**continuous** function of the real value `N` (equivalently, that extends to a continuous
homomorphism `ℝ_{>0} → ℝ`) is `f = c·log` (Cauchy's functional equation). Its prime-weight is
`log p` — **never** constant.

**Corollary (no free lunch).** The target weight `g ≡ 1` is the homomorphism `p ↦ 1`, i.e. `Ω`
itself. It is *wildly discontinuous* in `N` (it jumps between neighbours of every size), so it is
**not** obtainable "for free" the way `log N` is. Therefore:

> "a `poly(log N)`-computable additive functional with weight `≈ const`" **≡** "`Ω ∈ P`" (resp.
> `ω ∈ P`). The additive shape is **not a weaker target** — it is the conjecture restated.

This is the honest correction to the hope that "additive is easier than multiplicative because
`log` is additive and free." `log` is free *because* its weight is `log p`, the one weight whose
additive aggregate collapses to the magnitude of `N` (see §2). Constancy is the opposite extreme.

*Label: §1 is textbook (Cauchy / free-abelian structure of `ℚ_{>0}^×`); the clean statement that
it pins the additive target to `ω∈P` itself is the project's framing.*

---

## 2. The additive fork — a 2×2 on the weight `g`

The leverage is this. Test any candidate weight `g` on the **hard core** — a squarefree semiprime
`N = p·q`, the project's residual difficulty (`prime-counting-framing.md`). There
`F(N) = g(p) + g(q)`, a **symmetric function of the two unknown primes**, and we *already know*
`pq = N`. Two independent binary questions classify `g`:

- **(Leak?)** Does `(N, F(N))` determine `{p, q}`? If yes, computing `F` **factors** `N`.
- **(Collapse?)** Is `g(p)+g(q)` a function of `pq = N` alone (so `F(N)` carries **no** information
  beyond `N`)?

These two bits give four cells. (`probe.py` instantiates each.)

| cell | example weight `g(p)` | `F(pq)=g(p)+g(q)` recovers | verdict |
|---|---|---|---|
| **LEAK** | `1/p`, `p`, any "injective enough" `g` | `p+q` → `{p,q}` by `x²−(p+q)x+N` | computing `F` **= FACTOR** |
| **COLLAPSE-to-N** | `log p` | `log(pq) = log N` | **ω-blind** (= magnitude; `real-arith.md`) |
| **CONGRUENCE** | `g(p)=h(p mod M)`, fixed `M` | a function of `N mod (…)` | **ω-blind** (Dirichlet; `reciprocity.md`) |
| **COLLAPSE-to-ω** | `g ≡ const` | `2c` = `c·ω` | **IS the target — no realization known** |

**The arithmetic derivative is the cleanest LEAK witness** (`probe.py §A`, 12/12 semiprimes):
the arithmetic derivative `N' = N·Σ_{p^a‖N} a/p` has weight `g(p)=1/p`, and for a squarefree
semiprime

> `N' = p + q`  (exactly),

so a `poly` algorithm for `N'` solves `x² − N'x + N = 0` and **factors every semiprime**. Any
additive weight that grows or decays monotonically in `p` (so `{g(p),g(q)}` + the product pins the
pair) is in this cell. *Label: `N'` is a classical object (Ufnarovski–Åhlander 2003); `N'=p+q` for
squarefree semiprimes is immediate and surely folklore — stated here because it crisply kills the
arithmetic-derivative / `1/p`-weight route the mandate named.*

**Theorem 2 (the additive fork).** **[WITHDRAWN 2026-11-30, checklist C8]** *Let `F(N)=Σ_{p|N} g(p)` be `poly(log N)`-computable and
nonconstant across `ω`. On the squarefree-semiprime hard core, exactly one of:*
1. *`g` is a **congruence weight** (`g(p)` a function of `p` modulo a fixed `M`) — then `F` is a
   congruence function of `N`, hence CRT-blind to `ω` (Dirichlet: residues don't separate the
   count from the magnitude);*
2. *`g` makes `F(pq)` **collapse to a function of `pq`** — then `F` carries no information beyond
   `N` itself (the `log` cell, ω-blind);*
3. *`g` makes `(N,F(N))` **determine `{p,q}`** — then `F ⇒ FACTOR`;*
4. *`g ≡ c` (**collapse-to-ω**) — `F = c·ω`, the target, which lies in no realizable primitive
   class below.*

*Proof sketch.* The first three are the three cells above; they are mutually the "congruence /
magnitude / split" primitive classes of the unified barrier (`unified-barrier.md` Thm G:
every oblivious step is CRT-uniform, magnitude, or forms a zero-divisor). Cell 4 is the single
residue where the weight is constant on **all** primes across **all** residue classes: this is a
Dirichlet character-like object that is `+1` on every prime, i.e. the *trivial* character, whose
only additive aggregate is the magnitude — yet we demand it count rather than measure. That
simultaneous requirement (constant on primes ⇒ looks trivial/magnitude, but must still grade the
count) is precisely what no known primitive realizes. ∎(sketch)

**Why `log` is special, in one line.** Its weight `log p` is "maximally collision-prone under
addition": `log p + log q = log(pq)`, so the additive sum *collapses back onto `N`* and returns
zero new bits. That collapse is simultaneously why `log` is free (computable as magnitude) and why
it is useless for `ω` (it's magnitude). The target `g≡const` collapses instead *onto `ω`* — the
one quantity we want — which is exactly why cell 4 is the only hope and exactly why it has no
realization among {magnitude, congruence, split}.

**New necessary condition on hatch 4 (the contribution).** Any `poly` additive-in-primes
functional that actually grades `ω` must have a weight `g` that is **neither** a finite-modulus
congruence weight (cell 1) **nor** collapsing to a function of the product (cell 2) **nor**
pair-determining (cell 3). Equivalently: a hatch-4 primitive, phrased additively, must be a
`poly`-time "constant-on-primes homomorphism read-out" that is **not** the trivial character and
**not** a congruence function — a non-trivial character of the multiplicative structure that is
nevertheless `poly`-samplable without naming a prime. This is the same object `semiprime-aks.md §6`
demands (a constant per-prime density `c∈(0,1)` that is not true residuosity) and `jacobi-escape.md`
calls hatch 4, now derived independently from the additive side. **None is known.**

---

## 3. The "log of a product without the product" angle (the mandate's phrasing)

The multiplicative→additive bridge is `log`: if `M(N)=∏_{p|N} h(p)` were `poly`-computable with
`h ≡ c` constant on primes, then `log M(N) = ω(N)·log c`. So the hope is a `poly` multiplicative
functional **constant on primes** whose log is `ω`. This is circular in every realization:

- **`c^{ω(N)}` directly** (the completely-multiplicative constant-on-primes function) is
  `poly`-computable **iff** `ω∈P`. E.g. `2^{ω(N)}` = number of squarefree divisors = `#{x : x²≡1
  mod N}` (odd `N`) — the `2^ω` wall (`semiprime-aks.md §3`): the *count* is `ω`, reading it needs
  a `2^{−Θ(n)}`-sparse sample or the quadratic-residuosity problem (= factoring). No escape.
- **p-adic logarithm** turns a local product into a local sum, but `log_p` needs `p` — i.e. it
  presupposes the factor. It is cell-3 leakage in disguise.
- **Deformation / `s`-derivative:** `−d/ds log ∏_p(1−p^{−s})⁻¹ = Σ_p (log p)·p^{−s}/(1−p^{−s})`
  is von Mangoldt / the prime zeta — the **analytic average** route. It yields the *average order*
  `Σ_{n≤x} ω(n) ∼ x log log x`, never a pointwise value (round-1 wall: "analytic = averages
  only"). The derivative recovers the `log p` weight (cell 2), not `const`.

So "log of a product without the product" is, in every concrete form, either (a) *having* the
product (circular / `c^ω`), (b) a leak via a chosen prime (p-adic), or (c) analytic averaging. No
fourth mechanism appears. *Consistent with the whole barrier map; nothing new escapes.*

**Entropy-like functionals** (`H = −Σ (a_p log p / log N) log(…)` over the factorization) are
functions *of the factorization data* `{(p,a_p)}`; computing them presupposes the factorization.
They are cell-3/leak and add nothing.

---

## 4. Lower-bound complement: `ω, Ω` are not `k`-regular (round-8 B-i, settled)

SYNTHESIS §8.3 asked to pair the constructive attempt with the cheap finite-state placement of `ω`
— is `ω(N)` computable by a finite automaton / transducer reading the base-`k` digits of `N`? This
is a **different** lower-bound model from the project's Boolean/Walsh-spectrum and Green AC⁰
instruments, and the one framing with no prior in-project work (round-8 B-i).

**Definitions.** A sequence `a(n)` is **`k`-automatic** if a DFA reading the base-`k` digits of `n`
outputs `a(n)` (finite output alphabet). It is **`k`-regular** (Allouche–Shallit 1992, the
unbounded-range generalization) iff the `ℚ`-vector space spanned by its **`k`-kernel**
`K = { n ↦ a(k^e n + r) : e≥0, 0≤r<k^e }` is **finite-dimensional**. `k`-regular ⊇ `k`-automatic;
`k`-regular sequences are `poly`-time (linear-memory) computable from the digits.

The trivial reading (`ω` unbounded ⇒ not `k`-*automatic`) is **vacuous** — unboundedness is
allowed for `k`-regular (the binary digit-sum `s_2` is 2-regular and unbounded). The content is
`k`-**regularity**.

### 4.1 Numerical: `k`-kernel rank blow-up (`kernel.py`)

Exact rank (over `𝔽_P`, `P=2⁶¹−1`) of the matrix of kernel subsequences `a(2^e n + r)` sampled on
`n=0..95`, as levels `e=0..6` are added. For a `k`-regular sequence the rank **stabilizes** at
`dim`; otherwise it climbs.

```
 e  #rows   rank:  s_2 (2-regular control)   omega      Omega
 0    1              1                         1          1
 1    3              2                         3          3
 2    7              2                         6          6
 3   15              2                        10         10
 4   31              2                        18         18
 5   63              2                        34         34
 6  127              2                        66         66
```

The control `s_2` locks at rank **2** (its true kernel dimension). `ω` and `Ω` climb
`1,3,6,10,18,34,66` — roughly doubling per level, no sign of saturation — strong evidence the
kernel is **infinite-dimensional**, i.e. neither is `k`-regular. (This is a diagnostic, not a
proof: a rank that saturated later would be missed; §4.2 makes it unconditional for `Ω`.)

### 4.2 Theoretical: `Ω` is not `k`-regular, unconditionally

**Theorem 3.** **[correct; prior art: Coons 2010, Thm 3.4]** *For every `k≥2`, `Ω` is not `k`-regular; hence no finite-state transducer computes
`Ω(N)` from the base-`k` digits of `N`.*

*Proof.* If `Ω` were `k`-regular then `Ω mod 2` is `k`-automatic (Allouche–Shallit: the reduction
`mod m` of a `k`-regular sequence is `k`-automatic), so `λ(n)=(−1)^{Ω(n)}` (the **Liouville
function**) is `k`-automatic. By **Müllner's theorem** (2018, the Sarnak conjecture for automatic
sequences) every automatic sequence `a` is orthogonal to the Möbius/Liouville function:
`(1/x) Σ_{n≤x} a(n) λ(n) → 0`. Take `a = λ`: then `(1/x) Σ_{n≤x} λ(n)² = 1 ↛ 0` — contradiction.
So `λ` is not automatic, so `Ω` is not `k`-regular. ∎

> **[Referee note, round-8 audit].** Citation precision: Müllner's theorem / Sarnak's conjecture is
> orthogonality of automatic sequences to the **Möbius** function `μ`, **not** Liouville `λ`. The step
> above (`(1/x)Σ a(n)λ(n) → 0`, then `Σλ² = 1`) uses automatic-`⊥`-`λ`, a *different* (also true)
> statement. **Clean fix with the actual `μ`-theorem:** take `a = λ` (automatic by assumption) in Müllner,
> giving `(1/x)Σ λ(n)μ(n) → 0`; but `λμ = 1` on squarefree `n` and `0` otherwise, so `(1/x)Σ λμ → 6/π² ≠ 0`
> — contradiction, using only the Möbius theorem and squarefree density. The conclusion (`Ω` not
> `k`-regular) stands; replace `Σλ² = 1` with `Σλμ → 6/π²`, or cite Liouville-orthogonality explicitly.

**`ω` (same engine, one extra citation).** If `ω` were `k`-regular, `β(n)=(−1)^{ω(n)}` is
`k`-automatic. `β` is multiplicative (`β(p^a)=−1`) and **not eventually periodic**: any arithmetic
progression `a+Tk` with `gcd(a,T)=1` contains both primes (`ω=1`, `β=−1`) and products of two
primes (`ω=2`, `β=+1`) infinitely often (Dirichlet-type), so `β` cannot be periodic on a tail. By
the **classification of automatic multiplicative sequences** (an automatic multiplicative function
must be eventually periodic — Klurman–Kurlberg et al.), `β` is not automatic, so `ω` is not
`k`-regular. *Label: Theorem 3 (`Ω`) is fully clean; the `ω` statement rests on the automatic-
multiplicative classification, and is independently backed by the §4.1 blow-up.*

### 4.3 Honest placement

This is a **lower bound** (finite-state is too weak — as expected), **not** an algorithm, and it
should not be oversold. Automatic sequences are a *very* restricted class (sublinear subword
complexity, zero entropy); "`ω` ∉ `k`-regular" is a weaker statement than Green's AC⁰ correlation
bound on the *circuit* axis, though it is a genuinely **different model** (uniform finite memory
over digits vs. bounded-depth circuits) and so is logically orthogonal rather than subsumed. Its
value matches the SYNTHESIS §8.3 label: a modest, previously-untried **complexity-placement**
instrument, now settled in the expected direction. It does **not** move `ω∈P`.

---

## 5. Verdict for the PI

1. **No free lunch (Theorem 1 / §1).** "Additive functional `≈ c·ω`, `poly`-computable" is
   *equivalent* to `ω∈P`, not a softer target. Additivity by itself buys nothing; the only
   additive function that is free (a continuous function of `N`) is `c·log N`, weight `log p`.
2. **The additive fork (Theorem 2 / §2).** On the semiprime hard core, every weight `g` is a
   congruence weight (ω-blind), collapses to a function of `N` (the `log` cell, ω-blind),
   determines `{p,q}` (factors — the **arithmetic derivative `N'=p+q` is the clean witness**), or
   is constant (`=c·ω`, the target, with **no realization** among magnitude/congruence/split).
   This re-derives hatch 4 from the additive side and sharpens its necessary condition: a
   non-trivial, non-congruence, constant-on-primes character that is `poly`-samplable without
   naming a prime. None known.
3. **"log of a product without the product" (§3)** is, in every concrete form, circular (`c^ω` ⇔
   `ω∈P`, the `2^ω` wall), a p-adic leak, or analytic averaging (`log log x`, not pointwise).
4. **Finite-state (§4):** `Ω` (unconditional) and `ω` (modulo the automatic-multiplicative
   classification) are **not `k`-regular** — no finite-state transducer computes the prime count.
   Diagnostic, modest, orthogonal to Green; settles round-8 B-i.

**Net:** the constructive opening remains a single, now sharply-characterized cell (constant-weight
= hatch 4), and the additive angle supplies a new necessary condition on it but **no realization**.
The honest read is unchanged from SYNTHESIS §8: direction 3 is the only path to the positive
conjecture and is worth keeping alive, but the additive reframing, pressed hard, yields a tighter
*barrier* description rather than an algorithm. The leverage for *provable* progress stays with the
OCC adaptive-schedule gap (direction 1).

---

## 6. Novelty / labels

- **§1 homomorphism dichotomy & "no free lunch":** textbook ingredients (Cauchy, free-abelian
  `ℚ_{>0}^×`); the application pinning the additive target to `ω∈P` is the project's framing. Not
  in the corpus as such.
- **§2 additive fork + arithmetic-derivative leak `N'=p+q`:** the 2×2 is a new in-project framing;
  `N'` and `N'=p+q` (squarefree semiprimes) are classical/folklore, used here as the cell-3
  witness. The sharpened hatch-4 necessary condition (additive form) is new and consistent with
  `semiprime-aks.md §6` and `jacobi-escape.md`.
- **§3:** restatement against known walls (`2^ω`, p-adic, analytic averages); no new escape.
- **§4 finite-state placement:** settles round-8 B-i; Theorem 3 (`Ω` not `k`-regular via Müllner)
  is a clean assembly of cited theorems; the `k`-kernel blow-up (`kernel.py`) is new in-project.

*Reproducible:* `work/additive-functional/probe.py` (fork + arithmetic-derivative),
`work/additive-functional/kernel.py` (`k`-kernel rank curve with `s_2` control).

*See [[unified-barrier]], [[jacobi-escape-three-hatches]], [[bare-counts-result]],
[[prime-counting-framing]]; semiprime-aks.md §6, SYNTHESIS §8.3, ideas/round8-unanchored.md B-i.*
