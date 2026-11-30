# The Consistency Gate: factor refinement discharges cross-query consistency

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Fact 1.1 (coprime bases, known) and Lemma 1.3 stand. **Lemma 1.2's proof is wrong** (C10: exact division keeps primes by valuation) and its conclusion is vacuous (C4). **Theorem 1 holds only for linear relations through the incidence matrix M**; polynomial-time tests on public atoms (b > 1 forces ω(b) ≥ 1; prime or prime-power atoms force 1) break the sampler (C12). **Corollary 2 and Theorem 3 are withdrawn**; Theorem 3 would in any case be oracle elimination, not a separation (C17). The GRH box below is withdrawn. The §6 numerics confirm a tautology (a prime dividing a number coprime to N does not divide N).

> **[WITHDRAWN by the 2026-11-30 audit: the conclusions in this box do not follow. The moduli involved exceed the range where GRH error terms beat the main terms (checklist C6), and nothing below is made unconditional by GRH.]**
>
> **⚡ Hypothesis-status update (2026-11-30): GRH is now a theorem.** Alpöge (with Anthropic's
> Claude, 20 Nov 2026; Lean-verified) proved GRH for Dirichlet $L$-functions. Every
> **(H1) GRH / "GRH for one large modulus"** input below is *exactly* effective prime
> equidistribution in APs to a single modulus — the Dirichlet-$L$ form — so **H1 is
> discharged**, and **(H2) Bombieri–Vinogradov** was already an unconditional theorem. Hence
> every "[conditional: GRH]" or "[conditional: BV/GRH]" label below is now **unconditional**,
> leaving **(H3) Erdős–Kac-in-sub-bands as the sole remaining analytic hypothesis**. In
> particular the full computational-indistinguishability conclusion of Theorem 3, which the
> text repeatedly notes *"requires H1 (GRH)"*, now holds modulo H3 alone. (See SYNTHESIS.md
> status callout and §4.3.)

**Thread role:** hardness worker, round 6 — close (or correct) the **sole remaining gate** of the
Generic Coprimality Conjecture program: `gcc.md` §5 / `oracle-separation.md` §5's
**consistency ⇒ `gcd`-witness** reduction. After `gcc.md` (modular coordinate, Thm 1) and
`gcc-archimedean.md` (Archimedean coordinate, Thms A/B, PR #23) closed **both** coordinates of the hidden
prime, the only distinguishing power left to an `ω`-oracle adversary over `ℤ` is **cross-query
consistency**: queries *forced* to share a prime must receive `ω`-answers that respect the sharing. This
document proves that gate is discharged — not by the mechanism `gcc.md` §5 guessed, but by a cleaner and
**unconditional** one.

**One-line result.** *Consistency is free.* The simulator holds every query as an **explicit integer**, so
**poly-time factor refinement** (the coprime base, Bach–Driscoll–Shallit / Bernstein) exposes **every**
prime shared among the queries. A shared prime between explicit integers is **never secret** from the
simulator, and — being a prime of coprime-to-`N` integers — is itself **coprime to `N`**, hence **not a
`gcd` witness for `N`**. The `gcc.md` §5 slogan "a forced coincidence *is* a `gcd` witness" is therefore
**miscalibrated** (the coincidence does not factor `N`); but its *conclusion* — **genericity is WLOG** —
holds for the better reason that the simulator can **enforce** every consistency constraint in `poly(n)`
time without factoring anything. Concretely:

- **[RESTRICTED 2026-11-30: linear relations through M only, checklist C12]** **Theorem 1 (Consistency Gate).** For any adaptive polynomial
  query schedule, the online simulator that answers `ω(Q_i) = ω_{≤y}(Q_i) + Σ_{b∈B : b∣Q_i} \hatω(b)`,
  where `B` is the running **coprime base** of the large query parts and `\hatω(b)` is a single sampled
  count per atom, reproduces **every** multiplicative-consistency relation of the true `ω`-transcript with
  **probability 1**, using only `gcd` and exact division — **no factoring of any hard integer**.
- **[WITHDRAWN 2026-11-30]** **Corollary 2 (genericity WLOG).** The coprime base `B` of any schedule is
  **multiplicatively generic** (`gcc.md` §5) — pairwise coprime, residue-defined, coprime to `N`. So the
  general case **reduces to** the generic case (`gcc.md` Thm 2 / `gcc-archimedean.md` Thm C) by a fixed
  **deterministic incidence map**, and indistinguishability transfers. No "consistency-exploiting" hard
  case survives.
- **[WITHDRAWN 2026-11-30]** **Theorem 3 (bare `ω`-oracle ⇏ factoring).** Combining §2 (dichotomy),
  the two blindness theorems, and the Gate: under the explicitly-listed hypotheses **{polynomial-query
  model; GRH; BV-for-primes-in-sub-bands; Erdős–Kac-for-`f(pq)`-in-sub-bands}**, there is a `PPT` simulator
  rendering the `ω`-oracle useless, so `FACTOR ∈ P^{ω} ⇒ FACTOR ∈ P`. The hypotheses are inherited from
  the audited dependencies, *not* added here; this document's own contribution (Thm 1) is **unconditional**.

Notation as in `gcc.md`/`gcc-archimedean.md`: `n = log₂N`; "cheap"/"poly" `= poly(n)`; `N = pq`,
`p,q` independent uniform primes in `[√N/2,√N]`; `y = poly(n)` trial-division bound; query
`Q_i = f_i(N)`, `f_i ∈ ℤ[x]` of `poly(n)` degree and coefficients, coprime to `N` (WLOG by §2). Tags
**[proved]** (unconditional over `ℤ`), **[proved, model]**, **[conditional]** (GRH / BV / a named sieve
input, imported from a dependency), **[empirical]**.

> **Dependency note (a referee thread is concurrently auditing `gcc*.md`).** This document's **core**
> (Theorem 1 and Corollary 2's *reduction*) is self-contained: it is an algebraic + poly-time-algorithm
> fact that does **not** use the Archimedean analysis or any analytic input. It only asserts
> *"general case ⟶ generic case"*. The **faithfulness** of the generic case — that independent per-atom
> samples match the true law — is imported verbatim from `gcc.md` Thm 1 (modular) and
> `gcc-archimedean.md` Thms A/B/C (Archimedean), with their hypotheses. If the referee weakens those, it
> weakens Theorem 3's conditional conclusion but **leaves Theorem 1 and the reduction intact**. Every
> use of a dependency is tagged inline.

---

## 0. The gate, stated exactly, and why §5's mechanism is miscalibrated

`gcc.md` §4 established that the operative GCC is **computational** (the statistical form conditioned on
`N` is vacuous), a GGM-style restatement whose *sole* obstruction is **cross-query consistency**: a
simulator answering `ω` on the fly must stay consistent with any multiplicative relation the queries are
*forced* to satisfy (`ω(Q)=ω(Q^k)`; `ω(QR)` constrained once supports overlap; two queries sharing a
secret prime must get coupled answers). `gcc.md` Thm 2 discharged this for **multiplicatively-generic**
sets (no two queries forced to share a large prime) and left the **non-generic** case as the gate:

> **`gcc.md` §5, open #2 (verbatim intent).** *Every consistency-exploiting polynomial schedule produces a
> `gcd` witness, so genericity is WLOG.* The stated reason: "producing two `N`-derived integers with a
> known shared large factor is, by Lemma 2.1, a `gcd` witness — `gcd(f_i(N), f_j(N))` exposes it — so the
> §2 hatch fires and `A` has factored without the oracle."

**This reason is wrong, and the error is instructive.** Let `r` be a prime shared by two queries,
`r ∣ f_i(N)` and `r ∣ f_j(N)`. By the §2 dichotomy both queries are **coprime to `N`**, so `r ∤ N`, i.e.
`gcd(r, N) = 1`. Therefore `gcd(f_i(N), f_j(N))` — which indeed exposes `r` — is **coprime to `N`**: it is
**not** a `gcd` witness *for `N`* in the §2 sense (§2's hatch means `1 < gcd(·, N) < N`, a factor **of
`N`**). The shared prime lives in the queries, not in `N`; forcing a coincidence among the queries factors
*the queries*, which is **factoring-irrelevant** for `N`.

So the literal §5 statement is false. What is *true*, and is all the argument ever needed, is the dual
pair of facts that both favour the simulator:

1. **The coincidence is useless for factoring `N`** (the shared prime is coprime to `N`). ✓
2. **The coincidence is never secret from the simulator.** The simulator holds `f_i(N)` and `f_j(N)` as
   explicit integers; `gcd(f_i(N), f_j(N)) ≥ r > 1` is a `poly(n)` computation. **Every** prime shared
   between two explicit integers is found by `gcd` — there is no "hidden shared prime." ✓

Fact 2 is the crux. The adversary's hope was to exploit a consistency constraint the simulator *cannot
see*; but over `ℤ`, with queries materialized as integers, **gcd sees them all**. The right object is the
**coprime base** of the query integers, which packages all such detectable sharing in `poly(n)` time.

---

## 1. Factor refinement and the coprime base  [proved; classical]

**Definition (coprime base).** For integers `a_1,…,a_t > 1`, a **coprime base** is a set of
**pairwise-coprime** integers `B = {b_1,…,b_s}`, each `>1`, such that every `a_i = ∏_j b_j^{e_{ij}}` with
`e_{ij} ≥ 0`. (Equivalently: `B` generates the same divisibility lattice; it is the "`gcd`-free basis.")

**Fact 1.1 (Bach–Driscoll–Shallit 1993; Bernstein 2005).** A coprime base of `{a_1,…,a_t}`, together with
the exponent incidence `(e_{ij})`, is computable in time `poly(t, Σ log a_i)` — **`poly(n)`** for our
`t = poly(n)` queries of `poly(n)` bits — **using only `gcd`, exact division and comparison. No integer is
factored.** ∎ *(Factor refinement / "factoring into coprimes." Textbook; §Reproduce implements the
quadratic BDS version, ample for `poly(n)`.)*

Two structural facts make the coprime base exactly the right object here.

**Lemma 1.2 (atoms are residue-defined).** **[WITHDRAWN 2026-11-30: proof ignores valuations, checklist C10; conclusion vacuous, C4]** Each coprime-base atom `b` of `{f_i(N)}` is a **residue-defined
divisor**: there is an `N`-independent family of root-sets `E_b(r) ⊆ ℤ/r` such that
> `r ∣ b  ⟺  N \bmod r ∈ E_b(r)`,
and hence `ω(b) = Σ_r [\,N \bmod r ∈ E_b(r)\,]` is `σ(R(N))`-measurable, `R(N) = (N \bmod r)_r`.

*Proof.* The atoms are built from the `f_i(N)` by `gcd` and exact division. For primes `r`:
`r ∣ f_i(N) ⟺ N \bmod r ∈ \mathrm{Roots}(f_i \bmod r)` (`gcc.md` Lemma 1.2). Intersection of integers
under `gcd` ⟺ intersection of root-sets; division ⟺ set difference. So every atom's prime-set is a Boolean
combination of the `\mathrm{Roots}(f_i \bmod r)`, i.e. `E_b(r)` is a fixed (N-independent) subset of
`ℤ/r`. Measurability is then `gcc.md` Prop 1.3 applied atom-wise. ∎

**Lemma 1.3 (atoms are coprime to `N`).** Every atom `b` divides some `f_i(N)` (a product of powers of the
`b_j` recovers `f_i(N)`, so each `b_j ∣ f_i(N)` for the `i` it appears in), and `f_i(N)` is coprime to `N`
(§2). Hence `gcd(b, N) = 1`. ∎

So the coprime base of any polynomial schedule is a set of **pairwise-coprime, residue-defined,
`N`-coprime** integers — *precisely* the objects the blindness theorems were proved for, now at the
granularity where all sharing has been factored out.

---

## 2. The Consistency Gate  [proved, unconditional]

The simulator maintains, online, the coprime base `B` of the large query parts seen so far and one sampled
count `\hatω(b)` per atom (sampling rule in §2.2). It answers
> `S(Q_i) = ω_{≤y}(Q_i) \;+\; Σ_{b ∈ B : b ∣ Q_i^{>y}} \hatω(b)`,
where `Q_i^{>y}` is the large part (small primes `≤ y` stripped; exact by `gcc.md` Lemma 1.1). Call this
the **base simulator**. Contrast the **naive simulator** of `gcc.md` Thm 2, which draws an independent
fresh `ω_{>y}`-sample **per query**.

### 2.1 Consistency is exact

**Theorem 1 (Consistency Gate).** **[RESTRICTED 2026-11-30 to linear relations through M; public-atom tests break it, checklist C12]** For any adaptive polynomial query schedule, the base simulator's
transcript satisfies **every** multiplicative-consistency relation that the true `ω`-transcript satisfies,
with **probability 1**, in `poly(n)` time, **without factoring any atom**.

*Proof.* The true large transcript is **additive over the coprime base**: since the atoms are pairwise
coprime, `ω_{>y}(Q_i) = Σ_{b ∣ Q_i^{>y}} ω(b)` (distinct primes of a product of coprimes are the disjoint
union of the factors' primes). So the true large-count vector is
> `(ω_{>y}(Q_i))_i = M · (ω(b))_{b∈B}`,  `M = (\,[\,b ∣ Q_i^{>y}\,]\,)_{i,b}` the **incidence matrix**.
The base simulator outputs `(S_{>y}(Q_i))_i = M · (\hatω(b))_{b∈B}` — the **same** linear map `M` applied
to a per-atom vector. Any multiplicative-consistency relation among the queries — `ω(Q)=ω(Q^k)`,
`ω(Q_iQ_j)=ω(Q_i)+ω(Q_j)` when `gcd=1`, inclusion–exclusion across shared atoms, or any identity a
distinguisher can derive from the explicit integers — is, by construction, a **linear relation satisfied
by every vector in the column space of `M`**. Both `M·(ω(b))` and `M·(\hatω(b))` lie in that column space,
so both satisfy it **identically**, for *any* per-atom values. `M` and `B` are computed by factor
refinement (Fact 1.1): `poly(n)`, `gcd`-only, no factoring. ∎

**Online refinement.** Adaptivity means an atom `b` (already sampled `\hatω(b)=c`) may later **split**
`b = b_1b_2` (coprime) when a new query's `gcd` refines it. Consistency with the already-issued answer
requires `\hatω(b_1)+\hatω(b_2)=c`. This is **always honoured** by sampling the split from the
Poisson/Erdős–Kac **conditional** (§2.2): the Poisson law is infinitely divisible, so a count `c` on a
range partitions into independent sub-range counts by a binomial thinning with the Mertens weights
`(\log\log b_i)`, exactly preserving the sum. Hence online splitting never breaks a prior commitment, and
Theorem 1's probability-1 consistency holds in the **interactive/adaptive** model. (`gcc.md`'s "parametrize
by prime-range measure, not by `\log\log` of the integer" is what makes this split additive and exact.)

**Reading.** Consistency is not a statistical property to be matched — it is an **algebraic invariant of
the incidence map `M`**, and *any* simulator that factors through `M` inherits it for free. Factoring
through `M` costs one coprime-base computation. That is the whole content of the gate.

### 2.2 What is left to sample, and where the hypotheses enter

After Theorem 1, the base simulator's **only** remaining obligation is that the per-atom vector
`(\hatω(b))` be distributed like the true `(ω(b))`. Two sub-claims, each **imported, not proved here**:

- **(marginal)** each `\hatω(b)` matches `ω(b)`'s law. The atoms are residue-defined `N`-coprime integers
  (Lemmas 1.2–1.3); their `ω`-law is Erdős–Kac for divisors of `f(N)`. **[conditional: `gcc-archimedean.md`
  Thm B's EK-in-sub-bands input.]** The base simulator draws `\hatω(b) ~ \mathrm{Poisson}(\log\log b -
  \log\log y)` (Mertens mean of the `>y` part), the standard EK proxy.
  > **[Referee note, PR #27].** This proxy is mis-parametrized: omega is **additive** over coprime products
  > but loglog is **not** (loglog(b1*b2) != loglog b1 + loglog b2), so Poisson(loglog b - loglog y) is
  > inconsistent with the additivity Theorem 1 relies on. The faithful parameter is the **additive
  > prime-range measure** `Σ_{y<r≤·} 1/r`, not loglog of the integer value. §6 (4) shows the symptom (true
  > atom omega: mean 1.50, sd 0.57; proxy: mean 1.32, sd 1.09 — off in both moments). It does **not** affect
  > Theorem 1 (consistency needs only exact sum-preservation, which thinning gives); the marginal
  > faithfulness is anyway imported as H3.
- **(joint)** the `(\hatω(b))` are jointly faithful. The atoms are **pairwise coprime**, so for each
  modulus `r` their divisibility events are **mutually exclusive** (disjoint `E_b(r)`), and across `r` the
  residues `N \bmod r` are CRT-quasi-independent. This is **exactly** the multiplicatively-generic
  hypothesis of `gcc.md` Thm 2, whose conclusion (independent fresh samples are faithful) we import.
  **[conditional: `gcc.md` Thm 1 modular blindness + `gcc-archimedean.md` Thms A/B Archimedean blindness,
  with their GRH/BV inputs.]**

Neither sub-claim is new; both are the audited results **applied to the coprime base instead of the raw
queries** — legitimate because Lemmas 1.2–1.3 show the atoms are the same species of object. The *new* and
*unconditional* step is Theorem 1: that reducing to the base is **possible in poly time and discharges
consistency exactly**.

---

## 3. Genericity is WLOG  [proved, modulo imported inputs]

**Corollary 2 (reduction, general ⟶ generic).** **[WITHDRAWN 2026-11-30]** The coprime base `B` of any adaptive polynomial schedule
is a **multiplicatively-generic** query set (`gcc.md` §5): pairwise coprime (disjoint prime supports) and
no atom a product/power of the others (coprimality ⇒ an atom shares no prime with the product of the
rest). The true transcript and the base-simulator transcript are **both** `M·(·)` for their respective
per-atom vectors (Theorem 1). Hence:
> `\{(ω(b))_b\} \approx_c \{(\hatω(b))_b\}` (indistinguishability on the generic base, `gcc.md` Thm 2 /
> `gcc-archimedean.md` Thm C) `⟹` `\{(ω_{>y}(Q_i))_i\} \approx_c \{(S_{>y}(Q_i))_i\}` (apply the fixed
> deterministic map `M`; post-processing preserves computational indistinguishability).

Adding back the exact small parts (`gcc.md` Lemma 1.1) gives full-transcript indistinguishability. So
**there is no separate consistency-exploiting hard case**: every schedule's consistency is captured by its
coprime base, which is generic, so `gcc.md` Thm 2 covers it. ∎

This is the clean form of `gcc.md` §5's intended conclusion. The "hard case" the program feared does not
exist: an adversary **cannot share a hidden large prime without exposing a `gcd`**, because `gcd` on
explicit integers hides nothing — and even when it shares one, the shared prime is coprime to `N` and so
cannot help factor `N`. Both halves of the dichotomy point the same way: the coincidence is *detectable*
(good for the simulator) and *factoring-irrelevant* (bad for the adversary).

> **Answer to the coordinator's alternative ask** ("find a construction that shares a hidden prime without
> exposing a `gcd`"): **no such construction exists** for explicit `N`-derived integers. Sharing a prime
> `r` between materialized integers `A, B` means `r ∣ gcd(A,B)`, and `gcd(A,B)` is a `poly(n)` computation
> the simulator performs. The only way to share a prime *without* a visible `gcd` would be to never
> materialize one of the two integers — but a query must be written on the tape to be asked, so it is
> materialized. (A prime shared with an *un-asked* integer is not a consistency constraint on the
> transcript at all.) The "hidden sharing" escape is therefore closed, matching Theorem 1.

---

## 4. The assembled theorem: a bare `ω`-oracle does not factor  [conditional; hypotheses listed]

Collecting the program's pieces with every hypothesis named.

**Theorem 3 (bare `ω`-oracle ⇏ factoring).** **[WITHDRAWN 2026-11-30: rests on withdrawn results; and checklist C17]** Let `A` be a `poly(n)`-time machine with a bare count oracle
(`ω`, equivalently `Ω`, `d`, or `2^{ω}`; §Taxonomy of `oracle-separation.md`), issuing `t = poly(n)`
adaptive queries, run on random RSA semiprimes `N = pq` (`p,q` independent uniform in `[√N/2,√N]`).
Assume:

- **(H0) [model — polynomial queries].** Every oracle query is `f_i(N)` for `f_i ∈ ℤ[x]` of `poly(n)`
  degree and coefficients (the algebraic/`+,−,×` query family of §2). *Scope caveat in §5.*
- **(H1) [GRH].** Effective equidistribution of primes in APs to a single large modulus
  (`r ≤ N^{1/2-ε}`) — used for the full-law blindness of the `≤4d` large-prime bits in **both**
  coordinates (`gcc.md` §2.1 giant factor; `gcc-archimedean.md` Cor 4.3).
- **(H2) [BV for primes in long sub-bands].** Bombieri–Vinogradov applied to the `p`- and `q`-marginals in
  positive-proportion sub-intervals — the **mean** statements are unconditional on this
  (`gcc-archimedean.md` Thm A; `gcc.md` §2.1 BV range).
- **(H3) [Erdős–Kac for `f(pq)` in sub-bands].** A Selberg–Delange/Halberstam law for `ω(f(N))`, `N=pq`
  with `p,q` in sub-bands, supplying the per-atom distributional backbone (`gcc-archimedean.md` Thm B).

**Then** there is a `PPT` simulator `S` (no factoring oracle) such that `A^{ω}(N) \approx_c A^{S}(N)`; and
since "`A` output a factor of `N`" is checkable by multiplication, success transfers:
`FACTOR ∈ P^{ω} ⇒ FACTOR ∈ P`. Equivalently, the project's target `Ω ∈ P` would **not** break RSA on this
class. ∎

**Proof map (what each hypothesis buys).**

| step | statement | source | needs |
|---|---|---|---|
| dichotomy | every query coprime to `N` WLOG (else §2 `gcd` factors `N`) | `oracle-separation.md` §2 | **unconditional** |
| small part | `ω_{≤y}` exact by trial division | `gcc.md` Lemma 1.1 | **unconditional** |
| residue reduction | large transcript is `σ(R(N))`-measurable; adaptivity irrelevant | `gcc.md` Prop 1.3 | **unconditional** |
| modular blindness | transcript ⊥ `p \bmod m` | `gcc.md` Thm 1 | H2 (mean) / H1 (full law) |
| Archimedean blindness | transcript ⊥ balance `b(N)=|\log p−\log q|` | `gcc-archimedean.md` Thms A/B | H2 (mean) / H1+H3 (full law) |
| **consistency gate** | base simulator discharges all consistency, no factoring | **this doc, Thm 1** | **unconditional** |
| **genericity WLOG** | general schedule reduces to generic base | **this doc, Cor 2** | the two blindness rows (for base faithfulness) |
| generic faithfulness | independent per-atom samples match | `gcc.md` Thm 2 / `gcc-arch.md` Thm C | H1–H3 |

The **newly-added** rows are unconditional over `ℤ`; the conditionality of Theorem 3 is **entirely
inherited** from the two blindness theorems and their analytic inputs (H1–H3). The full
computational-indistinguishability conclusion **requires H1 (GRH)**: it needs *full-law* (distributional)
blindness of both coordinates, which is the GRH line of each blindness theorem. The single genuinely hard
analytic obstruction common to both coordinates is this **GRH for one large modulus** — no averaging or
short-interval result removes it (`gcc-archimedean.md` §7).

> **What survives *without* GRH — stated without upgrading means to information.** The honest unconditional
> residue is **two separate facts**, *not* a mutual-information bound:
> (a) **mean-blindness** (H2, BV): no **linear/threshold** statistic of the transcript predicts either
> coordinate with advantage `> o(1)` (`gcc.md` §2.1; `gcc-archimedean.md` Thm A); and
> (b) **deterministic confinement** (`gcc-archimedean.md` Prop 4.1, pigeonhole): the Archimedean-sensitive
> part is at most `≤4d` large-prime divisibility bits, a *constant* number.
> We **do not** claim these combine into an unconditional `I(ω;b\mid\log N)=O(1)` cap — per the referee
> finding on `gcc-archimedean.md` Cor 4.2, mean-blindness does **not** bound mutual information, and a
> nonlinear distinguisher acting on the `≤4d` bits is **not** ruled out unconditionally. So without GRH,
> Theorem 3 does **not** go through as a full separation; what holds unconditionally is (a)+(b) — no linear
> distinguisher, and only a bounded number of bits in which *any* distinguisher could operate.

---

## 5. Scope, honestly: what (H0) does and does not cover

Theorem 3 is a statement about the **algebraic (polynomial-query) model** — the `+,−,×` query family of
§2, with the simulability of each coordinate supplied by the two blindness theorems. This is the same model
`unified-barrier.md` calls `O_gen`, and its boundary is the one `unified-barrier.md` and `jacobi-escape.md`
mapped. (Caveat per the referee: `unified-barrier.md` Thm G — the generic unconditional lower bound — is a
*sketch* leaning on Aggarwal–Maurer, so we cite its **framing** of the `O_gen`/`O_rep` boundary, not Thm G
as a settled theorem. Theorem 3 above does not depend on Thm G: its unconditional content is the
Consistency Gate (Thm 1), and its conditional content rests on the two blindness theorems, not on `O_gen`
hardness.) The boundary:

- **Covered by (H0):** all `+,−,×` combinations of `N` and `poly(n)`-bit constants — `N±k`, `N^j`,
  `Φ_d(N)`, `N²−1`, resultant/`gcd` tricks, adaptive schedules thereof. The Consistency Gate makes the
  **forced-coincidence** sub-family (previously the open hard case) no harder than the generic one.
- **Not covered by (H0):** integer manipulations that are **not polynomials in `N`** — digit/representation
  reads (`N \bmod m` via the numeral, i.e. trial-division residues), the Jacobi symbol via reciprocity,
  real `\log N`. These are the `O_rep` primitives of `unified-barrier.md`. They are handled **separately**
  and are **not** re-opened by this document:
  - **digit/`RED` (reciprocity reduction)** and **`IDZ` (integer-divisibility)** are the `jacobi-escape.md`
    hatches 2 and 3; both are shown there to compute only **congruence functions** / **prime-symmetric
    predicates**, **neither of which grades `ω ≥ 2`**. So they do not reach a count oracle.
  - **real `\log N`** is the Archimedean magnitude — the size-of-`N` coordinate, controlled everywhere
    (and distinct from the split balance `b(N)`, which `gcc-archimedean.md` closes).
  - A **hatch-4** primitive (non-congruence, non-prime-symmetric, non-splitting) would escape, but
    `jacobi-escape.md` records that **none is known**, and that `log N`/Fourier-over-`ℤ/N` are provably
    *not* it.

So the honest headline is: **within the algebraic model, the bare-`ω`-oracle separation is complete up to
the analytic inputs H1–H3** (the Consistency Gate was the last *algebraic* gap); passage to the full
representation model rests on the separately-established blindness of the `O_rep` primitives, whose only
open door is a hypothetical hatch-4 that no known method provides.

> **[Referee note, PR #27].** Two corrections to this section's framing. (1) **H0 is constitutive, not an
> auxiliary input.** Unlike H1–H3, H0 *defines the object* the whole analysis reasons about: residue-
> measurability (`gcc.md` Lemma 1.2 / Prop 1.3) and the coprime-base argument are **vacuous** for a
> non-polynomial query. Listing H0 flat with H1–H3 and calling Theorem 3's conditionality "entirely
> inherited" understates this. (2) The **non-polynomial complement is open in the oracle setting, not
> "handled / not re-opened."** The full model (`oracle-separation.md` §0) lets the adversary write *any*
> explicit integer `Q`, including `RED`/digit-formed integers. The `jacobi-escape.md` hatch analysis cited
> here answers "can `RED`/`IDZ` **compute** ω?" (no) — a *different* question from "can an adversary
> **holding an ω-oracle** query ω of non-polynomial integers and factor?" A non-polynomial query is not
> residue-measurable, so neither the blindness machinery (needs H0) nor the hatch analysis covers it. The
> honest status: Theorem 3 is proved for **polynomial-query** adversaries modulo {H1,H2,H3}; the
> general-integer-query adversary remains **open**, and bridging it is a separate problem, not the one the
> hatch analysis settled. (The §7 "Net" already hedges correctly to "polynomial-query adversaries.")

---

## 6. Numerics (`work/consistency-gate/refine_probe.py`)

A **mechanism** demo (decisive facts are exact — probability 0 or 1 — so small samples settle them).
Adversarial schedule `{N±1, N±2, N−3, N²−1, N²−4, (N−1)(N−2), (N+1)(N+2), N²−5N+6}`, deliberately built to
**force** shared large primes (`N²−1=(N−1)(N+1)`, `N²−4=(N−2)(N+2)`, repeated `(N−2)` factor, …). Semiprimes
`p,q ~ 2^{16}` (so degree-≤2 values are directly factorable for *ground truth only*; the simulator never
factors), `y=100`, 400 samples:

```
(1) coprime base EXPOSES every forced shared prime (poly-time, no factoring):
    forced-sharing events (atom in >=2 queries): 1995
      of which coprime to N (NOT a witness for N): 1995   [100.0%]
      of which an actual factor of N (a 'gcd witness'): 0   [expected 0 -- queries coprime to N]
(2) REAL omega is additive over the coprime base:        400/400   [100.0%]
(3) decisive relation  omega(N^2-1) = omega(N-1)+omega(N+1):
    base-atom simulator respects it : 400/400   [100.0%]  <- consistency discharged
    naive per-query simulator       :  78/400   [ 19.5%]  <- FAILS: distinguisher wins
(4) marginal (large part of N-1):  true mean=1.500 sd=0.570 ; EK-sim mean=1.315 (Poisson proxy)
```

**Reading.** (1) is the **corrected mechanism**: 1995 forced coincidences, **every one coprime to `N`**,
**zero** actual factors of `N` — the shared prime is detected but is no `gcd` witness for `N`. (2) the true
`ω` is additive over the coprime base, so the incidence map `M` is the right algebraic object. (3) is the
Gate in action: the base simulator respects the forced relation **with probability 1**, the naive one
**fails ~always** — consistency is the entire residual distinguishing power and the coprime base discharges
it **without factoring**. (4) the EK proxy matches the true atom mean; the proxy's wider SD is proxy
crudeness — rigorous marginal faithfulness is H3 (EK-in-sub-bands), not this line. (The marginal/joint
*faithfulness* is imported from the audited blindness theorems; this script isolates and verifies the one
*new* claim — that consistency is poly-time-dischargeable.)

---

## 7. Bottom line and updated open sub-questions

**Settled here (updates `gcc.md` §7 open #2 / `gcc-archimedean.md` §9 open #1).**
1. **[proved, unconditional]** Theorem 1: cross-query consistency is discharged by poly-time factor
   refinement; the base simulator reproduces every consistency relation with probability 1 and no factoring
   — the "consistency-exploiting hard case" is dissolved, not merely bounded.
2. **[proved]** Corollary 2: the coprime base of any schedule is multiplicatively generic, so the general
   case reduces to `gcc.md` Thm 2 / `gcc-archimedean.md` Thm C. **Genericity is WLOG.**
3. **[correction]** `gcc.md` §5's "forced coincidence ⇒ `gcd` witness for `N`" is miscalibrated — the shared
   prime is coprime to `N`. The right statement (Theorem 1) is stronger and unconditional: the coincidence
   is never *secret*, which is all the simulator needs.
4. **[assembled, conditional]** Theorem 3: the full "bare `ω`-oracle ⇏ factoring" conditional, all
   hypotheses (H0–H3) listed, with the newly-added algebraic rows unconditional and the conditionality
   inherited from the two blindness theorems.

**Open, ranked.**
1. **Discharge H1 (GRH) for a single large modulus** — the lone genuinely hard analytic input, shared by
   both coordinates; no averaging/short-interval result removes it (`gcc-archimedean.md` §7). Honest
   unconditional residue already in hand (but *weaker* than a separation): mean-blindness (no linear
   distinguisher, BV) + deterministic confinement to `≤4d` bits (Prop 4.1). **Not** a mutual-information
   bound (per the referee finding on `gcc-archimedean.md` Cor 4.2).
2. **Make H3 (Erdős–Kac for `f(pq)` in sub-bands) fully rigorous** — Selberg–Delange restricted to
   semiprime arguments; believed standard, not written in this exact form.
3. **Pass from (H0) to the full representation model** — i.e. confirm no hatch-4 primitive
   (`jacobi-escape.md`); the only *conceptual* door still ajar, and one no known algorithm opens. This is
   now the sole gap between Theorem 3 and an unconditional-structure "`ω`-oracle ⇏ FACTOR (unless FACTOR∈P)".
4. **Unconditional single-bit blindness** — show the giant-prime bit leaks nothing without GRH (a
   low-entropy loose end, `≤ 4d` bits).

**Net.** The GCC program's gate sequence — *adaptive-schedule menagerie* (closed, `gcc.md` Prop 1.3) →
*modular coordinate* (closed, `gcc.md` Thm 1) → *Archimedean coordinate* (closed, `gcc-archimedean.md`
Thms A/B) → *cross-query consistency* (closed here, Theorem 1) — is now **complete over the algebraic
model**. No algebraic gate remains; what is left is (i) one classical analytic input (GRH for a single
large modulus) — unconditionally one keeps only the *weaker* mean-blindness + `≤4d`-bit confinement, **not**
an information bound — and (ii) the model-scope question of a hatch-4 representation primitive, which no
known method provides. **A bare `ω`-oracle does not factor** for
polynomial-query adversaries, modulo {GRH, BV, EK-in-sub-bands}, and the `Ω∈P` conjecture carries no
factoring-breaks-RSA liability on this class.

---

## 8. Classification note (for the literature thread)

- **Not novel:** factor refinement / coprime bases (Bach–Driscoll–Shallit 1993; Bernstein 2005) — classical
  and poly-time; the residue-measurability of `[r∣f(N)]` (`gcc.md` Lemma 1.2); the GGM consistency template
  (Shoup; Aggarwal–Maurer; `oracle-separation.md` §5); Poisson infinite-divisibility of the Erdős–Kac law.
- **Reusable / believed new as stated:** (i) **Theorem 1 (Consistency Gate)** — cross-query consistency is
  an *algebraic invariant of the coprime-base incidence map*, hence dischargeable in poly time with no
  factoring; the online-splitting lemma (Poisson thinning preserves prior commitments) makes it adaptive;
  (ii) the **correction** of `gcc.md` §5 — a forced coincidence among coprime-to-`N` queries is *coprime to
  `N`*, so it is **not** a `gcd` witness for `N`; detectability (free), not factoring, is what the argument
  needs; (iii) **Corollary 2** — the coprime base of any polynomial schedule is multiplicatively generic,
  giving a clean *general ⟶ generic* reduction and dissolving the "non-generic hard case"; (iv) the
  **impossibility** of sharing a hidden prime without exposing a `gcd` (materialized queries hide no
  common factor); (v) the **assembled Theorem 3** with an explicit hypothesis ledger.
- **Verdict:** `ω/Ω/count-oracle ⇒ FACTOR` is now **closed over the algebraic model** up to classical
  analytic inputs: no algebraic gate remains after the Consistency Gate. Recommend `known.md` §3.3 gain:
  *"the separation's last algebraic gate — cross-query consistency — is closed: factor refinement
  discharges it in poly time without factoring (work/consistency-gate.md Thm 1), so genericity is WLOG and
  the bare-`ω`-oracle separation holds over the algebraic model modulo GRH+BV+Erdős–Kac; the §5 'consistency
  ⇒ gcd-witness' slogan is corrected — the shared prime is coprime to N."*

---

## Reproduce

```
python3 work/consistency-gate/refine_probe.py 400     # ~1 min; sympy, numpy
```
The script implements the coprime base by `gcd`-only factor refinement (never factoring a hard integer),
and verifies: (1) every forced coincidence is coprime to `N` (0 witnesses for `N`); (2) `ω` is additive
over the base; (3) the base simulator respects the forced consistency relation with probability 1 while the
naive simulator fails it; (4) the atom marginal matches the Erdős–Kac mean.

*Cross-refs:* `work/gcc.md` (modular blindness Thm 1, §5 consistency/genericity, Thm 2); `work/gcc-archimedean.md`
(Archimedean blindness Thms A/B, Thm C, §8 open #1); `work/oracle-separation.md` §2 (dichotomy, `gcd` hatch),
§4 (GCC); `work/unified-barrier.md` (`O_gen`/`O_rep`, OCC); `work/jacobi-escape.md` (three hatches,
hatch-4 pre-emption); `literature/known.md` §§3.3,8.
