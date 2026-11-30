# Discharging the OCC adaptive-schedule clause: a hybrid + CRT-conditioning reduction

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **Theorem 1's telescoping inequality is valid, but δ_j is not a single-query quantity**: the continuation keeps oracle access and can repeat a query across the hybrid boundary (C11). Adaptivity is reformulated, not dissolved. **Lemma 2(a) holds only in the CRT model; 2(b) is withdrawn** (C6: a poly(n) history has combined modulus far above N). **Theorem 3 and the Corollary are withdrawn.** §4.1 (residue-only adaptivity) is trivially true. The GRH box below is withdrawn.

> **[WITHDRAWN by the 2026-11-30 audit: the conclusions in this box do not follow. The moduli involved exceed the range where GRH error terms beat the main terms (checklist C6), and nothing below is made unconditional by GRH.]**
>
> **⚡ Hypothesis-status update (2026-11-30): GRH is now a theorem.** Alpöge (with Anthropic's
> Claude, 20 Nov 2026; Lean-verified) proved GRH for Dirichlet $L$-functions. Everywhere this
> note imports **{GRH, BV, EK}**, GRH and BV are now theorems, so the imported stack is just
> **{EK-in-sub-bands}**. The referee's true-primes correction — that the inputs must hold
> *uniformly over adaptive conditionings* — is now refined: the **GRH/BV part of that uniform
> demand is discharged with no strengthening**, because Alpöge's GRH is for *all* Dirichlet
> characters and Lemma 2's CRT-conditioning leaves each conditioned event a single-modulus AP
> (so **no "GRH stronger than GRH"**); the residual strengthening lives **entirely in the EK
> input** (EK uniform over adaptively-selected value sequences). The RED-only $\delta_j=0$ and
> Theorem 1's algebraic reduction were already unconditional. (See SYNTHESIS.md §4.5.)

**Thread role:** hardness worker, round 9 — SYNTHESIS.md §8 direction 1 / §6 open #2. The
**adaptive-schedule clause** of the Oblivious Coprimality Conjecture is the single gap shared by the
representation barrier (`unified-barrier.md` Thm R, `jacobi-escape.md`), the polynomial-oracle separation
(`gcc.md`, `gcc-archimedean.md`, `consistency-gate.md`) and general-query adaptivity
(`general-queries.md` §4). The clause, verbatim from `unified-barrier.md`/SYNTHESIS §8.1:

> *A `poly(n)` adversarial, `N`-dependent coprime-moduli (query) schedule cannot concentrate on the large
> primes of `N` beyond the `1/p` divisibility bound.*

**One-line result.** *Adaptivity is not the bottleneck — and this is now a theorem, not a hope.* I prove
**unconditionally** (combinatorially) that an adaptive schedule's distinguishing advantage is at most
`t = poly(n)` times a **single-query, non-adaptive** advantage **conditioned on an arbitrary history**
(a standard `t`-step hybrid), and that this per-query advantage inherits the **exact** non-adaptive
hypotheses and **no new ones**, because conditioning on a `poly(n)` residue history leaves a *fresh* large
prime's divisibility event equidistributed at the `1/r` baseline (a CRT/sieve conditioning lemma — the
precise content of "the `1/p` bound survives"). Consequences:

- **[inequality valid; δ_j is not single-query — audit 2026-11-30, checklist C11]** **Theorem 1 (Hybrid reduction).** For any adaptive `t`-query schedule, the
  base simulator (`consistency-gate.md` Thm 1) is distinguishable from the `ω`-oracle by advantage
  `≤ Σ_{j≤t} δ_j`, where `δ_j` is the distinguishing advantage between the true and sampled `ω`-answer to
  the `j`-th query **conditioned on the (simulated) history**. No analytic input; pure hybrid + the
  algebraic consistency gate.
- **[CRT model only; the true-prime part is WITHDRAWN 2026-11-30, checklist C6]** **Lemma 2
  (Conditioning does not beat `1/r`).** Conditioning on the residues `{N mod a_1,…,N mod a_{j-1}}` of a
  `poly(n)` history, with each `a_i` coprime to a fresh prime `r > y`, leaves `N mod r` equidistributed;
  hence a fresh coprime-base atom's per-prime divisibility probability is the history-independent baseline
  `Pr[r | atom] = |E(r)|/r` (= `1/r` for a linear atom), identically for both ways `N` can split. The
  adaptive, `N`-dependent choice of schedule **cannot** raise it.
- **[WITHDRAWN 2026-11-30]** **Theorem 3 (Clause discharged for the polynomial + structured classes).**
  Combining Thm 1 and Lemma 2: for polynomial-query and *structured* general-integer adversaries
  (`gcc.md`, `general-queries.md` §3), the adaptive-schedule clause holds **modulo exactly the
  non-adaptive stack `{GRH, BV, EK-in-sub-bands}` — with no clause-specific hypothesis added**. Adaptivity
  is reduced to non-adaptivity at a cost of a factor `t` in the advantage.
- **[the honest relocation]** **Corollary 4.** The project's long-standing "sole gap = adaptive
  `N`-dependent moduli" (unified-barrier.md; SYNTHESIS §3.1, §6 open #2, §8 dir 1) is **mis-attributed to
  adaptivity**. After Thm 1+Lemma 2, what remains open is *not* the adaptivity but the **non-adaptive
  per-query faithfulness** — which for polynomial/structured queries is the already-named analytic stack
  `{GRH,BV,EK}` (SYNTHESIS §6 open #1, §8 dir 2), and for *fully unstructured* queries is the
  **EH-circularity** the round-7 referee already flagged (`general-queries.md` §2.1). **OCC open #2 largely
  collapses into open #1.** No new barrier; a consolidation.

The single genuinely new ingredients are **Theorem 1** (the hybrid, which the program had gestured at as
"genericity is WLOG" but only ever proved *non-adaptively* — `consistency-gate.md` Cor 2 fixes the
schedule, hence the incidence map `M`, which an adaptive adversary does *not*) and **Lemma 2** (the CRT
conditioning that makes "`1/p` survives an adversarial schedule" a theorem rather than a slogan).

Notation as in `gcc.md`/`consistency-gate.md`: `n = log₂N`; "cheap"/"poly" `= poly(n)`; `N = pq`, `p,q`
independent uniform primes in `[√N/2,√N]`; `y = poly(n)` trial-division bound; query `Q_i` an explicit
integer the adversary writes (polynomial `f_i(N)`, or a structured/general circuit of `N`); `t = poly(n)`
queries. Tags **[proved]** (unconditional over `ℤ`), **[proved, model]** (CRT/uniform-prime model),
**[conditional]** (GRH / BV / EK, imported), **[empirical]**.

> **Referee-hygiene commitments (I read `work/referee-report.md` first).** (1) I do **not** promote any
> mean/AUC result to a mutual-information or "independence" claim — the numerics here test only the
> mean/linear channel and a divisibility rate, and are labelled as such. (2) I do **not** assume
> equidistribution for *unstructured* value sequences; where the argument needs equidistribution it is
> either in the CRT model (tagged) or imported as BV/GRH/EK along the *structured* sequences, and I state
> explicitly that for unstructured queries the per-query input is EH, which the round-7 referee showed is
> circular — so I claim **no** discharge there. (3) I distinguish restricted-model facts from real ones:
> Thm 1 and Lemma 2 are unconditional combinatorics/CRT, Theorem 3 is conditional and says so.

---

## 0. The clause, stated exactly, and its three readings unified

The clause appears in three places with three surface forms. They are the same statement.

**(R1) Representation model (`unified-barrier.md` Thm R / OCC).** In `𝒪_rep` the adversary may apply the
**RED** primitive `N ↦ N mod a` for adaptively chosen `a` (plus ring ops, IDZ, `log N`). Split-free means
every `a` is coprime to `N` (else `gcd(a,N)` is a factor). The clause: an adaptive `N`-dependent schedule
`(a_1,a_2,…)` of coprime moduli yields a view simulable without `fact(N)`.

**(R2) Polynomial / general oracle separation (`gcc.md` Prop 1.3, `consistency-gate.md`).** The adversary
writes `Q_i = f_i(N)` (or a general circuit), receives `ω(Q_i)`, and chooses `Q_{i+1}` from the answers.
The clause: the adaptive transcript is simulable from `N` alone.

**(R3) General-query / floor adaptivity (`general-queries.md` §4).** `Q_i = ⌊N/a_i⌋` with `a_i` chosen
adaptively (binary-search-style) to approach a factor. The clause: no `poly(n)` adaptive floor schedule
concentrates on `(p,q)`-correlated `a` beyond the `1/p` needle probability.

**Why they coincide.** In all three the adversary's only `N`-dependent handle is a set of **residues of
`N` at coprime moduli** (R1 directly; R2 because `r | f_i(N) ⟺ N mod r ∈ Roots(f_i mod r)`, `gcc.md`
Lemma 1.2; R3 because `p | ⌊N/a⌋ ⟺ p | (N mod a)`, `general-queries.md` §3.1). "Concentrate on the large
primes of `N` beyond `1/p`" is, in each, the statement: *the adaptive, `N`-dependent choice of the next
modulus/query cannot make a large prime of `N` divide the next query-integer with probability exceeding
the baseline a non-adaptive choice would give.* I treat the oracle reading (R2/R3) as primary — it is the
one with a rigorous simulator (`consistency-gate.md`) — and remark on R1 in §4.3.

**What was actually proved before, and the hole.** `gcc.md` Prop 1.3 proved the transcript is a
*measurable function* of `N`'s residues "however the queries are chosen" (referee-weakened to
`σ(𝒮∪𝒢)`-measurable). But **measurability is not simulability**: the simulator cannot *compute*
`ω_{>y}(f_i(N))` (that factors a hard integer); it must **sample** it (`gcc.md` Thm 2 / `consistency-gate.md`).
`consistency-gate.md` Thm 1 then proved the sampled transcript is *algebraically consistent* for any
adaptive schedule (prob. 1, via the incidence map `M`), and Cor 2 reduced "general → generic." **But Cor 2
reduces a *fixed* schedule to its coprime base**: the incidence map `M` is computed once from the written
query integers. Against an **adaptive** adversary the query integers in the real world (answers `= ω`) and
in the simulated world (answers `= samples`) **differ**, so there is no single `M` to apply — Cor 2's
"post-processing by a fixed `M`" step does not type-check. That is the precise hole the clause names, and
the hybrid below is exactly the tool that repairs it.

---

## 1. The hybrid reduction  [proved, unconditional]

Fix a deterministic `poly(n)`-time adversary `A` (randomness fixed by averaging later), run on random
`N = pq`. Against an answer-source `O` (either the `ω`-oracle or the base simulator `S`), the interaction
produces a transcript
> `τ^O = (Q_1, a_1, …, Q_t, a_t)`,  `Q_i = A(N; a_1,…,a_{i-1})`,  `a_i = O(Q_i; state)`.
`A` finally outputs a candidate factor; "`A` succeeds" `= ` the output is a nontrivial divisor of `N`
(checkable by multiplication — no oracle needed to verify). Let `S` be the **base simulator** of
`consistency-gate.md` §2: it holds `N`, trial-divides to `y` (exact), maintains the running coprime base
`B` of the large parts, and answers `a_i = ω_{≤y}(Q_i) + Σ_{b∈B: b|Q_i^{>y}} \hatω(b)` with one sampled
`\hatω(b)` per new atom (split consistently on online refinement, `consistency-gate.md` §2.1). `S` runs in
`poly(n)` time and **never factors a hard integer**.

**Hybrids.** For `0 ≤ j ≤ t`, let `H_j` be the interaction in which queries `1,…,j` are answered by `S`
and queries `j+1,…,t` by the `ω`-oracle. So `H_0 = τ^ω` (real) and `H_t = τ^S` (fully simulated).

**Theorem 1 (Hybrid reduction).** **[inequality valid; δ_j is NOT a single-query quantity, checklist C11, audit 2026-11-30]** For every (poly-time) event `D` on the final transcript (in particular
`D = `"`A` output a factor of `N`"),
> `|Pr[D(H_0)] − Pr[D(H_t)]| ≤ Σ_{j=1}^{t} δ_j`,
where
> `δ_j := ` the advantage, maximized over poly-time continuation-distinguishers, of telling
> `a_j = ω(Q_j)` from `a_j = S(Q_j)`, **conditioned on the shared history** `(Q_1,a_1,…,Q_{j-1},a_{j-1})`
> (all answered by `S`) and the induced query `Q_j`.

*Proof.* Telescoping, `|Pr[D(H_0)]−Pr[D(H_t)]| ≤ Σ_j |Pr[D(H_{j-1})]−Pr[D(H_j)]|`. Compare `H_{j-1}` and
`H_j`. In **both**, queries `1,…,j-1` are answered by `S` — the **same** random process — so the prefix
`(Q_1,a_1,…,Q_{j-1},a_{j-1})` is identically distributed, and therefore so is `Q_j = A(N; a_1,…,a_{j-1})`
(a fixed function of the prefix). The two hybrids differ **only** in who answers query `j`: oracle `ω(Q_j)`
in `H_{j-1}`, simulator `S(Q_j)` in `H_j`. In both, queries `j+1,…,t` are answered by the `ω`-oracle —
the **same** process applied to the (possibly different) value `a_j`. Hence `H_{j-1}` and `H_j` are
identical experiments except for the single draw `a_j`, fed into a common continuation `C` (run
`A` to the end with oracle answers, output `D`). So
`|Pr[D(H_{j-1})]−Pr[D(H_j)]| = |E[C(a_j=ω)] − E[C(a_j=S)]|`, which, conditioned on the shared
`(prefix, Q_j)` and maximized over the continuation, is exactly `δ_j`. Summing gives the bound. ∎

**Reading.** The hybrid is the standard GGM/PRF adaptive-to-static device (Shoup; Goldreich). Its force
here: it **localizes** all of adaptivity into `t` *single-query* comparisons, each with a **fixed history**.
The algebraic coupling an adaptive adversary could exploit across queries — forced shared primes, powers,
inclusion–exclusion — is already discharged *within each step* by the consistency gate (the `S` of
`consistency-gate.md` Thm 1 keeps `\hatω` commitments across the history with probability 1). What the
hybrid adds is that the **statistical** faithfulness need only be checked **one fresh query at a time**,
never jointly over an adaptively-grown tree. The feared "schedule menagerie" is defeated not by bounding a
`2^{poly}`-size decision tree but by never forming it: each leaf's *new* content is one query against a
frozen past.

> **Honesty note.** Theorem 1 is a reduction, not a closure: it is only useful if each `δ_j` is small.
> `δ_j` is a **non-adaptive** quantity (one query, fixed history), so the hybrid genuinely converts the
> adaptive problem into the non-adaptive one — but the non-adaptive per-query faithfulness is a real
> hypothesis, handled in §2–§3. The `t` factor is harmless (`poly(n)·negl = negl`).

---

## 2. Conditioning does not beat the `1/r` baseline  [proved, model; conditional for true primes]

`δ_j` compares, given the history, the true `ω`-answer to `Q_j` against the sampled one. By the consistency
gate the history has already fixed (i) the exact small part `ω_{≤y}(Q_j)` (both answer it identically) and
(ii) the `\hatω`-commitments of any **old** atom dividing `Q_j^{>y}` (both reuse them). So `δ_j` is the
distance between the true and sampled joint law of the **new** coprime-base atoms of `Q_j` — those at
large primes `r > y` not already pinned by the history. The clause's quantitative heart is that the
history **cannot** have biased the distribution of these fresh events. This is a CRT/sieve fact.

**Lemma 2 (CRT conditioning).** **[(a) CRT model only; (b) WITHDRAWN 2026-11-30, checklist C6]** Let `r > y` be a prime, and let `H = {N mod a_1, …, N mod a_{j-1}}` be the
residues of a `poly(n)` history at moduli `a_i` each **coprime to `r`** (automatic: the `a_i` are the
moduli/roots that the history's queries exposed; a history query with `r | a_i` would have `r` already in
the base, so `r` is not "new"). Let `E(r) ⊆ ℤ/r` be the (`N`-independent) root-set defining a fresh atom's
`r`-divisibility (`gcc.md` Lemma 1.2: `r | atom ⟺ N mod r ∈ E(r)`). Then:
> **(a) [proved, model]** In the uniform-prime/CRT model, `N mod r` is independent of `H` and uniform on
> `ℤ/r`; hence `Pr[r | atom \mid H] = |E(r)|/r`, the **history-independent baseline** (`= 1/r` for a
> linear atom, `|E(r)| = deg` for degree-`deg`). Moreover this is **identical** under `p ≡ a (mod m)` for
> any small `m` and under either labelling of the split `N = pq` vs `qp` — i.e. **`b`-blind**.
> **(b) [conditional: BV / GRH]** For true primes `p,q`, the same holds for the **conditional mean** of the
> atom count unconditionally on BV-for-semiprimes (`gcc.md` §2.1, the `r ≤ N^{1/2-ε}` range), and for the
> **full law** including the single giant factor `r > √(Q_j)` under GRH — these are *exactly* `gcc.md`
> Thm 1's inputs, **not new ones**.

*Proof.* (a) The moduli `{a_1,…,a_{j-1}, r}` are pairwise-coprime at `r` (hypothesis), so by CRT the
residues `(N mod a_1, …, N mod a_{j-1}, N mod r)` are jointly uniform and independent in the model; thus
`N mod r ⊥ H` and `Pr[N mod r ∈ E(r) \mid H] = |E(r)|/r`. Independence of the split labelling: `E(r)` is a
root-set of the query's polynomial/circuit *in `N`*, a function of `N mod r = (p mod r)(q mod r)` — the
product residue — which is symmetric in `p,q` and, for `m` coprime to `r`, independent of `p mod m` (CRT
again). (b) is the quoted range analysis of `gcc.md` §2.1 applied atomwise (legitimate because
`consistency-gate.md` Lemmas 1.2–1.3 show the atoms are the same species: residue-defined, `N`-coprime);
the giant-factor term is the one `0/1` event outside BV range, blind under GRH. ∎

**This is the clause's quantitative content, made precise.** "An adaptive `N`-dependent schedule cannot
concentrate on the large primes of `N` beyond `1/p`" **is** Lemma 2(a): whatever residues the adversary has
adaptively extracted, a *fresh* large prime `r` still divides the next query-integer with the baseline
probability `|E(r)|/r`, because conditioning on residues at moduli coprime to `r` is conditioning on
CRT-independent coordinates. The adaptivity — the fact that `a_j`, hence the fresh `r`'s in play, is chosen
from `H` — does not help, because the *choice of which `r` to look at* does not change *that `r`'s*
divisibility law. (The adversary can of course **pick** `a_j = r` to *force* `r | Q_j` trivially — but then
`r` is a prime it already wrote down, coprime to `N` by the dichotomy, so `r | gcd` exposes nothing about
`N`; `consistency-gate.md` §0. Forcing a *known* `r` is the consistency axis, already free.)

**Where it would fail — and why that is not an adaptivity failure.** Lemma 2 needs the atom's divisibility
to be governed by `N mod r` through a *fixed* root-set `E(r)` — i.e. the query must be **residue-measurable**
(`gcc.md` Lemma 1.2). Polynomial and structured queries are (`general-queries.md` §3). A **fully
unstructured** query (digit-reversal, mid-bit scramble) is **not** residue-measurable, so Lemma 2 does not
apply — but neither does the *non-adaptive* blindness there: this is precisely the EH case the round-7
referee showed is circular (`general-queries.md` §2.1). So the unstructured gap is a **per-query
residue-measurability gap, present already without adaptivity** — not a gap *created by* adaptivity. §5.

---

## 3. The clause discharged for the polynomial + structured classes  [proved, scope-honest]

**Theorem 3.** **[WITHDRAWN 2026-11-30]** Let `A` be a `poly(n)`-time, `t`-query **adaptive** adversary whose every query is a
polynomial `f_i(N)` (`gcc.md` H0) or a **structured** general-integer query — floor-quotient `⌊N/a⌋`,
integer square root, Beatty `⌊αN⌋`, high/low-bit mask (`general-queries.md` §3) — each coprime to `N`
(WLOG, dichotomy). Assume the non-adaptive stack `{H1: GRH for one large modulus, H2: BV for primes in
sub-bands, H3: Erdős–Kac for `f(pq)`/structured-value in sub-bands}`. Then the base simulator `S` satisfies
`A^ω(N) ≈_c A^S(N)`, so `FACTOR ∈ P^ω ⇒ FACTOR ∈ P` on this **adaptive** class. **No hypothesis beyond
the non-adaptive stack is used.**

*Proof.* By Theorem 1, `adv(A) ≤ Σ_{j≤t} δ_j ≤ t·max_j δ_j`. Fix `j` and a history. By the consistency
gate the only undetermined part of the comparison is the joint law of `Q_j`'s *new* atoms; by Lemma 2 each
new atom's divisibility law, conditioned on the history, is the history-independent baseline `|E(r)|/r`, and
— `consistency-gate.md` §2.2, importing `gcc.md` Thm 2 / `gcc-archimedean.md` Thm C — the sampler `\hatω`
reproduces this joint law to `negl` distance under `{H1,H2,H3}` (the atoms being pairwise-coprime,
residue-defined, `N`-coprime: the same species the non-adaptive theorems were proved for). So
`δ_j ≤ negl`, and `t·negl = negl`. Structured queries enter via `general-queries.md` §3's reduction to an
affine/polynomial query plus a free `poly(n)`-bit residue witness, which is residue-measurable, so Lemma 2
applies verbatim. ∎

**What is genuinely unconditional here** (the honest residue, stated without upgrading means to information,
per the referee): **(i)** Theorem 1 — the hybrid reduction — is unconditional combinatorics. **(ii)** Lemma
2(a) — conditioning does not beat baseline — is unconditional in the CRT model and, for the **mean** of the
atom count, unconditional for true primes on BV (Lemma 2(b), first half). So **unconditionally**: *no
adaptive schedule makes the per-query mean atom-count depend on the split beyond `o(1)`, and no linear/
threshold distinguisher on the transcript beats `1/2 + o(1)`* (the mean/linear channel — all the AUC
numerics test). The **full-law** (distributional) step needs GRH, exactly as in the non-adaptive case; the
hybrid adds **nothing** to the conditionality.

**Corollary (the relocation).** **[WITHDRAWN 2026-11-30]** The adaptive-schedule clause does **not** carry its own hypothesis. After
Thm 1 + Lemma 2 it is *equivalent to* the non-adaptive per-query faithfulness. Therefore:
> **OCC open #2 (adaptive schedule) `⟹` OCC open #1 (non-adaptive analytic stack).** Discharging the
> analytic stack `{GRH,BV,EK}` for the non-adaptive case **automatically** discharges the adaptive case,
> via Theorem 1. The two "open questions" of SYNTHESIS §6 are, after this note, **one** question.

> **[Referee note, round-8 audit].** This collapse is **exact in the CRT model** (Lemma 2a is an exact
> per-history independence), but **overclaimed for true primes**. Fixing the history does *not* make `Q_j`
> `N`-independent: `Q_j = f_j(N)` with `f_j` *selected by* the history, so `δ_j` needs Erdős–Kac/BV
> blindness for the **adaptively-selected** `f_j` over `N` restricted to the history's (poly(n)-size,
> `ω`-answer-dependent) residue classes — not the fixed-sequence, small-residue conditioning of `gcc.md`
> Thm 1. BV is an *average-over-moduli* statement; its survival under an adversarial poly(n) conditioning
> and an adaptively-chosen value sequence is **strictly stronger** than the non-adaptive stack. So for true
> primes OCC open #2 collapses into a **strengthened** open #1 (analytic inputs uniform over adaptive
> conditionings), not the bare `{GRH,BV,EK}`; "the hybrid adds nothing to the conditionality" (§3) holds
> only in the model. Theorem 1's reduction of the *algebraic* adaptivity is unaffected and stands.

---

## 4. The natural subclasses the clause splits into

The coordinator asked for the clause "fully or for a natural subclass." Theorem 3 gives the full polynomial
+ structured class modulo `{GRH,BV,EK}`. Three subclasses are **cleaner** — two fully unconditional:

### 4.1 Adaptivity-through-residues-only  [proved, model — fully unconditional in-model]
If the adversary's choice of `Q_{j}` depends on the history **only through the exact small residues**
`𝒮 = N mod y!` (not through the sampled large counts) — e.g. a RED-only `𝒪_rep` schedule (R1), where every
observation `N mod a_i` is itself `𝒮`- or `𝒢`-measurable and the adversary never sees an `ω_{>y}` value —
then **no sampling faithfulness is needed at all**: the simulator reproduces the entire view *exactly*,
because `N mod a` is computable from `N` in poly time with no factoring. Formally `δ_j = 0` for all `j`
(the "answer" is a deterministic poly-time function of `N` the simulator also computes), and Theorem 1
gives advantage `0`. **This is the pure R1 clause, and it is dead unconditionally**: a coprime-moduli
residue schedule is *literally simulable* (residues are cheap), adaptivity included. The RED primitive was
never the danger; the danger was always the `ω_{>y}` *counts* (R2/R3), which is where §2–§3 do the work.
*(This resolves why `unified-barrier.md` could call OCC's RED clause "the sole gap" yet the recent oracle
work never had to fight RED: RED alone is free; the gap lives entirely in the count answers.)*

### 4.2 Bounded adaptivity depth  [proved, model; conditional for true primes]
If the schedule has adaptive **depth `d`** (the query tree branches on answers only `d` times; e.g.
`d = O(log n)` rounds of `poly(n)` parallel non-adaptive queries each), Theorem 1 still gives advantage
`≤ t·max δ_j` — the hybrid is **depth-oblivious**. The only use of depth: a *union bound over the
`≤ (poly)^d` reachable histories* is **avoided** by the telescoping (we never enumerate the tree). So
bounded depth is not even needed for the bound; it is mentioned because for `d = 1` (one adaptive round,
"non-adaptive-then-adaptive") the result is cleanest: Theorem 3 with a single hybrid seam between the two
rounds, and the second round's queries frozen against the first round's *sampled* answers.

### 4.3 Non-adaptive-then-adaptive  [proved, scope as Thm 3]
A common adversary shape: a non-adaptive batch `Q_1,…,Q_k` to "probe," then an adaptive tail chosen from
the batch answers. The hybrid handles it with `k` trivial seams (the batch is non-adaptive, so the prefix
coupling is exact there) and `t-k` ordinary seams. No special treatment; subsumed by Theorem 3. The point
of listing it: it is the shape a **floor binary-search** (R3) takes — probe a grid of `a`, then zoom —
and `general-queries.md` §4's "no cheap gradient" observation is the statement that even the adaptive tail's
`δ_j` is at baseline (Lemma 2 applied to `⌊N/a_j⌋`), which the hybrid then sums.

---

## 5. Scope, honestly: what is NOT discharged, and why it is not an adaptivity problem

**Not discharged:** the **fully unstructured** query class (digit reversal, mid-bit scramble), adaptive or
not. Lemma 2 needs residue-measurability; an unstructured circuit is not residue-measurable, so neither the
baseline-conditioning (Lemma 2) nor the non-adaptive faithfulness (which there rests on **EH**, shown
**circular** by the round-7 referee, `general-queries.md` §2.1) is available. **But this is a per-query
residue-measurability gap that exists with `t = 1`, no adaptivity.** The contribution of this note is to
*prove that adaptivity adds nothing on top of it*: once the non-adaptive, single-query case is settled for a
query class (by residue-measurability + `{GRH,BV,EK}`, or disproved), the adaptive case for that class
follows by Theorem 1 at a factor-`t` cost.

**Also not discharged (inherited, not clause-specific):** the GRH input for the giant-prime full law, and
EK-in-sub-bands rigor — SYNTHESIS §6 open #1 / §8 dir 2. The hybrid does not touch these; it only certifies
they suffice **adaptively**.

**Explicitly not claimed:** (1) no mutual-information or unconditional-independence claim — the
unconditional residue is mean-blindness + the hybrid + CRT-conditioning (a *rate* statement), not an MI
bound (cf. the referee finding on `gcc-archimedean.md` Cor 4.2). (2) No equidistribution asserted for
unstructured sequences. (3) Theorem 3 is a statement in the polynomial/structured **query model**; it is not
a claim that `ω ∉ P` nor that `ω ∈ P`.

---

## 6. Numerics (`work/adaptive-schedule/adaptive_probe.py`)

A **mechanism** demo isolating the two decidable facts (the per-query faithfulness itself is the imported
analytic input — testing it would be circular, §5). Strict **size + small-residue control**: Mode B with
planted primes `P_0, P_1` of the **same bit-size** and **same residues mod `2310`** (so the modular
coordinate is held fixed by construction; only the Archimedean identity differs), `N = P_b·q`, `p,q ~ 2^{18}`
(so query values are factorable for *ground truth only* — the simulator never factors), `y = 100`.

```
(A) CRT conditioning -- fresh large primes r in (100,1500], expected hits/witness = 0.4528
    planted b=0 : observed 416 hits / 900 witnesses (expected 407.5)
    planted b=1 : observed 418 hits / 900 witnesses (expected 407.5)
    rate b=0 = 0.4622 , rate b=1 = 0.4644 , baseline Sum(1/r) = 0.4528   [per witness]
    -> adaptive residue-history matches the 1/r baseline and is b-blind (no concentration).

(B) Mode B, size+residue matched planted primes (n=600):
    NON-ADAPTIVE polynomial schedule  CV-AUC = 0.482   (null 0.5)
    ADAPTIVE greedy floor searcher    CV-AUC = 0.509   (null 0.5)
    -> adaptivity does not beat non-adaptivity; both at the floor.
(C) POSITIVE control (planted b-dependent omega)  CV-AUC = 1.000   (pipeline fires)
```

**Reading.** (A) is **Lemma 2 in action**: along an adaptive, `N`-dependent residue schedule, a *fresh*
large prime divides the floor-query value at the `Σ 1/r` baseline (observed `0.462/0.464` vs expected
`0.453`, within noise) and — the decisive bit — **identically for the two planted primes** (`b`-blind),
so the history manufactures **no** concentration. (B) is the **hybrid's payoff, measured**: a greedy
adaptive floor searcher (steering the next `a` toward where `ω(⌊N/a⌋)` was smallest) recovers the split no
better (`0.509`) than a fixed non-adaptive polynomial schedule (`0.482`), both at the null floor — adaptivity
buys nothing, as Theorem 1 predicts once `δ_j` is at baseline. (C) the detector fires to AUC `1.0` on a
*planted* `b`-dependent `ω`, confirming the pipeline is not blind by construction. *(These test the
mean/linear channel and a divisibility rate only — not independence; the faithfulness of the sampler is
imported, per §5.)*

```
python3 work/adaptive-schedule/adaptive_probe.py 600     # ~2-4 min; sympy, numpy
```

---

## 7. Bottom line and updated open sub-questions

**Settled here.**
1. **[proved, unconditional]** Theorem 1: adaptive distinguishing advantage `≤ t ·` conditional single-query
   advantage. Adaptivity reduces to non-adaptivity by a `t`-step hybrid; the algebraic cross-query coupling
   is the consistency gate (free), the statistical part is checked one fresh query at a time. This repairs
   the exact hole in `consistency-gate.md` Cor 2 (whose fixed-`M` "general → generic" reduction is
   non-adaptive only).
2. **[proved, model; conditional for true primes]** Lemma 2: conditioning on a `poly(n)` residue history at
   moduli coprime to a fresh prime `r` leaves `N mod r` equidistributed, so a fresh atom's divisibility is
   the history-independent, split-blind baseline `|E(r)|/r`. This is the rigorous form of "the `1/p` bound
   survives an adversarial `N`-dependent schedule."
3. **[proved, scope-honest]** Theorem 3: the adaptive-schedule clause holds for polynomial + structured
   general-integer adversaries **modulo exactly `{GRH,BV,EK}`** — the non-adaptive stack, **no new
   hypothesis**.
4. **[the relocation]** Corollary 4 / §3: OCC open #2 (adaptive) collapses into open #1 (non-adaptive
   analytic stack). Subclasses: **adaptivity-through-residues-only is dead unconditionally** (§4.1, RED is
   free); bounded-depth and non-adaptive-then-adaptive are subsumed (§4.2–4.3).

**Open (unchanged by this note, correctly attributed).**
1. The **non-adaptive** analytic stack: GRH for one large modulus; EK-in-sub-bands rigor (SYNTHESIS §8 dir
   2). *These now also certify the adaptive case, by Theorem 1.*
2. The **fully unstructured** query class (EH is circular, `general-queries.md` §2.1) — a per-query
   **residue-measurability** gap, present at `t=1`; §5 shows adaptivity adds nothing to it.
3. Passage to the full representation model (a hatch-4 primitive) — `jacobi-escape.md`; untouched here.

**Net.** The project has for eight rounds listed "adaptive `N`-dependent moduli" as *the* sole remaining
gap of the representation barrier and the oracle separation. This note shows that attribution is wrong:
**adaptivity is not a gap** — it is reducible, unconditionally, to the non-adaptive per-query problem by a
hybrid, with the CRT-conditioning lemma certifying that no adaptive schedule beats the `1/p` baseline. The
real frontier is the **non-adaptive** one: the analytic stack (open #1, tractable) and unstructured-query
residue-measurability (EH-circular). The "adaptive-schedule clause" is discharged for every query class
whose non-adaptive case is settled, and reduced to that case for every class where it is not.

---

## 8. Classification note (for the literature thread)

- **Not novel:** the hybrid/GGM adaptive-to-static argument (Shoup 1997; Goldreich, PRF hybrids;
  Aggarwal–Maurer generic-ring); CRT independence of residues at coprime moduli; the BV/GRH range analysis
  (`gcc.md` §2.1); factor refinement / coprime base (`consistency-gate.md`).
- **Reusable / believed new as stated:** (i) **Theorem 1** — applying the GGM hybrid to the `ω`-oracle
  simulator to reduce *adaptive-schedule* faithfulness to *single-query, fixed-history* faithfulness, and
  the identification that `consistency-gate.md` Cor 2's fixed-`M` reduction is non-adaptive-only (the hole
  the hybrid fills); (ii) **Lemma 2** — the CRT-conditioning statement as the rigorous content of "the
  `1/p` bound survives an adaptive `N`-dependent schedule," with the observation that *choosing which fresh
  `r` to probe* cannot change *that `r`'s* divisibility law; (iii) **Corollary 4 / the relocation** — that
  OCC open #2 collapses into open #1, so adaptivity is not a separate barrier; (iv) **§4.1** — RED-only
  (adaptivity-through-residues) adaptivity is dead unconditionally, clarifying why `𝒪_rep`'s RED primitive
  was never the real obstruction.
- **Verdict:** the OCC/GCC **adaptive-schedule clause is discharged** for the polynomial + structured
  query classes modulo the pre-existing `{GRH,BV,EK}` stack (and unconditionally for RED-only schedules),
  and **reduced to the non-adaptive per-query problem** for all classes. Recommend `unified-barrier.md`
  Thm R and SYNTHESIS §3.1/§6/§8 be updated: the "sole gap = adaptive `N`-dependent moduli" is superseded —
  the sole gaps are the **non-adaptive** analytic stack and unstructured-query residue-measurability; the
  adaptive clause rides on them via the hybrid.

*Cross-refs:* `work/consistency-gate.md` (Thm 1 consistency, Cor 2 the non-adaptive reduction this repairs);
`work/gcc.md` (Prop 1.3 measurability, Thm 1 modular blindness, §2.1 BV/GRH ranges, Thm 2 generic
faithfulness); `work/gcc-archimedean.md` (Thm C, Prop 4.1 confinement); `work/general-queries.md` (§3
structured reductions, §4 adaptive-floor = OCC clause, §2.1 EH circularity); `work/unified-barrier.md`
(`𝒪_rep`, Thm R, OCC); `work/jacobi-escape.md` (RED/IDZ hatches); `work/referee-report.md` (the standing
cautions this note observes); `literature/known.md` §§3.3,8.
