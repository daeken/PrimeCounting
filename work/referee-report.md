# Referee report — the strongest claims so far

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Superseded where it conflicts with the audit. These referee rounds caught several smaller problems but missed the central information-versus-computation error, and their "No result is outright false" verdict does not stand.

**Thread role:** adversarial referee (not a contributor). Audited, on `main` at `b1a7f41`:
`work/unified-barrier.md`, `work/jacobi-escape.md`, `work/semiprime-aks.md`, `work/gcc.md`,
`work/gcc-archimedean.md`, `work/oracle-separation.md`. For each claimed theorem I checked: is the
statement precise, is the proof complete, are the hypotheses (GRH / BV level / model restriction)
stated, are `[proved]`/`[heuristic]`/`[model]` labels honest, are there counterexamples (numerically
where possible), and is it known prior art (`literature/known.md`, `triage.md`).

**Headline verdict.** These are, on the whole, careful and unusually honest documents — they tag
claims, name their gaps, and cite prior art (Aggarwal–Maurer, Jager–Schwenk, Shoup, Erdős–Kac, BV)
accurately. The split-or-blind frame and the two-coordinate (modular ⊕ Archimedean) decomposition are
real, reusable contributions. **No result is outright false.** But three specific claims are
**over-labeled**: a `[proved]` that is a proof *sketch* leaning on uncited generic-ring machinery, a
`[proved, unconditional]` mutual-information cap that only the **mean** channel supports, and a
`[proved]` dichotomy whose written proof has a hole at exactly the one interesting case (and is rescued
only by a *different*, unstated argument). All three survive as conclusions; none is established by the
argument as written. A fourth, pervasive issue is **emphasis**: top-line words like "closed", "tight",
"fully blind" run ahead of the (correct, hedged) body text, because almost everything unconditional
here is much weaker than the headlines (mean-blindness; `O(1)`-entropy confinement; generic-ring
simulability), with the strong forms resting on a stack of CRT-model / GRH / BV-for-semiprimes /
Erdős–Kac-in-sub-bands / OCC / the open §5 reduction.

Verdict codes: **SOUND** (statement precise, proof complete at its stated level, labels honest),
**GAP** (true-or-plausible statement, but the proof as written does not establish it / a label
overclaims), **WRONG** (statement false), **KNOWN** (essentially prior art; novelty is the framing).

---

## 1. `work/unified-barrier.md`

### Theorem G (generic-core lower bound) — labeled `[proved, unconditional]` → **GAP (sound conclusion, sketch proof; relabel)**
Statement: no split-free `𝒪_gen` program computes ω/Ω/SEMIPRIME on the hard core with `1/poly`
advantage. The conclusion is almost certainly **correct** — it is the project's restatement of the
established generic-ring barrier (Aggarwal–Maurer, EUROCRYPT 2009; Shoup), and `known.md` §6 cites the
lineage. But the *written* proof (§3, the "generic simulator") is a sketch with two genuine soft spots
that `[proved, unconditional]` papers over:

1. **Lift/degree quantification is implicit.** Random "seeds" are elements of `ℤ/N`, not integers; the
   simulator's "`0` as an integer once seeds are fixed" needs a choice of lift, and the agreement of the
   formal and actual zero-tests is a Schwartz–Zippel/DeMillo–Lipton statement. A length-`t` straight-line
   program can form a polynomial of degree `2^t = 2^{poly(n)}`, which **exceeds** the primes `p ~ N^{Ω(1)}`
   of `N`, so the naive "nonzero poly vanishes with probability `≤ deg/p`" bound is vacuous. Getting a real
   bound is exactly the technical core of the Aggarwal–Maurer-style results; the proof here delegates it to
   the lineage without saying so.
2. **The bracketed divergence case is the IDZ hatch.** The proof excludes the event "`e ≡ 0 (mod N)` but
   its formal integer value `v ≠ 0`" as "degenerate / `N | d` / excluded from the hard core." That event is
   precisely `jacobi-escape.md`'s **IDZ** primitive (`N | v`), which that note treats as a *real* escape.
   Within strict `𝒪_gen` it cannot be *exploited* (computing an `N`-dependent divisibility needs reading
   `N`, which is not an `𝒪_gen` primitive), so the exclusion is defensible — but it is asserted, not proved,
   and the two notes should agree in one place that this case is empty in `𝒪_gen` and live only in `𝒪⁺`.

The 4000-SLP numeric (0/4000 split-free transcripts diverge) is evidence for *small random* programs, not
a proof for adversarial ones. **Recommendation:** relabel to `[proved, via the standard generic-ring
degree analysis]` (or `[proved, following Aggarwal–Maurer]`) and cross-reference the IDZ exclusion.

### Theorem R / OCC (conditional lower bound) — labeled `[conditional]` → **SOUND (honest)**
Correctly stated as conditional on OCC with the adaptive-schedule gap named. No objection. OCC is a
conjecture, labeled as one.

### Model `𝒪` and the §0 unification table → **SOUND / KNOWN framing**
The two-tier model and the "ten barriers are one" table are a genuine, useful organizing contribution.
Individual rows are prior results, cited. Fine.

---

## 2. `work/jacobi-escape.md`

### Theorem 3.2 (a single divisibility bit is prime-symmetric) — `[proved]` → **SOUND**
`[N | v] ⟺ ∀ p^a‖N : p^a | v` is just CRT; "flips as a whole, never grades ω≥2" is correct for one bit.
Clean.

### Theorem 2.2 (RED is ω-blind), Theorem 4.1 (the `𝒪⁺` decision) — `[proved non-adaptive; OCC-conditional]` → **SOUND (honest)**
The non-adaptive/algebraic cases are genuine; the adaptive case is correctly deferred to the *same* OCC
gap, not a new one. The "three-hatch" structure is a fair reading of Theorem G's two bracketed cases
(and matches finding 1.2 above — hatch 3 *is* Theorem G's bracket). No overclaim. The §6 pre-emption of
`log N` (magnitude) and Fourier-over-`ℤ/N` (CRT-blind) as non-hatch-4 is consistent with the sibling
notes.

One wording nit: the one-line result calls the barrier "**tight** at ω." "Tight" is justified only
*relative to the three named hatches* (no hatch-4 primitive is known); it is not a two-sided tightness
theorem. Keep the body's honest phrasing; avoid "tight" unqualified.

---

## 3. `work/semiprime-aks.md`

### Theorem 2.1 (density dichotomy) — `[proved]` → **GAP: proof is wrong at the decisive case; conclusion salvageable via §3**
This is the claim the coordinator flagged, and the worry is justified.

**Statement:** no poly-time multiplicative test has uniform constant per-prime density `c ∈ (0,1)`;
it is either `dens_p ≡ 1` (blind) or `p^{-Ω(1)}` (unsamplable).

**The hole.** The proof computes `dens_p` as `gcd(d,p−1)/(p−1)` — the density of the **order-`gcd(d,p−1)`
subgroup** `{a : a^d = 1}` (the *Fermat/liar* shape) — and then runs a Dirichlet argument: constant
`dens_p = s/t` would force `t | (p−1)` for all `p`, which fails with density `1/φ(t)`. **This argument is
false for the one case that matters, `t = 2`:** `2 | (p−1)` holds for *every* odd prime, so the Dirichlet
obstruction does not fire. And there genuinely *is* a multiplicative test with constant density exactly
`1/2` at every odd prime — **quadratic residuosity** (the pass set is the subgroup of squares, a union of
one coset, satisfying the theorem's hypothesis), giving `passrate = 2^{−ω}`, which *does* grade ω. So QR
is a direct counterexample to the stated conclusion of Theorem 2.1.

The theorem's *statement* is nonetheless true, because QR is **not poly-time computable** inside `𝒪⁺`
(testing "QR at every `p|N`" is the quadratic-residuosity problem = factoring-hard), and that
poly-computability hypothesis is what actually excludes it. But **the proof of 2.1 never invokes
poly-computability** — it tries to rule out constant density by Dirichlet, and that is the wrong
mechanism. The note's own §3 supplies the correct reason (QR = `2^ω`-sparse / factoring-hard), and
`aks_probe.py` confirms the split: Part B only ever tests the Fermat-subgroup shape and a *fixed large*
`d`; the constant-`½` case is quarantined to Part C and defeated there by sparsity, not by Part B's
dichotomy. The density formula in the code comment (lines 301–312) likewise silently assumes the
order-`gcd(d,p−1)` subgroup shape.

**Recommendation:** restate Theorem 2.1 so the dichotomy is "poly-computable multiplicative test ⇒
`dens_p ≡ 1` or `p^{−Ω(1)}`, **the sole constant-density test being power-residuosity, which is excluded
because it is not poly-computable (§3, the `2^ω`/QR wall)**," and delete or correct the Dirichlet step,
which does not cover `t = 2`. Theorem 5.1 (the family-level strengthening) *depends on* 2.1 for its case
(b), so it inherits the same caveat and should cite §3 for the constant-density sub-case.

### §1.1 pass-rate identity; §3.1 (`2^ω` floor in the Fermat liar fraction) — `[proved]`/`[empirical]` → **SOUND**
`log passrate = Σ_p log dens_p` (CRT) is correct; identifying the real-but-unsamplable ω-signal of the
exact Fermat liar fraction with the `2^ω = #√1` floor is a nice, honest observation (explicitly labeled
unsamplable). AUC 0.75–0.83 is correctly framed as "needs the factorization to compute, so not a
poly-time ω-test." No objection.

### Theorem 5.1 — **SOUND modulo the 2.1 caveat** (relabel case (b) as above).

---

## 4. `work/gcc.md`

### Proposition 1.3 / Theorem 1 (modular blindness) — `[proved, model]` with conditional upgrades → **SOUND in the model; one wording imprecision**
Theorem 1 (conditional-MI form, `I(L; p mod m | N mod y!) = 0`) holds in the uniform-prime/CRT model,
and the BV-mean / GRH-full-law upgrades are correctly tabulated in §2.1. Honest.

**Imprecision (not a gap):** the Prop 1.3 headline "L is **𝒢-measurable**, however the queries are
chosen" overstates — the proof's own last line concludes `L ∈ σ(𝒮 ∪ 𝒢)` (it also depends on `N`'s
*small* residues through the adaptive coefficients). Theorem 1 still goes through because, *after
conditioning on `N mod y!`*, the residual dependence is `𝒢`-measurable and `𝒢 ⊥ (p mod m)` in the model.
Recommend the headline read "`σ(𝒮∪𝒢)`-measurable; `𝒢`-measurable given the small residues," to match
the proof.

### §4 (statistical-GCC-given-`N` is vacuous ⇒ the operative GCC is computational/GGM) → **SOUND, valuable**
Correct and clarifying: conditioning on `N` fixes `(p,q)`, so the information form is degenerate, and the
real statement is computational indistinguishability. Good catch by that worker.

### §5 Theorem 2 (restricted computational GCC) — `[proved, modulo §2.1 input]` → **SOUND (honest)**; the consistency⇒gcd reduction is correctly left as `[conjecture]`.

---

## 5. `work/gcc-archimedean.md`

### Proposition 4.1 (`ω_big ≤ 4d`) — `[proved, deterministic]` → **SOUND**
The pigeonhole (`z^k < ∏ r_i ≤ |f(N)| ≤ C·N^d ⇒ k < 4d`) is correct and deterministic; numerics show
`≤ 3` for `d=1`, consistent. The coordinator's worry about "the ≤4 large-prime-bits pigeonhole" is
**unfounded for the bound itself** — the pigeonhole is fine. The problem is what is built on top of it:

### Corollary 4.2 ("unconditional `I(ω_{>y}; b | log N) = O(1)` bits") — `[proved, unconditional]` → **GAP: overclaims; only the mean channel is unconditional**
Theorem A establishes **mean-blindness**: `E[ω_mid | b] = E[ω_mid] + o(1)`. **Mean-blindness does not
bound mutual information.** `b` could leave the conditional mean of `ω_mid` fixed while shifting its
higher moments (variance/tails), and `I(ω_mid; b | log N)` would then be nonzero; `ω_mid ~ Poisson(log
log z)` has entropy `→ ∞`, so nothing in Theorem A caps `I(ω_mid; b)` by `O(1)`. The chain-rule bound
`I(ω_{>y}; b) ≤ I(ω_mid; b) + H(ω_big)` gives `H(ω_big) ≤ log(4d+1) = O(1)` **unconditionally** (that part
is fine, via Prop 4.1), but the `ω_mid` term is controlled only *in the mean*, and the full
`I(ω_mid; b) = o(1)` is exactly what needs the CRT model or GRH (Theorem B / Cor 4.3). The numerics
measure only correlation/AUC — the mean/linear channel — consistent with Theorem A, **not** with an MI
cap.

**Recommendation:** change the summary bullet and Cor 4.2 from "unconditionally the Archimedean leak is
`O(1)` bits of mutual information" to the two honest unconditional facts: (i) **mean-blindness** (Thm A:
no threshold/linear statistic beats `1/2 + o(1)`), and (ii) the Archimedean-sensitive part is confined to
`≤ 4d` bits, so `H(ω_big) = O(1)`. The `O(1)`-bit *mutual-information* cap belongs under GRH/model (Thm B),
not under "[proved, unconditional]."

### Theorem A (mean-blindness of the bulk) — `[proved, unconditional modulo BV]` → **SOUND (as a mean statement)**
The convolution + BV-in-long-sub-bands argument supports the **mean** claim and the "BV for primes only"
sharpening over `gcc.md`'s "BV-for-semiprimes." Fine *as long as it is read as a mean statement* — see
Cor 4.2 above for the over-extension.

### Theorem B / Cor 4.3 (full-law blindness) — `[proved, GRH (+ model/EK-in-sub-bands)]` → **SOUND (honest)**
Correctly conditional; §7 is admirably explicit that the single-large-modulus obstruction is genuine
GRH territory that MR / log-Chowla do **not** remove. Good.

### Framing "the Archimedean coordinate is **closed**" → **labeling**
"Closed" is accurate only at the GRH+EK level; unconditionally the honest word is "mean-blind, with the
residual confined to `O(1)` entropy." The body says this; the headline/§9 "closed … fully blind" should
inherit the hedge.

---

## 6. `work/oracle-separation.md`

### §2 Dichotomy (Lemma 2.1, Cor 2.2) — `[proved]` → **SOUND / KNOWN**
`p|N ⇒ f(N) ≡ f(0) (mod p)` is textbook (the note says so); the dichotomy "free factor or coprime
query" is correct and the right first move. Fine.

### §3 Observation 3.1 (ω is a fixed function, not a settable oracle) — `[proved]` → **SOUND**
This is the claim that was correctly **narrowed in PR #10**, and the current text is honest: it rules out
only the "vary ω adversarially" (BGS) template and explicitly says it does **not** forbid relativized
models — one of which §5 then uses. Good; no residual overclaim.

### §5 Theorem 5.1 (generic-ring count oracle is simulable) — `[proved, representation-oblivious caveat]` → **SOUND**
Same lineage and same honest caveat as unified-barrier Theorem G (and inherits the same
sketch-vs-complete nuance of finding 1 — it is the count-oracle instance of that argument). The caveat
is stated plainly. Fine.

### §6 (converse: SEMIPRIME vs ω∈P) — `[proved implications + honest non-implications]` → **SOUND**
Forward implications correct; backward correctly stated as open with a structural reason. Honest.

---

## 7. Cross-cutting observations

- **The dependency stack.** `unified-barrier` (OCC) → `jacobi-escape` (3 hatches) → `gcc` (modular) →
  `gcc-archimedean` (Archimedean) → "only gate left = §5 consistency⇒gcd." Each link is individually
  honest in its body, but the *compounded* top-line claim ("bare ω-oracle ⇏ FACTOR, modulo one algebraic
  reduction") is true only under **CRT-model ∨ (GRH + BV-for-semiprimes + Erdős–Kac-in-sub-bands)** *and*
  OCC's adaptive clause *and* the still-open §5 reduction. A reader skimming summaries could mistake the
  program for nearly complete. The strongest **unconditional** statements across all six docs are: the §2
  coprimality dichotomy; generic-ring simulability (§5 / Thm G, modulo the degree analysis); mean-blindness
  of the modular and Archimedean bulks (BV); and the deterministic `≤4d`-bit / `O(1)`-entropy confinement.
  Everything stronger is model- or GRH- or OCC-conditional. Recommend the memory/triage top-line say
  exactly that.

- **"mean-blind" is being used where "blind" is claimed.** Findings 3 and 5 are the same species of error:
  a mean/linear-channel result (Theorem A; the AUC probes) is promoted to an information-theoretic one.
  The numerics throughout measure correlation and AUC — they test the *mean/linear* channel and cannot
  certify mutual-information blindness. This is worth a standing caveat for future rounds: AUC ≈ 0.5 is
  evidence against a *linear* leak, not a proof of independence.

- **Prior art is handled well.** Aggarwal–Maurer, Jager–Schwenk, Shoup, Boneh–Venkatesan, Erdős–Kac,
  Bombieri–Vinogradov, Goldwasser–Micali, Bach, Adleman–McCurley are cited where used, and the novel
  content is correctly scoped to the *framing* (the model `𝒪`, the two-coordinate decomposition, the
  three-hatch reading). `known.md` §3.3's "bare count ⇒ factoring is open" is the correct anchor and the
  docs respect it.

- **No counterexample found to any *stated* theorem** (QR is a counterexample to Theorem 2.1's stated
  *conclusion* read without its poly-computability hypothesis, and to its *proof*, but not to the fully
  hypothesized statement). The numerics I inspected are honest: ground-truth factorization is used only to
  build/label inputs, size-leak controls are in place, and positive controls fire.

---

## 8. Recommended label fixes (made in this PR)

Minimal, clearly-tagged `[Referee note, PR …]` inserts — not rewrites — so author provenance is kept:

1. `unified-barrier.md` Theorem G: note that the proof follows the Aggarwal–Maurer generic-ring analysis
   (degree/Schwartz–Zippel quantification) and that the bracketed `N|v` divergence is the `𝒪⁺` IDZ hatch,
   empty in `𝒪_gen`.
2. `semiprime-aks.md` Theorem 2.1: note that the Dirichlet step does not cover the `t=2`/power-residue
   case; the constant-`½` test (quadratic residuosity) is excluded by poly-incomputability (§3), not by
   the density argument.
3. `gcc-archimedean.md` Corollary 4.2: note that the unconditional content is mean-blindness (Thm A) plus
   `H(ω_big)=O(1)`; the `O(1)`-bit *mutual-information* cap requires the model/GRH (Thm B).
4. `gcc.md` Prop 1.3: note that `L` is `σ(𝒮∪𝒢)`-measurable (the proof's own conclusion); the headline
   `𝒢`-measurability holds after conditioning on the small residues.

These do not change any theorem's mathematics; they align the labels with what the proofs establish.

---

*Audited at `main` = `b1a7f41`. Numerics inspected: `work/semiprime-aks/aks_probe.py`,
`work/gcc-archimedean/archimedean_probe.py`, `work/unified-barrier/split_or_blind.py` (Parts 1–2 as
described). Cross-refs: `literature/known.md` §§2,3.3,6,8; `literature/triage.md`.*

---

# Addendum (round 6) — `work/consistency-gate.md` (PR #25)

Audited at `main` = `4d90d9b`. Probe `work/consistency-gate/refine_probe.py` re-run (400 samples);
claims (1)–(4) reproduced exactly. This doc claims to close the one gate my main report named as
load-bearing (the §5 consistency⇒gcd reduction). **It is the most honest doc in the set** — it tags every
import, carries the hypothesis ledger explicitly, and *cites this referee report* where it declines to lean
on `unified-barrier` Thm G or the `gcc-archimedean` Cor 4.2 MI cap. My verdict is largely positive, with
one scope finding.

### Theorem 1 (Consistency Gate) — `[proved, unconditional]` → **SOUND**
The insight is correct and clean: over a coprime base `B` with incidence matrix `M`, the true large
transcript is `M·(ω(b))` and the base simulator outputs `M·(ω̂(b))`; every multiplicative-consistency
relation a distinguisher can derive is a linear functional annihilating `colspace(M)`, so **both** vectors
satisfy it identically, for *any* per-atom values. Consistency is thus an algebraic invariant of `M`, not a
distribution to be matched, and `M`/`B` cost one `gcd`-only factor refinement (Bach–Driscoll–Shallit /
Bernstein) — **no hard integer is factored**. Probe (2)–(3) confirm: base simulator respects
`ω(N²−1)=ω(N−1)+ω(N+1)` 400/400, naive per-query simulator fails 322/400. The online-splitting lemma
(Poisson thinning preserves the committed sum under adaptive refinement) is correct **for consistency**,
since thinning preserves sums by construction regardless of the marginal law. No objection.

### §0 correction of `gcc.md` §5 — **SOUND and sharp**
The doc catches a real error in the prior program: `gcc.md` §5 claimed a forced large-prime coincidence
between two coprime-to-`N` queries "is a `gcd` witness," i.e. factors `N`. It does not — the shared prime
`r` divides `gcd(f_i(N),f_j(N))` but is **coprime to `N`** (both queries are coprime to `N` by the §2
dichotomy), so `gcd(·,N)=1`: the coincidence factors *the queries*, which is factoring-irrelevant for `N`.
The correct closure is the dual: the coincidence is never *secret* (gcd on explicit integers exposes it),
which is all the simulator needs. Probe (1): 1995/1995 forced coincidences coprime to `N`, 0 witnesses for
`N`. This is a correct, well-isolated fix to a genuine miscalibration — good adversarial self-correction by
the program.

### Corollary 2 (genericity WLOG) — `[proved, modulo imports]` → **SOUND modulo the imported faithfulness**
The coprime base is pairwise coprime, so trivially multiplicatively generic; the reduction `general ⟶
generic` is `v_true = M·(ω(b))`, `v_sim = M·(ω̂(b))`, with `(ω(b)) ≈_c (ω̂(b))` imported from `gcc.md`
Thm 2 / `gcc-arch.md` Thm C and `M` an efficient post-processing. In the CRT model the per-atom `(ω(b))`
really are jointly independent (each prime `r` divides at most one atom, and `N mod r` is independent across
`r`), so importing "independent fresh samples are faithful" is legitimate. Sound at the model/analytic
level of its dependencies.

### Theorem 3 (assembled, bare ω-oracle ⇏ factoring) — `[assembled, conditional]` → **SOUND labeling; see H0 finding**
The hypothesis ledger (H0 polynomial-query model; H1 GRH; H2 BV; H3 EK-in-sub-bands) and the proof-map
table are honest, and the §4 disclaimer correctly states the unconditional residue is **mean-blindness +
`≤4d`-bit confinement, not a mutual-information cap** (adopting my Cor 4.2 finding, with the nonlinear
distinguisher on the `≤4d` bits explicitly not ruled out). Correctly labeled.

### **Finding — H0 is constitutive, not one of four co-equal hypotheses; §5 overclaims the complement**
The coordinator asked whether H0 carries more weight than stated. **It does.** H0 (every query is a
polynomial `f_i(N)`) is not an auxiliary analytic input like H1–H3 — it *defines the entire object* the
rest reasons about. The whole machine (residue-measurability, `gcc.md` Lemma 1.2 / Prop 1.3, "atoms are
residue-defined," the coprime-base argument) is **vacuous** without it: it all rests on `r | f_i(N) ⟺
N mod r ∈ Roots(f_i mod r)`, which holds only for polynomial `f_i`. Listing H0 flat alongside H1–H3 and
calling the conditionality "entirely inherited" understates that H0 is where the model's reach is set.

More pointedly, §5's claim that the **non-polynomial complement** is "handled separately and is **not**
re-opened by this document" does not hold up as written. The full oracle model (`oracle-separation.md` §0)
lets the adversary write **any** explicit `poly(n)`-bit integer `Q` — including integers formed by
digit/representation access (`RED`), not just polynomial images of `N`. §5 defers these to the
`jacobi-escape.md` hatch analysis — but that analysis answers a *different* question: "can `RED`/`IDZ`
primitives **compute** ω?" (no — congruence / prime-symmetric only). It does **not** address "can an
adversary **holding an ω-oracle** issue non-polynomial (`RED`-formed) integer queries and factor?" A
non-polynomial query is not residue-measurable, so neither the blindness machinery (needs H0) nor the hatch
analysis (about computing ω, not about oracle queries) covers it. So the complement of H0 is **not** closed
by this document or its cited dependencies in the oracle setting.

The top-line "Net" (§7) is correctly hedged to "**polynomial-query adversaries**," and Theorem 3's
statement includes H0 — so nothing is literally false. The overclaim is §5's framing that the only
remaining door is a hypothetical hatch-4: in fact the *general-integer-query* adversary of
`oracle-separation.md` §0 remains outside the result, and bridging that is a separate open problem, not the
same thing the hatch analysis settled. **Recommendation:** restate §5's complement bullet so it says the
non-polynomial-query case is *open in the oracle setting*, not "handled / not re-opened"; and flag H0 as
the model-defining hypothesis, distinct in kind from H1–H3.

### Minor — the EK marginal proxy is mis-parametrized (flagged, worth sharpening)
The base simulator draws `ω̂(b) ~ Poisson(loglog b − loglog y)`. Because `ω` is **additive** over coprime
products while `loglog` is **not** (`loglog(b₁b₂) ≠ loglog b₁ + loglog b₂`), this proxy is internally
inconsistent with the very additivity Theorem 1 relies on; the correct parameter is the **additive
prime-range measure** `Σ_{y<r≤·} 1/r`, not `loglog` of the integer value. Probe (4) shows the symptom: true
atom `ω` is **mean 1.500, sd 0.570** (sub-Poisson), proxy is **mean 1.315, sd 1.087** (over-dispersed) —
off in both moments. This does **not** touch Theorem 1 (consistency needs only exact sum-preservation,
which thinning gives), but it means "the standard EK proxy" is not yet a faithful marginal; faithfulness is
anyway imported as H3. The doc flags it as "proxy crudeness"; recommend naming the fix (additive measure).

### Verdict on PR #25
Theorem 1 and the §5 correction are **sound and are real progress** — the last *algebraic* gate is
genuinely discharged for polynomial queries, and a prior miscalibration is fixed. The doc's honesty
(importing caveats, adopting the referee's MI finding) is a model for the others. The one correction: H0 is
constitutive and the non-polynomial-query complement is **open in the oracle setting**, not closed — §5
should say so. With that relabel, "bare ω-oracle ⇏ factoring" stands precisely as: *proved for
polynomial-query adversaries, modulo {GRH, BV, EK-in-sub-bands}; open for general-integer-query
adversaries.*

*Addendum audited at `main` = `4d90d9b`; probe `work/consistency-gate/refine_probe.py` re-run (400
samples, reproduced).*

---

# Addendum (round 7) — `work/general-queries.md` (PR #33) and `work/lattice-hatch4.md` (PR #31)

Audited at `main` = `dc94fd4`. `general-queries.md` is the direct response to my H0 finding (it tries to
extend the separation past polynomial queries). `lattice-hatch4.md` tests whether LLL/Coppersmith is a
"hatch-4" primitive. Probe `general_probe.py` Mode B re-run (800 samples): combined AUC 0.539 vs NEG
control 0.528, within the 40-feature noise band — consistent with the doc; not fabricated.

## `work/general-queries.md` — **split verdict: §1/§3 SOUND; §2 EH is CIRCULAR for the open case**

### §1 spine extension + §3 structured-family reductions — **SOUND, and genuine progress**
The spine (coprimality dichotomy, consistency gate, coprime base) really is query-form-independent — every
step is a `gcd`/division fact about the explicit query *integers*, blind to the circuit that formed them.
Prop 1.2 (spine holds unconditionally for all general-integer queries) is correct. And §3's reductions are
correct and valuable: for the **structured** families the ω-relevant large primes are pinned to a small,
free `poly(n)`-bit witness —
- `⌊N/a⌋`: `a·⌊N/a⌋ = N − (N mod a)`, so for `p|N`, `p∤a`: `p | ⌊N/a⌋ ⟺ p | (N mod a)` ✓
- `isqrt`: `p | ⌊√N⌋ ⟺ p | (N − ⌊√N⌋²)` (a `≤ n/2+1`-bit witness) ✓
- Beatty `⌊αN⌋` → floor-quotient of `sN`; bit-masks → affine or floor-truncation ✓

So the floor / isqrt / Beatty / high-low-bit-mask families **reduce to affine/polynomial queries plus a
residue witness** — they are covered by the *existing* polynomial result (modulo H1–H3), with **no new
hypothesis**. This is real, honest closure, and it is the substantive content of the note. Had the note
stopped here, the honest headline would be: "the structured general-query families reduce to the polynomial
theorem; the spine is form-free; the genuinely unstructured case remains open."

### §2 Equidistribution Hypothesis (EH) — **CIRCULAR for the unstructured case (the coordinator's worry, confirmed)**
EH (§2.1) states: *conditioned on the cheap-observable class `𝒢` of `N`, `ω_{>T}(Q(N))` is distributed
independently of `(p,q)`, jointly over a non-adaptive schedule.* But the conclusion the note wants is
exactly: *the transcript `(ω(Q_i))` is simulable from `N` alone* — i.e. `(ω(Q_i)) ⊥ (p,q) | 𝒢`. Since
`ω = ω_{≤T}` (simulable from `𝒢`) `+ ω_{>T}`, that conclusion **is** EH. **EH ≈ the conclusion**, not an
independent reduction.

Contrast the polynomial stack, which is **not** circular: there, residue-measurability (a *consequence of
polynomiality*, `gcc.md` Lemma 1.2) reduced "`ω(f(N)) ⊥ (p,q) | 𝒢`" to statements about **prime
distribution** — GRH/BV/Erdős–Kac — which are pre-existing facts of analytic number theory with **no
reference to the oracle**. The blindness was *derived*. For an unstructured circuit (digit reversal, mid-bit
scramble) residue-measurability is gone (the note concedes this, §0), so there is no reduction to a
prime-distribution fact — EH simply *posits* the blindness. Assuming "ω of arbitrary circuit outputs looks
`(p,q)`-independent" is assuming the oracle is useless.

Therefore the framings that EH is "the general-query analogue of H3, **not a new kind of hypothesis**"
(§2.1) and "a **strictly weaker**, query-form-free analytic input" (§Intro) **overclaim**. H3 (Erdős–Kac
for `f(pq)` in sub-bands) is an oracle-free statement about the ω-distribution of an arithmetic sequence,
from which blindness is *derived* via residue-measurability; EH for unstructured circuits is the blindness
itself, with no derivation. The note does partly concede this (§6 open #1: "EH for unstructured
digit-scramble circuits is **not** reducible to GRH/BV/EK… a new-domain equidistribution hypothesis"), which
is the honest line — but it is buried under headline claims that the gap is "closed" and EH is "the same
kind as H3."

### §4 "adaptive general queries = identical OCC gap, no new hole" — **OVERCLAIMED (rests on an EH-flavored genericity assumption)**
Floor division gives a primitive polynomials lack: `⌊N/a⌋ = q` exactly when `a = p`, a factor-marking
needle. §4 argues this needle "has no pointer" (`ω(⌊N/a⌋)` is erratic, with no gradient toward `a=p`), so
adaptive floor search can't localize `p` faster than exhaustive, hence reduces to the *same* OCC clause.
This is plausible, but "`ω(⌊N/a⌋)` is a generic integer's ω with no informative trend in `|a−p|`" is itself
an **unproved genericity assumption of the same flavor as EH** — not a reduction to the *identical* OCC
clause. Labeled `[analysis]`, which is honest about its status, but "opens **no new gap**" is stated too
strongly: floor adaptivity is a new primitive whose harmlessness is conjectured, not reduced to the existing
clause.

### Honest scope — what the note actually establishes
- **Structured general queries** (floor, isqrt, Beatty, bit-masks): **reduced to the polynomial theorem +
  residue witnesses** — genuine progress, modulo the same H1–H3. ✓
- **The algebraic spine**: form-free and unconditional for *all* general queries. ✓
- **Fully general (unstructured) queries**: **still open.** EH ≈ the conclusion, so "closed modulo EH" is
  relabeling the open problem, not closing it.
- The §6 upgrade from "*open for general-integer queries*" to "*proved for general-integer queries,
  non-adaptive, modulo EH*" is therefore **honest only if EH's near-equivalence to the conclusion is stated
  in the same breath.** As written ("closes most of that gap") it overstates. **Recommendation:** restate as
  "*structured general queries are reduced to the polynomial theorem; the spine is form-free and
  unconditional; fully general/unstructured queries remain open, with EH essentially a restatement of the
  desired blindness, not an independent analytic input.*"

**Net on PR #33:** the spine-is-form-free observation and the structured-family reductions are a real,
correct contribution that genuinely shrinks the H0 gap. But the note does **not** "close most of" the
general-query gap: the part that was actually open (non-polynomial, non-floor-structured queries) is
"closed" only by a hypothesis (EH) that is tantamount to the conclusion. The coordinator's read is correct.

## `work/lattice-hatch4.md` — **SOUND; exemplary methodology**
Claim: Coppersmith/LLL/Schnorr lattice reduction is not hatch 4 — it collapses to hatch 1 (small-root =
factor) + magnitude + congruence. Verdict **SOUND**, and the empirical discipline is the best in the set:
- **Out-of-sample transfer, not in-sample CV**, as the honest metric — and a **negative control** (L1b, a
  provably ω-blind fixed lattice row-scaled by powers of `N`) that reads *identically* to L1a in-sample,
  decisively exposing the in-sample 0.56–0.63 as overfitting. This is exactly the right way to kill a
  spurious AUC, and most docs in this project don't do it.
- A **positive control** (plant factor high-bits → recovers the factor 60/60) showing the *only* working
  route is hatch 1.
- A genuine **numerical-trap** disclosure (fpylll double-precision GSO silently corrupts profiles above
  ~500-bit determinants; mpfr-400 required) — a real, non-obvious pitfall.

One qualification: §3(d)'s "**shape-deviation ⟺ short vector below GSA ⟺ small root ⟺ a divisor**" is a
**heuristic/structural argument, not a theorem** — the reverse direction (any ω-dependent shape deviation
*must* come from a divisor in the tuned window) is asserted, not proved. It is honestly placed under "the
theoretical argument" and **not** tagged `[proved]`, and it is backed by the held-out-null experiment, so
this is fine — but §3(d) calling it "The general principle" and §5 saying lattice reduction is "closed, with
… a mechanism" slightly overstate a heuristic. And the §5 "barrier **tight** at ω" / "covers **every** known
classical primitive" lines inherit the round-5 caveat: "tight" is relative to the *named* hatches, and the
lattice result is empirical+heuristic, not a theorem like the (also-sketch) Thm G. No new error; recommend
the one-word hedge on "principle."

### Label fixes (this PR)
1. `general-queries.md` §2/§6: note that EH is, for the unstructured case, essentially equivalent to the
   conclusion (not an independent reduction like H3); the honest status is structured-closed /
   unstructured-open. §4's "no new gap" rests on an unproved genericity assumption.
2. `lattice-hatch4.md` §3(d): note the "⟺ … ⟺ factor" chain is a heuristic (empirically supported), not a
   proved theorem.

*Addendum audited at `main` = `dc94fd4`; `general_probe.py` Mode B re-run (800 samples), consistent with
the doc. `lattice_probe.py` not re-run (needs `fpylll`); methodology and controls inspected and sound.*

---

# Addendum (round 8) — `work/adaptive-schedule.md` (PR #37) and `work/additive-functional.md` (PR #36)

Audited at `main` = `4e5d618`. `adaptive-schedule.md` claims to discharge the OCC adaptive-schedule clause —
the gap everything else in the program reduced to — so it gets the hardest scrutiny. Both docs are honest in
tone (adaptive-schedule explicitly reads this report and avoids the MI/EH traps). Each has exactly the issue
the coordinator flagged.

## `work/adaptive-schedule.md` — Theorem 1 SOUND; the true-primes "no new hypothesis" OVERCLAIMS

### Theorem 1 (hybrid reduction) — `[proved, unconditional]` → **SOUND, genuine progress**
The `t`-step GGM hybrid correctly localizes adaptivity into `t` single-step comparisons `δ_j`, and the proof
(telescoping with the prefix answered by `S` in both `H_{j-1}`, `H_j`) is right. It also correctly diagnoses
and repairs a real hole: `consistency-gate.md` Cor 2's "general → generic via a fixed incidence map `M`" is
**non-adaptive only** (against an adaptive adversary the real-world and simulated query integers differ, so
there is no single `M`). The hybrid is the right tool for that hole. No objection.

### Lemma 2(a) (CRT conditioning) — `[proved, model]` → **SOUND in the model; and it does survive ω-answer histories (coordinator's check 2, answered)**
In the CRT/uniform-prime model, `N mod r` (fresh `r`) is independent of residues at moduli coprime to `r`,
so a fresh atom's divisibility is the baseline `|E(r)|/r`. Correct. **Coordinator's check 2 — does this hold
when the history includes ω-answers, not just residues? In the model, yes**, and for a reason worth stating
explicitly: in the hybrid the prefix is answered by the *simulator* `S`, whose answers are (the real residue
structure of `N`, via the coprime base `S` computes from the true `Q_i=f_i(N)`) **plus independent sampling
noise** `\hatω`. A fresh `N mod r` is CRT-independent of the first and plain-independent of the second, so
conditioning on the ω-answer history reduces to conditioning on residues + noise, and Lemma 2(a) applies.
**Presentational gap:** Lemma 2 is *stated* as conditioning on residues `{N mod a_i}`, but the hybrid
conditions on the full answer history; the doc should state Lemma 2 over the answer history and note the
`\hatω` are independent noise. (Substantively fine in the model.)

### **Finding — Lemma 2(b) / Theorem 3 / Corollary 4 overclaim for TRUE PRIMES (coordinator's check 1)**
The coordinator asked whether the single-query, fixed-history advantage bound is proved **uniformly over
histories an adversary can steer**, for true primes. **It is not, and the "no new hypothesis" framing
overstates.** Two points the "fix the history ⇒ non-adaptive" move glosses:

1. **Fixing the history does not make `Q_j` `N`-independent.** Given the realized prefix, `A` still computes
   `Q_j = f_j(N)` with `f_j` *selected by* the prefix; over the conditioning set `{N : history = h}`, `Q_j`
   still ranges with `N`. So `δ_j` is `TV` over `N | h` of [true `ω(f_j(N))` vs sampled], i.e. it needs
   blindness/Erdős–Kac for the **adaptively-selected** polynomial `f_j` over `N` restricted to the
   history's residue classes and sub-bands. The sequence `{f_j(N)}` is **not fixed** — `f_j` depends on `N`
   through `h` — so fixed-sequence EK/BV (H3) does not directly apply. "`δ_j` is a non-adaptive quantity
   (one query, fixed history)" is the precise overstatement.

2. **The conditioning is a poly(n), adaptively-chosen residue set — not gcc.md Thm 1's small-residue
   conditioning.** Lemma 2(b) says the true-prime baseline holds conditioned on the history "modulo exactly
   `gcc.md` Thm 1's inputs, not new ones." But `gcc.md` Thm 1 conditions on `p mod m` for **small, fixed**
   `m`; here the conditioning is on a **poly(n)-size, `ω`-answer-dependent** residue history, and BV is an
   *average-over-moduli* statement whose survival under an adversarial poly(n) conditioning (and for an
   adaptively-selected value sequence) is **strictly stronger** than non-adaptive BV/EK. §3's "the hybrid
   adds nothing to the conditionality" and Cor 4's "OCC open #2 collapses into open #1 with no new
   hypothesis" are therefore **true in the CRT model** (Lemma 2a is exact per-history) but **overclaimed for
   true primes**: there the collapse is into a *strengthened* open #1 — the analytic stack required to hold
   **uniformly over adaptive poly(n) conditionings / adaptively-selected value sequences**, not the bare
   non-adaptive stack.

So the honest statement: **Theorem 1 (the algebraic/combinatorial reduction of adaptivity) is real and
unconditional; adaptivity genuinely collapses in the CRT model.** For true primes, the adaptive clause does
**not** reduce to the existing `{GRH,BV,EK}` with no new hypothesis — adaptivity reappears as a *uniformity*
demand on those inputs (BV/EK along adversarially-conditioned sub-progressions and adaptively-chosen
sequences), which this note does not establish and which `gcc.md`'s adaptive-full-law line also quietly
folded into its CRT-model/GRH statement. **Recommendation:** relabel Cor 4 as "collapses in the CRT model;
for true primes, into a strengthened (uniform-over-adaptive-conditioning) analytic input." The genuine
contribution — the hybrid dissolves the *algebraic* adaptivity — stands and is worth keeping front and
centre.

### Scope honesty (good) and numerics
The doc is commendably honest elsewhere: it declines to discharge the unstructured/EH case (adopting my
round-7 finding), avoids MI-from-mean (adopting my Cor 4.2 finding), and §4.1's "RED-only adaptivity is dead
unconditionally" (`δ_j = 0` because residues are cheaply simulable) is **sound** and a nice clarification.
The §6 numerics test only the mean/divisibility-rate channel and are labelled as such. (Probe not re-run;
it is a CRT-mechanism demo that does not bear on the true-primes gap above, by the doc's own §5.)

## `work/additive-functional.md` — §1–3 SOUND; Theorem 3 conclusion correct but MIS-CITES Müllner

### §1 (no-free-lunch), §2 (additive fork), §3 — **SOUND, honest, modest**
"Poly additive-in-primes functional `≈ c·ω` ≡ `ω∈P`" (Cauchy/free-abelian framing) is correct; the 2×2 fork
is a reasonable `[proof sketch]`; the arithmetic-derivative witness is correct (`N' = N·Σ a_p/p =
N(1/p+1/q) = p+q` for squarefree `pq`), cleanly killing the `1/p`-weight route. Honestly scoped ("no
algorithm").

### §4.2 Theorem 3 (`Ω` not `k`-regular) — **conclusion CORRECT, proof mis-cites Müllner (coordinator's check)**
The chain `Ω` `k`-regular ⟹ `Ω mod 2` `k`-automatic (Allouche–Shallit) ⟹ `λ = (−1)^Ω` `k`-automatic is
fine. The last step invokes *"Müllner's theorem (Sarnak for automatic sequences): every automatic `a` has
`(1/x)Σ a(n)λ(n) → 0`"* and takes `a = λ` to get `(1/x)Σ λ² = 1 ↛ 0`. **But Müllner's theorem / Sarnak's
conjecture is orthogonality to the MÖBIUS function `μ`, not Liouville `λ`.** The proof as written needs
automatic-`⊥`-`λ`, a *different* statement (true, but not "Müllner's theorem"). **Clean fix using the actual
cited theorem:** apply Müllner (`μ`) to `a = λ` (automatic by assumption): `(1/x)Σ λ(n)μ(n) → 0`. But
`λμ = 1` on squarefree `n` and `0` otherwise, so `(1/x)Σ λμ → 6/π² ≠ 0` — contradiction, using only the
`μ`-theorem and squarefree density. **Recommendation:** replace `Σλ² = 1` with `Σλμ → 6/π²` (or cite the
Liouville-orthogonality result explicitly rather than attributing it to Müllner). The theorem stands; this
is a citation/step precision fix. The `ω` case honestly flags its dependence on the automatic-multiplicative
classification (Klurman–Kurlberg).

### §4.1 (`k`-kernel rank blow-up) / §4.3 — **honest, diagnostic**; correctly not oversold (weaker than
Green on a different axis). Fine.

### Label fixes (this PR)
1. `adaptive-schedule.md` Cor 4 / §3: note the CRT-model vs true-primes distinction — the collapse of OCC
   open #2 into #1 is exact only in the model; for true primes it folds in a *strengthened* analytic input
   (uniform over adaptive conditionings / adaptively-selected sequences).
2. `additive-functional.md` §4.2: note Müllner is `μ`-orthogonality; give the `Σλμ → 6/π²` fix.

*Addendum audited at `main` = `4e5d618`. Probes not re-run (CRT-mechanism / diagnostic, not bearing on the
findings); methodology inspected and consistent with earlier rounds.*

---

## Round 10 addendum — the GRH proof discharges H1 (external event, 2026-11-30)

**Event.** Levent Alpöge, working with Anthropic's Claude, announced (20 Nov 2026) a proof of
the Riemann Hypothesis **and of the Generalized Riemann Hypothesis for Dirichlet
$L$-functions**. It is a Lean formal development (≈17 M lines, 175,187 files), independently
machine-checked (M. Rubinstein, Waterloo, 21 & 26 Nov; A. Sutherland, MIT; E. Arledge; the
`nanoda` kernel; compact re-proof by L. Sernau et al., Anthropic, 25 Nov). Status: Lean-
verified and holding up across independent re-checks; **not yet journal-peer-reviewed** (the
human-readable drafts rest on the Lean proof).

**Label audit — what this changes, and what it does not.**

1. **H1 ("GRH for a single large modulus") is discharged — verified, not over-claimed.** Across
   `consistency-gate.md` (H1), `gcc.md` (§2.1 giant-factor stratum), `gcc-archimedean.md`
   ($\le4d$-bit full-law), and `adaptive-schedule.md`, every H1 invocation is *literally*
   "effective equidistribution of primes in APs to one modulus $r$ ($r\le N^{1/2-\epsilon}$)."
   That is the Dirichlet-$L$ form of GRH — **exactly** what Alpöge proved. The discharge is
   sound; no file invokes GRH in a form stronger than Dirichlet-$L$ GRH for its H1.

2. **H2 (Bombieri–Vinogradov) was already a theorem** — unchanged.

3. **H3 (Erdős–Kac-in-sub-bands) is NOT a GRH consequence and remains conditional.** It is a
   distributional CLT-type law for $\omega$ over restricted bands / polynomial-value arguments,
   independent of the zero-free region. **Do not let "GRH proved" promote H3.** The
   bare-$\omega$-oracle separation (polynomial + structured) is now **[conditional: H3 alone]**.

4. **Adaptive case — the strengthening is EK-only, no "GRH stronger than GRH" (precision check,
   confirming `adaptive-schedule.md`'s new banner).** The round-8 correction required the inputs
   uniform over adaptive conditionings. Its GRH coordinate is covered *without* strengthening:
   Alpöge's GRH is for all Dirichlet characters, and Lemma 2 (CRT-conditioning) keeps each
   conditioned event a single-modulus AP, so plain GRH applies. The residual strengthening is
   confined to EK (uniform over adaptively-selected sequences). `adaptive-schedule.md`'s claim
   that the GRH part needs no strengthening is **CORRECT**.

5. **Scope caveat — do NOT over-read (GAP to guard against).** Alpöge covers **Dirichlet**
   $L$-functions only. The class-group / real-quadratic background citations
   (`classgroup.md` Hafner–McCurley subexp class group; `round7-hatch4.md` regulator
   subexponentiality) invoke GRH for **Hecke/Dedekind** $L$-functions of number fields — **not
   covered**. They are background on the hardness of computing $h,R_N$, not project results, and
   nothing in the barrier map depends on them being open (the hatch-4 closures rest on $R_N$
   being exponential-length, not on any GRH); so no relabel is warranted there, but do not claim
   those became unconditional.

6. **`known.md` / SYNTHESIS §2 squarefree testing:** the GRH-conditional subexponential bound
   (Booker–Hiary–Keating) becomes unconditional insofar as its GRH is Dirichlet-form, but is
   **still super-polynomial** — "not known in P" status unchanged.

**Net verdict.** The reclassification in SYNTHESIS.md (status callout, §4.3, §4.5, §6, §7, §8)
is **sound and not over-claimed**: H1 and H2 are theorems; the separation's analytic content is
now exactly **Erdős–Kac-in-sub-bands** (plus its uniform-over-histories form for the adaptive
case); the unstructured-query gap and the $c\cdot\omega$ cell are untouched (neither was a GRH
question).

*Addendum written at `main` = `41c3c97`. No probes bear on this (external mathematical event);
GRH scope and verification status confirmed from the sources cited in SYNTHESIS.md's footer.*
