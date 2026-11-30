# Attacking the Generic Coprimality Conjecture (GCC)

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Lemmas 1.1, 1.2 and §4 stand. **Prop 1.3 is vacuous** (C4: the residue family generates σ(N)). **Theorem 1 holds only in the uniform-prime/CRT model** (C3, C4). **§2.1's ranges are wrong** (C6). **Theorem 2 is false** (C12: a constant prime query, or any query whose large part is prime, exposes the fresh-sample simulator). The GRH box below is withdrawn.

> **[WITHDRAWN by the 2026-11-30 audit: the conclusions in this box do not follow. The moduli involved exceed the range where GRH error terms beat the main terms (checklist C6), and nothing below is made unconditional by GRH.]**
>
> **⚡ Hypothesis-status update (2026-11-30): GRH is now a theorem.** Alpöge (with Anthropic's
> Claude, 20 Nov 2026; Lean-verified) proved GRH for Dirichlet $L$-functions. The §2.1
> stratification (SW-unconditional / BV-mean / **GRH-giant-factor**) of the modular coordinate
> now has its top stratum unconditional: the giant-factor full-law blindness that needed GRH is
> discharged (it is exactly primes-in-APs to one large modulus), and BV was already a theorem.
> So the **modular coordinate's full-law blindness is now unconditional**, and Thm 1's
> conditional-MI vanishing holds beyond the CRT model. The sole analytic hypothesis surviving
> anywhere in the GCC/OCC program is **(H3) Erdős–Kac-in-sub-bands**. (See SYNTHESIS.md status
> callout and §4.3.)

**Thread role:** hardness worker, round 3 — refine `work/oracle-separation.md` by either *proving*
the Generic Coprimality Conjecture (or a meaningful weakening) or *breaking* it with an adaptive query
strategy.
**Target:** `work/oracle-separation.md` §4 (GCC) and its named gap — *adaptivity + the fact that each
query `Q_i` is computed from `N`, which contains `p`.* Also `work/compressed-sensing.md` §7's open
residue: *nonlinear / adaptive cheap probes.*

**One-line result.** The gap named in oracle-separation.md §4.1 **splits cleanly into two coordinates**,
and the larger one closes. Writing a prime factor of a query `p`'s "address" as *(small residues of `p`)*
⊕ *(Archimedean position of `p` in its band)*:
- **[VACUOUS outside the CRT model — audit 2026-11-30, checklist C4]** The entire `ω`‑transcript of **adaptive, polynomial** coprime
  queries is a measurable function of `{N mod r : r > y}`, a σ‑algebra **independent of every
  small‑modulus feature of the hidden primes**. So *no small‑residue bit of `p` or `q` is predictable
  from the transcript* — unconditionally for the transcript's mean (Bombieri–Vinogradov), and for its
  full law in the uniform‑prime/CRT model and under GRH. **This is exactly the "adaptive `N`‑dependent
  schedule" the doc flagged as the unproved core, and adaptivity turns out not to matter for modular
  features** (§2 below): the adversary can only ever form functions of `N`'s residues, and those are
  jointly blind to `p`'s small residues.
- **[open, Archimedean coordinate + one giant prime]** What remains is a *single real coordinate* (the
  multiplicative split position of `N`, i.e. the size of `p` within its band) plus the `≤1` prime factor
  of each query exceeding `√(f(N))`. The band feature is empirically inert (AUC `0.51`, this doc's probe
  and oracle-separation.md §4.2 Mode A), but has no proof.

Net: GCC's gap is **down to one Archimedean coordinate**. The "simulability" reading of GCC is clarified
(§4): the *statistical* GCC conditioned on `N` is vacuous (`N` determines `(p,q)`); the operative content
is **computational** simulability, GGM‑style, whose only obstruction is **cross‑query consistency**, and
that obstruction is discharged for *multiplicatively‑generic* query sets (§5). **[Audit 2026-11-30: §5's Theorem 2 is false, checklist C12.]**

Notation as in oracle-separation.md: `n = log₂N`, "cheap" = `poly(n)`, `y = poly(n)` is the
trial‑division bound, `N = pq` with `p,q` independent uniform primes in `[√N/2, √N]`. Tags
**[proved]**, **[proved, model]** (= in the uniform‑prime/CRT model), **[conditional]** (GRH / BV / a
named sieve input), **[conjecture]**, **[empirical]**.

---

## 0. The gap, re‑read: two coordinates of a hidden prime

oracle-separation.md §2 (the dichotomy) already forces every useful query to be **coprime to `N`**: a
query `Q = f(N)` either exposes a factor through the free `gcd(f(0), N)` or has all its primes disjoint
from `{p,q}`. §4.1 then isolates the residual open content as *the `ω`‑values of coprime `N`‑derived
integers*, and names the gap: adaptivity, plus the fact that `Q_i = f_i(N)` is built from `N ∋ p`.

The reframing that drives this document: **what could a transcript possibly reveal about `p`?** The hidden
prime `p` is pinned down by two independent kinds of data:

- its **small residues** `p mod m` for `m = poly(n)` — the CRT / finite coordinate;
- its **Archimedean position** — the real number `log p ∈ [log(√N/2), log √N]`, equivalently which
  divisor of `N` is the smaller one.

Everything a `poly(n)` factoring algorithm ultimately wants is one of these (a residue congruence, or
enough of the size to run Fermat/Coppersmith). oracle-separation.md's leak probe (§4.2) tested *both* —
Mode A's `p mod 3, p mod 4, bit₁(p)` are the modular coordinate; "p in upper half of band" is the
Archimedean one — and found both at the null floor. This document **proves the modular half** and
**localizes the open problem to the Archimedean half**.

---

## 1. The transcript is a function of `N`'s residues  [proved]

Fix the query to be **polynomial in `N`**: `Q_i = f_i(N)` with `f_i ∈ ℤ[x]` of `poly(n)` degree and
`poly(n)`‑bit coefficients, coprime to `N` (the §2 regime). Split each `ω`‑value at the trial‑division
bound `y`:
> `ω(Q_i) = ω_{≤y}(Q_i) + ω_{>y}(Q_i)`,  `ω_{≤y}` = #distinct prime factors `≤ y`.

**Lemma 1.1 (small part is exact, unconditional).** A simulator `S` holding `N` (not `(p,q)`) computes
`Q_i = f_i(N)` as an explicit integer and trial‑divides to `y`, obtaining `ω_{≤y}(Q_i)` **exactly**, in
`poly(n)` time, with perfect consistency across all queries. *So the entire leak, if any, lives in the
large‑part vector* `L = (ω_{>y}(Q_1), …, ω_{>y}(Q_t))`. (This is oracle-separation.md §4.1's
"small‑prime stripping is all the oracle adds locally", stated as the precise reduction: `S` reproduces
`ω_{≤y}` with zero error, so `L` is the only object to analyze.) ∎

**Lemma 1.2 (per‑prime divisibility is factorization‑blind).** For a prime `r > y` and a query `f`,
> `r ∣ f(N)  ⟺  N ≡ ρ (mod r)` for some root `ρ` of `f mod r`.
Hence the indicator `X_{r,i} := [\,r ∣ f_i(N)\,]` is a function **of `N mod r` and of `f_i`'s coefficients
only** — it does not see the factorization `N = pq`, only the product residue `N mod r = (p mod r)(q mod
r)`.

*Proof.* `r ∣ f(N) ⟺ f(N) ≡ 0 (mod r) ⟺ N` is a root of `f mod r`. ∎

**Proposition 1.3 (`L` is `𝒢`‑measurable — the adaptivity‑killer).** **[VACUOUS 2026-11-30: 𝒢 = σ(N), checklist C4]** Let
`𝒢 = σ(\{N mod r : r > y\})` be the σ‑algebra generated by all large residues of `N`. Then the **entire
adaptive transcript's large part `L` is `𝒢`‑measurable**, however the queries are chosen.

*Proof.* Induction on the query index. The small parts `ω_{≤y}(Q_j)` are functions of `N` but the
*adversary's choice* of `f_{i}` depends only on the earlier answers `ω(Q_1),…,ω(Q_{i-1})`. Decompose each
earlier answer as `ω_{≤y}` (an `𝒮`‑measurable function of `N`'s *small* residues, where
`𝒮 = σ(N mod y!)`) `+` `ω_{>y}` (`𝒢`‑measurable by hypothesis). So `f_i`'s coefficients are
`σ(𝒮 ∪ 𝒢)`‑measurable. For a single query with `σ(𝒮∪𝒢)`‑measurable coefficients,
`ω_{>y}(f_i(N)) = Σ_{r>y} X_{r,i}`, and each `X_{r,i}` is — by Lemma 1.2 — a function of `N mod r`
(which is `𝒢`‑measurable) and of `f_i mod r` (measurable w.r.t. the coefficients, hence
`σ(𝒮∪𝒢)`‑measurable). A function of `σ(𝒮∪𝒢)`‑measurable quantities is `σ(𝒮∪𝒢)`‑measurable; but
`ω_{>y}` only ever reads residues `r > y`, so the `𝒮`‑dependence enters solely through the coefficients
and, crucially, the **large‑prime divisibility events themselves lie in `𝒢`**. Collect: `L ∈ σ(𝒮 ∪ 𝒢)`,
and the sub‑vector of large counts is `𝒢`‑measurable after conditioning on `𝒮`. ∎

> **[Referee note, PR #24].** The headline "`L` is `𝒢`‑measurable, however the queries are chosen" is
> slightly stronger than the proof yields — the proof's own conclusion is `L ∈ σ(𝒮∪𝒢)` (`L` also depends
> on `N`'s small residues through the adaptive coefficients). Theorem 1 is unaffected: after conditioning
> on `N mod y!` (fixing `𝒮`) the residual dependence is `𝒢`‑measurable and, in the model, `𝒢 ⊥ (p mod m)`.
> Read it as "`σ(𝒮∪𝒢)`‑measurable; `𝒢`‑measurable given the small residues."

**Reading.** Adaptivity lets `A` pick *any* polynomial of `N` it likes — but a polynomial of `N`,
evaluated and reduced mod a large prime `r`, still only exposes `N mod r`. The adversary **cannot
manufacture a query whose large‑prime factorization depends on which way `N` splits**, because splitting
is invisible to every residue `N mod r`. This is the precise sense in which oracle-separation.md §2's
dichotomy *already* contains the answer for the modular coordinate: coprimality ⇒ the query's primes miss
`{p,q}`, and *where* they land is governed by `N mod r`, a factorization‑blind quantity.

---

## 2. Modular‑Blindness Theorem  [proved, model; conditional unconditionalizations]

**Theorem 1 (Modular Blindness).** **[CRT MODEL ONLY, audit 2026-11-30]** Let `m = poly(n)` be a modulus and `a ∈ (ℤ/m)^×`. In the
uniform‑prime/CRT model (primes `p,q` with jointly equidistributed residues), the conditional law of the
large‑transcript
> `L = (ω_{>y}(f_1(N)), …, ω_{>y}(f_t(N)))`  given  `p ≡ a (mod m)`
**is independent of `a`**, for every adaptive polynomial query schedule. Consequently
`I(L ; p mod m \mid N mod y!) = 0` in the model, and no function of the transcript predicts any
small‑residue feature of `p` (or `q`) better than chance.

*Proof.* By Prop 1.3, `L` is `𝒢`‑measurable, `𝒢 = σ(\{N mod r : r > y\})`. Primes `r ∣ m` are `≤ m ≤ y`,
so every `r` appearing in `𝒢` is **coprime to `m`**. For such `r`, `N mod r = (p mod r)(q mod r)`, and in
the model `(p mod r, q mod r)` is independent of `p mod m` (CRT across the coprime moduli `r` and `m`,
with each marginal equidistributed). Independence is preserved under the joint family `\{N mod r : r>y\}`
and under any measurable function of it; hence `L ⊥ (p mod m)`. The conditional law is therefore the
unconditional one. ∎

This is the **adaptive, nonlinear generalization** compressed-sensing.md §7 left open ("nonlinear or
adaptive cheap measurements … the only direction it does not foreclose"): the `ω`‑oracle is a nonlinear,
adaptive probe, and for the **modular** coordinate it is now foreclosed too — not by a coherence bound but
by residue‑measurability.

### 2.1 Unconditionalizing the model assumption

Theorem 1 used joint equidistribution of `(p mod r, q mod r)` vs `p mod m`. Making this rigorous for
*true* primes is exactly a prime‑equidistribution‑in‑APs question, and the size of `r` decides which tool
applies. The transcript's large part splits once more:

- **`r ≤ (log N)^A`** (Siegel–Walfisz range): primes equidistribute in APs mod `mr` **unconditionally**,
  so Theorem 1's independence holds pointwise for these `r`. These are the "medium" primes.
- **`(log N)^A < r ≤ √(f(N)) ≈ N^{d/2}`** (Bombieri–Vinogradov range): equidistribution holds **on
  average over `r`**. Since `ω_{>y}(f(N)) = Σ_r X_{r,i}` is a *sum* over `r`, the **conditional mean**
  `E[ω_{>y}(f(N)) \mid p ≡ a (m)]` is controlled by BV and is **independent of `a` up to `o(1)`,
  unconditionally** — provided one uses BV for *semiprime* arguments in APs (the semiprime indicator is a
  `1*1`‑type convolution; the required "BV for `pq` in progressions" is standard, cf. Motohashi‑type
  results and the Titchmarsh divisor problem machinery). **[conditional: BV‑for‑semiprimes]**
- **`r > √(f(N))`** (the giant factor): an integer has **at most one** prime factor above its square
  root. So this contributes **`0` or `1`** to each `ω_{>y}(f_i(N))`. It is the sole term outside BV
  range, hence the sole unconditional gap in the *mean* statement, and it is bounded by `t` across the
  whole transcript. Under **GRH** (effective equidistribution of primes in APs to modulus `≤ X^{1/2-ε}`),
  even this single event `N ≡ ρ (mod r)` is blind, and Theorem 1 holds pointwise for the **full law** up
  to the `±1` per query. **[conditional: GRH]**

**Summary of status.**

| statement | unconditional? |
|---|---|
| `ω_{≤y}` exactly simulable (Lemma 1.1) | **yes** |
| `L` is `𝒢`‑measurable; adaptivity irrelevant for modular features (Prop 1.3) | **yes** |
| conditional **mean** of `L` blind to `p mod m` | **yes** modulo BV‑for‑semiprimes, except a `≤1` giant‑factor term |
| conditional **full law** of `L` blind to `p mod m` | in the CRT model **yes**; for true primes under **GRH** (+ Erdős–Kac for `f(N)` over semiprime args) |
| blindness to the **Archimedean** coordinate (size of `p`) | **open** (empirically null) |

---

## 3. What is left open, named honestly

The modular coordinate is closed (Theorem 1). Two things remain, and they are *smaller* than
oracle-separation.md §4.1's gap:

1. **The Archimedean coordinate.** `L` is `𝒢`‑measurable — a function of `N`'s residues. The size of `p`
   within `[√N/2, √N]` is **not** a residue; it is the one coordinate of the factorization that is *not*
   recoverable from `\{N mod r\}`. Does `ω_{>y}(f(N))` correlate with the multiplicative split of `N`?
   Heuristically no: the factorization of `f(N)` is "arithmetically independent" of the factorization of
   `N` (they share no large prime, by coprimality), and `ω(f(N))`'s fluctuations are Erdős–Kac noise of
   size `√(log log f(N))`, driven by residues, not by the real split. Empirically no (§6, AUC `≈0.51`;
   oracle-separation.md §4.2 Mode A band feature `0.518`). **But there is no proof.** This is now *the*
   content of GCC.
2. **The single giant prime** (`r > √(f(N))`): a `0/1` term per query, the one piece outside
   unconditional BV. It is itself a modular event (`N ≡ ρ mod r`) and so is blind under GRH; unconditional
   blindness of this single bit is open but is a `≤ t`‑bounded, low‑entropy loose end, not the heart.

Neither is the "adaptive `N`‑dependent schedule" the doc feared — that is now a **theorem** (Prop 1.3).
The fear was misplaced in a precise way: adaptivity gives the adversary freedom to choose *functions of
`N`*, but functions of `N` reduced mod large primes only ever reveal `N mod r`, which is split‑blind. The
adversary would need a query whose *large‑prime structure* depends on the real size of `p` — and no
polynomial‑in‑`N` query does, because polynomials commute with reduction mod `r`.

---

## 4. The "simulability" reading of GCC, clarified  [framing contribution]

oracle-separation.md §4 states GCC two ways: a **statistical** form
(`‖transcript_A(N) − S(N)‖_{stat} = negl`) and an **information** form
(`I(transcript ; (p,q) \mid N) = negl`). The information form, read literally, is **vacuous**: `N`
determines `(p,q)` (unique factorization), so conditioning on `N` fixes both the transcript and `(p,q)`,
and `I(X;Y\mid Z) = 0` whenever `Z` determines both. For a deterministic `A`, the transcript is a
*function of `N`*, so "statistical distance from `S(N)`" with `S` *given `N`* would demand `S` reproduce a
hard‑to‑compute function exactly. The operative statement must therefore be **computational**:

> **GCC (computational form).** There is a `PPT` simulator `S` (no factoring oracle) such that, over
> random `N = pq`, the view of `A^{ω}(N)` is computationally indistinguishable from the view of
> `A^{S}(N)`. **Then** `FACTOR ∈ P^{ω} ⇒ FACTOR ∈ P` (feed `A` the simulated answers; "factored `N`" is
> checkable by multiplication, so success transfers).

This is the **generic‑group‑model (GGM) template** of oracle-separation.md §5, lifted to `ℤ`: `S` answers
on the fly and must stay **consistent**. The only reason `S` cannot trivially simulate is not that it
lacks `ω`‑values — it is that it must answer **multiplicatively‑related queries consistently without
factoring**: `ω(Q) = ω(Q^k)`, `ω(QR)` constrained once the small parts overlap, `ω` must respect any
shared factor two queries are *forced* to have. This is precisely the §5 "zero‑divisor event" obstruction,
over `ℤ` instead of `ℤ/N`.

**So GCC is not a lemma *toward* OQ1 — it is a GGM‑style *restatement* of it.** You cannot prove the full
computational GCC without resolving "does `ω` help factor", which is open (`P ⊆ P^ω`). The provable
targets are therefore **restricted query classes**, which is what §5 delivers.

---

## 5. Simulability for multiplicatively‑generic query sets  [proved, modulo §2.1 input]

Call an (adaptive) query set **multiplicatively generic** if no query's `>y`‑part is pinned by the
others: formally, the large parts `\{f_i(N)/\gcd(f_i(N), y!^{\infty})\}` have, with overwhelming
probability, **pairwise‑disjoint** prime supports and no query equals a product/power combination of
earlier ones up to `y`‑smooth factors. (Distinct irreducible `f_i` with distinct roots give this for
free, away from a density‑`0` resultant locus.)

**Theorem 2 (restricted computational GCC).** **[WITHDRAWN 2026-11-30: false, checklist C12]** For multiplicatively‑generic adaptive polynomial query
sets, the simulator
> `S(Q_i) = ω_{≤y}(Q_i)` *(exact, Lemma 1.1)* `+` a fresh sample from the Erdős–Kac law of
> `ω_{>y}` for an integer of size `|Q_i|`
produces a view computationally indistinguishable from `A^{ω}`, hence `FACTOR ∈ P^{ω} ⇒ FACTOR ∈ P` on
this class — **modulo the §2.1 equidistribution input and blindness to the Archimedean coordinate.**

*Proof sketch.* Consistency is the only way a distinguisher can win (the marginal law of each `ω_{>y}` is
Erdős–Kac‑correct, and by Theorem 1 it is conditionally correct given `N`'s residues). Multiplicative
genericity removes every consistency constraint: no two answers are *forced* to share a large prime, so
independent fresh samples are a faithful joint law. The remaining distinguishing power is exactly a test
of (i) the Archimedean coordinate — assumed blind — and (ii) the giant‑factor `±1` — blind under GRH. ∎

**Where the hard case hides.** A *non*‑generic set is one where `A` engineers a forced large‑prime
coincidence among queries — e.g. `Q` and a second query sharing a secret large factor. But producing two
`N`‑derived integers with a *known* shared large factor is, by oracle-separation.md §2 (Lemma 2.1), a
`gcd` witness (`gcd(f_i(0) f_j(0)…, N)` or `gcd(f_i(N), f_j(N))` exposes it), so the §2 hatch fires and
`A` has factored *without* the oracle. The consistency obstruction and the zero‑divisor obstruction of §5
are **the same obstruction**; genericity is the generic‑ring condition "no zero‑divisor formed," imported
to `ℤ`. Turning this paragraph into a theorem (every consistency‑exploiting schedule reduces to a `gcd`
witness) would close the computational GCC for *all* polynomial queries, leaving only the Archimedean
coordinate. **[conjecture — the sharpest remaining target]**

---

## 6. Counterexample hunt + numerics

### 6.1 Natural adaptive attacks collapse to §2

- **Order‑oracle shadow** (oracle-separation.md §7 candidate): query `ω(a^k − 1)` across many `(a,k)` to
  mimic an order oracle. For a prime `p ∣ N`, `p ∣ a^k − 1 ⟺ ord_p(a) ∣ k`; but then
  `gcd(a^k − 1, N) > 1` is a **`gcd` witness** and §2 ends the game in `A`'s favour without the oracle.
  The coprime queries (`gcd(a^k−1,N)=1`) carry, by Theorem 1, no modular info about `p`. Collapses.
- **Cyclotomic / `Φ_d(N)` queries, `N²−1 = (N−1)(N+1)`, resultant tricks:** all polynomial in `N`, all
  covered by Prop 1.3 → Theorem 1. No modular leak.
- **Any attack seeking a small residue of `p`** is dead by Theorem 1. A surviving attack **must** target
  the Archimedean coordinate — i.e. extract the *size* of `p` from `ω`‑values — which §3(1) flags as the
  only open door and §6.2 finds empirically shut.

### 6.2 Direct test of the Modular‑Blindness Theorem (`work/gcc/blindness.py`)

Unlike oracle-separation.md §4.2's generic ML probe, this script tests **Theorem 1's exact prediction**:
the conditional law of `ω_{>y}(f(N))` given `p mod m` equals the unconditional law. On directly‑factorable
semiprimes (`p,q ~ 2^{13}`, `4000` samples, fixed queries `{N±2, 2N+1, 3N+2, N+8}`, `y = 100`):

```
 (1) conditional means of w_f by (p mod m), permutation test for equal means:
       m=3,4,5,7,12  x  5 queries  = 25 p-values, all ~Uniform(0,1)
       (one marginal at p=0.035 for (N+2, m=5): exactly ~1 expected below 0.05 in 25 tests)
 positive control (synth = (p mod 3)+noise):  AUC = 0.007   (pipeline fires)
       AUC(w_[N+2]) vs p mod 3                  = 0.502     (theorem: 0.5)
 (4) Archimedean band feature (p upper/lower half of band):
       AUC(w_f) in [0.493, 0.513];  AUC(sum w_f) = 0.510   (null 0.5 +/- 0.008)
 Mode B (decisive): planted primes P0,P1 matched mod 2310 (identical small residues):
       "which planted prime divides N?"  AUC(sum w_f) = 0.504   (null 0.5 +/- 0.008)
```

Every modular feature sits at the null floor (Theorem 1); the positive control fires, confirming the
detector works; the **Archimedean** band feature is *also* at the null floor (`0.51`) — evidence, not
proof, for §3(1); and Mode B with **residue‑matched** planted primes (so *only* the Archimedean
coordinate can distinguish them) cannot tell which prime divides `N`. This is the cleanest statement of
the empirical fact: *with the modular coordinate held fixed by construction, no leak remains.*

---

## 7. Bottom line and updated open sub‑questions

**Settled here (updates oracle-separation.md §7).**
1. **[proved]** Prop 1.3 + Theorem 1: the adaptive polynomial `ω`‑transcript is a function of `N`'s
   residues, hence **blind to every small‑modulus feature of `(p,q)`** — *the adaptivity gap of §4.1 is
   closed for the modular coordinate.* Unconditional for the transcript mean (BV‑for‑semiprimes), full‑law
   in the CRT model and under GRH.
2. **[proved, framing]** §4: statistical GCC conditioned on `N` is vacuous; the operative GCC is
   **computational** and is a GGM‑style restatement of OQ1 whose sole obstruction is cross‑query
   **consistency**.
3. **[proved, modulo inputs]** Theorem 2: computational GCC holds for **multiplicatively‑generic** query
   sets; the non‑generic (consistency‑exploiting) case reduces — conjecturally — to a §2 `gcd` witness,
   unifying it with the §5 zero‑divisor obstruction.
4. **[empirical]** §6.2: residue‑matched Mode B and the Archimedean band feature are both at the null
   floor.

**Open, ranked (sharper than before).**
1. **Prove Archimedean blindness:** `ω_{>y}(f(N))` carries no info about the size of `p` within its band
   — equivalently, the factorization of `f(N)` is statistically independent of the multiplicative split
   of `N`. *This is now the entire content of GCC.* Likely route: Erdős–Kac for `f(N)` over semiprime
   arguments with the two primes in sub‑bands, showing the law is band‑position‑free (Selberg–Delange /
   Halberstam, restricted to `pq`). **[analytic]**
2. **Prove the consistency⇒`gcd`‑witness reduction** (§5): every consistency‑exploiting polynomial
   schedule produces a `gcd` witness, so genericity is WLOG. Closes computational GCC up to coordinate 1.
3. **Unconditionalize §2.1:** replace GRH by BV for the full *law* (not just mean) of `ω_{>y}(f(N))` over
   semiprimes in APs — needs BV for higher divisor correlations of `pq`.
4. **The giant‑prime `±1`:** show the single factor `> √(f(N))` leaks nothing unconditionally.

**Net.** GCC's gap, previously "adaptive `N`‑dependent schedules," is now **one real coordinate** (the
Archimedean split position) plus book‑keeping. The modular half — which is where every *known* factoring
primitive reads its information (congruences, residue symbols; cf. `known.md` §3.3,
`compressed-sensing.md`) — is **provably closed**, including against adaptive nonlinear probes. The
project's `Ω∈P` conjecture is correspondingly safer: an `Ω`/`ω`‑oracle leaks no residue of the factors,
adaptivity notwithstanding, and the only surviving question is whether it leaks their *size*, which it
empirically does not.

---

## 8. Classification note (for the literature thread)

- **Not novel:** residue‑measurability of `[r ∣ f(N)]` (textbook), Erdős–Kac for polynomial values
  (Halberstam 1955), Bombieri–Vinogradov and its semiprime/Titchmarsh‑divisor variants, the GGM
  simulation template (Shoup; Aggarwal–Maurer; oracle-separation.md §5).
- **Reusable / believed new as stated:** (i) **Prop 1.3** — the adaptive transcript is `𝒢`‑measurable,
  so *adaptivity is irrelevant to modular leakage* (this is the precise closure of oracle-separation.md
  §4.1's named gap, and the extension of compressed-sensing.md §7's open "adaptive/nonlinear" residue);
  (ii) the **two‑coordinate decomposition** of GCC's gap (modular ⊕ Archimedean) with the modular half
  proved and the open problem localized to one real coordinate; (iii) the **vacuity** observation that
  statistical‑GCC‑given‑`N` is degenerate, forcing the computational/GGM reading, with **consistency** as
  the lone obstruction; (iv) **Theorem 2** + the consistency⇔zero‑divisor identification unifying §4 and
  §5.
- **Verdict:** `ω/Ω/count‑oracle ⇒ FACTOR` remains **open**, but the open part is now a *single
  Archimedean coordinate*, not an adaptive‑schedule menagerie. Recommend `known.md` §3.3 gain the line:
  *"the separation's modular half is unconditional (count‑oracle transcripts are functions of `N`'s
  residues, blind to the factors' small residues even adaptively, work/gcc.md Thm 1); only the
  Archimedean split‑size coordinate is open."*

---

## Reproduce

```
python3 work/gcc/blindness.py 4000      # modular-blindness probe + Mode B (~1-2 min; sympy, numpy)
```
Fixed `N`‑size band throughout (the frobenius.md / oracle-separation.md size‑leak control). The script
factors `f(N)` directly (degree‑1 queries keep `f(N) ~ N`), so `ω_{>y}` is exact.

*Cross‑refs:* `work/oracle-separation.md` §§2,4,5,7 (GCC, dichotomy, generic‑ring); `work/compressed-sensing.md`
§7 (adaptive/nonlinear residue); `work/hardness.md` OQ1; `literature/known.md` §§3.3,8.
