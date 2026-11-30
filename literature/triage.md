# Idea Triage — Prior-Art Classification

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Novelty verdicts for claims the audit withdrew (the three-hatch model, OCC and Theorem R, the GCC/consistency-gate separation, the adaptive "dissolution", the additive fork, the integer-lift and log barriers) are moot. Verdicts that call a direction a KNOWN *barrier* should be re-checked against the checklist before they are used to reject an idea. The finite-state result (ω, Ω not k-regular) is prior art: Coons 2010, Thm 3.4.

**Maintained by:** the novelty-checker / literature-scout thread.
**Scope:** every idea in `ideas/analytic.md` (branch `claude/project-thread-lbo1ck`),
`ideas/fourier.md` (`claude/project-thread-frpajc`), and `ideas/algebraic.md`
(`claude/project-thread-y1e75b`), classified against [`literature/known.md`](known.md).

**Verdict scale**

- **KNOWN** — established result, folklore, or a documented barrier. Cite it; don't re-derive. Not novel.
- **PARTIAL** — the mechanism and/or its obstruction is documented, but a specific sub-question or framing is genuinely open or under-explored. Worth scoped effort, mostly to extract a clean lemma.
- **NOVEL(asp)** — no prior art found for the *specific* mechanism. Almost all of these are **novel aspirations whose obstruction is already known**: the hoped-for object isn't ruled out, but nobody has built it and the reason it's hard is on the map. These are the moonshots, not free wins.

> **Headline for the solver threads.** Across all three files the ideas collapse
> into ~11 recurring clusters (§2). Only **four** carry a specific reason to
> possibly dodge the known walls (§3): a factor-*rank* (not magnitude) invariant,
> a genuinely new reciprocity, the Ramanujan–Fourier/heavy-autocorrelation
> target, and the open **counting-oracle vs factoring** separation. Everything
> else is KNOWN or a KNOWN barrier — valuable as calibration and as clean
> "route X = factoring" lemmas, but not a path to P.

---

## 1. Verdict summary (all ideas)

| File · idea | Target | Verdict | Matches / prior art (known.md §) |
|---|---|---|---|
| **analytic.md** | | | |
| 1 Dirichlet/Mellin pointwise | Ω | KNOWN | Perron = averages, "Wall A" (§5.2) |
| 2 LLL/PSLQ on log N | Ω,ω | KNOWN | trial division in disguise; smooth-part only (§2, §7.2) |
| 3 Baker linear forms (precision lemma) | — | KNOWN | correct lemma; verification ≠ discovery |
| 4 Ramanujan-sum detection | ω | KNOWN(signal/noise) | §5.1–5.2; cancellation ≈ signal |
| 5 **Factor-sensitive reciprocity sum** | ω,Ω | **NOVEL(asp)** | no ω-sensitive reciprocity known (§3.1) — moonshot |
| 6 Idempotent/sqrt-1 Gauss-sum count | ω | KNOWN | collapses to divisor sum = factoring (§2, §8) |
| 7 Liouville λ parity bit | Ω mod 2 | KNOWN(hard) | believed factoring-hard; Sarnak/Green (§5.3, §6) |
| 8 Theta/modular descent "AGM" | ω,Ω | **NOVEL(asp)** | no divisor-lowering modular symmetry known — moonshot |
| 9 Smoothness peel + cofactor | ω,Ω | KNOWN | = ECM + AKS + Bernstein (§2); partial, not worst-case |
| 10 **Rank/spectral read (ω = #maximal ideals)** | ω | **PARTIAL** | rank *type* survives CRT; no log-sized matrix known (§8) |
| 11 Hurwitz-ζ / L conductor | ω | KNOWN | = φ(N), factoring-equivalent (§3.2) |
| 12 Normal-order ruler | — | KNOWN | Hardy–Ramanujan/Erdős–Kac (§5.1); diagnostic |
| 13 Completely-mult. root-of-unity reframing | Ω mod m | PARTIAL | clean reframing; m=2 is λ (known hard) (§5.3) |
| **fourier.md** | | | |
| 1 Quadratic Gauss-sum sqrt-1 count | ω | KNOWN | = analytic 6; divisor-sum collapse (§2) |
| 2 **Ramanujan–Fourier series for ω** | ω,Ω | **PARTIAL** | expansions are averaged theory; no pointwise poly eval (§5.1–5.2) |
| 3 Unitary Cayley graph spectrum | ω | KNOWN | moment-2 = φ(N) (§3.2) |
| 4 Sparse-FFT of units indicator | ω | KNOWN | peak locations = divisors = factoring (§2) |
| 5 Jacobi-character spectral rank | ω | KNOWN | cheap quad. chars span O(1) rank (§3.2) |
| 6 Jacobi Gauss-sum conductor (squarefree) | ω | KNOWN | pure Gauss sum blind (N mod 4); squarefree open (§9) |
| 7 Declassicalized Shor period | ω | KNOWN | needs period-many samples; Shor's wall (§4) |
| 8 x↦x² functional-graph trace | ω | KNOWN | root-count mod composite ≈ factoring (§2) |
| 9 Mellin from local Euler factor | ω | KNOWN | = analytic 1/11 (§5.2, §3.2) |
| 10 Boolean/Walsh spectrum of ω(bits) | — | PARTIAL | hardness *diagnostic*; ties to Green AC⁰ (§6) |
| 11 Modular-form coefficient probe | ω | KNOWN | σ-type data; extraction needs factoring (§3.2) |
| 12 **Heavy autocorrelation → 2^ω** | ω | **PARTIAL** | the one "heavy + 2^ω-sensitive" open target (§8) |
| 13 Cheap-character subgroup (meta-lemma) | — | PARTIAL | likely rank O(1); publishable negative lemma (§3.2) |
| 14 Gcd-graph spectral-gap threshold | ω | KNOWN | band-count = divisor structure (§3.2) |
| **algebraic.md** | | | |
| A1 Count sqrt-1 analytically | ω | KNOWN | = analytic 6 / fourier 1 (§2) |
| A2 sqrt-1 point-count / zeta | ω | PARTIAL | *count-oracle ⇒ factor?* open (§8; see §3.4) |
| A3 Order-2 part via random elements | ω | KNOWN | informative sample = Miller–Rabin witness = factor |
| A4 **AKS/Frobenius fixed space** | ω,Ω | **PARTIAL** | splitting reads orders mod r, not ω directly (§3.3) |
| A5 QR density via Jacobi | ω | KNOWN(hard) | = Quadratic Residuosity Problem (crypto-hard) |
| B1 LLL exponent recovery | ω,Ω | KNOWN | = analytic 2 (§2, §7) |
| B2 Perron pointwise | Ω | KNOWN | = analytic 1 (§5.2) |
| B3 Local zeta / valuation spectrum | Ω | KNOWN | localizing = knowing primes (§2) |
| C1 Smooth-peel + prime-power cofactor | ω,Ω | KNOWN | = analytic 9; real partial algorithm (§2) |
| C2 **SEMIPRIME ∈ P wedge** | ω | **PARTIAL** | open; no reduction either way (§8; see §3.4) |
| C3 φ/λ reduction (implication map) | ω | KNOWN | Miller/BMS; factor⇒ω easy, converse open (§3.2, §8) |
| C4 Squarefreeness sub-target | Ω−ω | KNOWN(open) | squarefree testing open (§9) |
| D1 λ/μ parity hardness dossier | Ω mod 2 | KNOWN | = analytic 7; Sarnak/Chowla/Green (§5.3, §6) |
| D2 Ω not NP-hard (placement) | meta | KNOWN | factoring ∈ NP∩coNP∩BQP (§4, §8) |
| D3 Relativization/oracle barrier | meta | PARTIAL | reductions are non-relativizing; proof-technique guidance |

---

## 2. Cross-file duplicates (dedupe map)

The three files independently rediscover the same mechanisms. Treat each cluster
as **one** work item, not three. Clusters, with the canonical/clearest write-up first:

1. **2^ω idempotent / √1-count via character sums** → **analytic 6** = fourier 1 = algebraic A1 (and A2, A3 are the same object as an oracle/sampling question). *Collapses to a divisor sum; a witness factors.* KNOWN.
2. **Dirichlet-series / Perron / Mellin pointwise extraction** → **analytic 1** = fourier 9 = algebraic B2. KNOWN "Wall A" (§5.2).
3. **Integer-relation (LLL/PSLQ) on log N** → **algebraic B1** = analytic 2. KNOWN; resolves only the smooth part (= C1).
4. **Smoothness-peel + prime-power cofactor** → **algebraic C1** = analytic 9. KNOWN partial algorithm (ECM+AKS+Bernstein).
5. **φ / σ / λ = factoring** → **algebraic C3** = analytic 11 (and fourier 3's moment-2 = φ). KNOWN (§3.2).
6. **Liouville/Möbius parity bit is hard** → **algebraic D1** = analytic 7 = fourier 10(parity). KNOWN (§5.3, §6).
7. **gcd/unitary-Cayley graph spectrum** → **fourier 3** = fourier 14 (threshold variant). KNOWN collapse to φ/divisors.
8. **Ramanujan-sum / Ramanujan–Fourier expansion** → **fourier 2** = analytic 4. PARTIAL.
9. **Reciprocity for a factor-count-sensitive exponential sum** → **analytic 5** = fourier 6 (conductor variant). NOVEL(asp) / moonshot.
10. **Rank-not-magnitude spectral read of ℤ/Nℤ** → **analytic 10** (= the structural hope behind fourier 3/5, algebraic A4). PARTIAL — the most interesting invariant *type*.
11. **Theta / modular-form route** → **analytic 8** (descent moonshot, NOVEL-asp) vs **fourier 11** (form coefficients → σ data, KNOWN collapse). *Not the same* — keep separate.

**Normal-order / Boolean-spectrum / complexity-placement diagnostics** (analytic 12, fourier 10, algebraic D2/D3) are not algorithms; they're the shared "is it even in P / how hard" instrumentation. Run once for the whole team.

---

## 3. The four priority workstreams — prior art

### 3.1 Reciprocity exponential sums  (analytic 5, fourier 6)

**The hope.** Generalize the Jacobi-symbol / quadratic-Gauss-sum precedent — both
poly(log N) with *no* factoring, via reciprocity — to an exponential sum
`F(N)=Σ_x e(φ(x)/N)` that is simultaneously (i) reciprocity-reducible and (ii)
sensitive to ω(N)/Ω(N).

**Prior-art verdict: NOVEL(asp), obstruction KNOWN.** No exponential sum with a
reciprocity law is known to encode the number of prime factors. Every poly-time
"reciprocity-reachable" sum we have is **blind to ω**:
- Quadratic Gauss sum `Σ_x e(x²/N)` has `|G|=√N` always; its phase depends only
  on `N mod 4` (idea files flag this correctly — this is a **[C]** collapse).
- Jacobi symbol is a single order-2 character; the ω-many independent quadratic
  characters are the `(·/d)` for `d|N`, naming one needs a divisor (fourier 5).

**Why the obstruction is real (and essentially provable).** CRT-multiplicativity
forces `F(N)=∏_{p^a‖N} F_local(p^a)`. The number of factors of a product is **not
recoverable from a single complex scalar** (magnitude or phase) — a product of
two numbers and a product of three can have identical modulus. See known.md §7
dead-ends #1/#4 and §3.2 (counting square roots mod N is itself not known easier
than factoring, per Bach).

**The one refinement that isn't dead:** make the invariant a **rank/determinant,
not a scalar** — see §3.3/analytic 10. A determinant whose size grows with the
number of CRT blocks *could* survive multiplicativity where a magnitude cannot.
**Guidance:** fold analytic 5 into the rank program; a pure scalar-magnitude
regression (idea 5's first experiment) is worth one afternoon as calibration but
is expected to return only the `N mod small` dependence.

### 3.2 Ramanujan–Fourier / heavy autocorrelation  (fourier 2, fourier 12, analytic 4)

**The hope.** A finite/fast-truncating exact identity `ω(N)=Σ_{q≤Q} a_q c_q(N)`
with `Q=poly(log N)` and cheap Ramanujan-sum terms `c_q(N)` (each needs only
`gcd(q,N)`); or a single autocorrelation value that equals `2^ω(N)` and is
samplable (density ≥ 1/poly).

**Prior-art verdict: PARTIAL.** Ramanujan expansions of arithmetic functions are
a **well-developed classical theory** (Ramanujan 1918, *On certain
trigonometrical sums…*; Carmichael; Wintner; Delange; Hildebrand), and the area
is still active (e.g. Cohen–Ramanujan expansions; *On Ramanujan expansions and
primes in AP*, [arXiv:2204.01581](https://arxiv.org/abs/2204.01581)). **Key
facts for classification:**
- These expansions are **mean-value / averaged** objects (valid in a Cesàro or
  mean-square sense), *not* pointwise evaluators. They deliver `(1/x)Σ_{n≤x}f(n)`
  behavior, which is known.md **Wall A** again (§5.1–5.2).
- For `ω`/`Ω` specifically I found **no** exact finite pointwise Ramanujan
  expansion in the literature; the known expansions with cheap `c_q` are for
  bounded/averaged functions, and `ω` is unbounded (normal order `log log N`).
- The coefficients `a_q` for a would-be ω-expansion carry **prime-indicator
  data** — exactly the smuggling the idea file's own experiment is designed to
  catch ("if `a_q ≈ (1/q)·prime indicator`, red flag").

**Verdict detail.** fourier 12 (heavy, density-≥1/poly autocorrelation that is
`2^ω`-sensitive) is, together with fourier 2, the **least-trapped** spectral
target in the whole corpus — the clean `2^ω` statistics are all low-density
(**[S]**, exponential samples) *or* collapse to φ (**[F]**); an object that is
both heavy and `2^ω`-sensitive would be a real advance. **No prior art rules it
out**, but none builds it either. Scope the solver to: (a) treat the expansion as
averaged and prove the truncation error can't be rounded to the integer ω(N)
(expected), *or* (b) exhibit a heavy `2^ω`-sensitive functional (breakthrough).

### 3.3 AKS / Frobenius fixed space  (algebraic A4, analytic 10)

**The hope.** AKS certifies ω=Ω=1 via `(X+a)^N ≡ X^N+a` in `(ℤ/N)[X]/(X^r−1)`.
For composite N the ring splits by CRT into blocks; read ω from a basis-free
invariant of Frobenius `X↦X^N` (fixed-space dimension, char. poly., trace).

**Prior-art verdict: PARTIAL, obstruction KNOWN and essentially provable.**
- The AKS/Agrawal–Biswas line **stays at primality**; no published generalization
  counts prime factors. (Agrawal–Biswas randomized primality test; modification
  in [arXiv:1810.09651](https://arxiv.org/abs/1810.09651) — still a primality
  test, not a counter.)
- **Why the fixed-space dimension does not cleanly give ω:** for squarefree
  `N=∏p_i`, CRT gives `(ℤ/N)[X]/(X^r−1) ≅ ∏_i 𝔽_{p_i}[X]/(X^r−1)`, and on each
  block the Frobenius `X↦X^N` acts via `N mod` the order structure. The
  fixed-space dimension of block `i` is the number of `(mult-by-N)`-orbits on
  `ℤ/r`, i.e. it is governed by the **multiplicative orders of `p_i` mod `r`**,
  *not* by a plain "one per prime" count. Two primes in the same order-class mod
  `r` contribute identically and are conflated; separating the blocks to recover
  the number of *distinct* primes is exactly exhibiting the CRT idempotents =
  **factoring**. This is the same wall that stops AKS from counting past 1.

**Guidance.** A4 is worth coding (cheap, and the coordinator prioritized it) but
as a **barrier-confirmation / lemma-extraction** task, not an expected algorithm:
the clean deliverable is a theorem "reading the block count of `(ℤ/N)[X]/(X^r−1)`
without idempotents ⇒ factoring," plus an empirical check of whether
`dim Fix(X↦X^N)` ever tracks ω for a nontrivial family of `(N,r)` (predict: it
tracks the order-pattern, not ω). This is the **rank/structural** invariant type
(analytic 10) in its most concrete form — the single best place to test whether
a *rank* escapes the scalar-collapse of §3.1.

### 3.4 Conditional hardness — does an ω/Ω oracle factor?  (algebraic C2, A2, A3; analytic 7)

**This is the sharpest result of the triage, and it favors the project.**

**What the oracle-factoring literature actually proves.** Every known reduction
"oracle ⇒ poly-time factoring" uses an oracle that reveals **multiplicative
structure**, never a bare count of prime factors:
- **Euler φ** ⇒ factor: Miller 1976 (under ERH); Shoup unconditional but
  probabilistic. *(known.md §3.2)*
- **Sum of divisors σ** ⇒ randomized factor: Bach–Miller–Shallit 1986.
- **Carmichael λ, the order oracle `ord_N(a)`, and σ** ⇒ deterministic factoring
  (for squarefree N, under size conditions): Morain–Renault–Smith, *Deterministic
  factoring with oracles*, [arXiv:1802.08444](https://arxiv.org/abs/1802.08444)
  (2018). Also: Long (orders ≡ factoring, randomized); Zrałek (almost all N from φ,
  deterministic).
- **Elliptic-curve point-count oracle** ⇒ deterministic factoring of almost all
  squarefree N: Dąbrowski–Pomykała–Shparlinski, *On oracle factoring of integers*,
  [arXiv:1912.00345](https://arxiv.org/abs/1912.00345) (2019).
- **Oracle complexity** generally: Maurer, *On the oracle complexity of factoring
  integers*, Comput. Complexity **5** (1996), 237–247; Coppersmith.

**The gap this leaves (the opening).** **No result in this literature uses an
oracle for `Ω(N)`, `ω(N)`, or the number of divisors `d(N)`.** A bare *count* is
information-theoretically far weaker than φ/σ/λ/order/point-count: "N has exactly
two prime factors" names none of them. So:
- **"ω-oracle (or Ω-, or d-oracle) ⇒ factoring" is OPEN and essentially
  untouched.** Classify any such reduction attempt (C2, A2) as a **genuinely open
  research question**, not folklore — and a valuable one: a *no* (counts are
  strictly weaker) would be evidence the project's target sits below factoring;
  a *yes* would collapse it onto factoring.
- **Witness vs count — a correction for the solver.** A *witness* square root of 1
  other than ±1 factors N instantly (classical; Miller–Rabin). A *count* `2^ω`
  does **not** obviously yield a witness. algebraic A2's parenthetical "(Guess:
  yes via a self-reduction over `#{x:x²≡a}`)" conflates the two: a self-reduction
  that *counts roots of `x²≡a` for arbitrary a* is much more than the bare `2^ω`
  count (it's closer to a QR-counting oracle, cf. A5 = Quadratic Residuosity). The
  open question is specifically about the **bare count** oracle. Keep that
  distinction central.
- **SEMIPRIME ∈ P (C2)** is the right minimal wedge: recognizing `ω(N)=2` in
  poly(log N) is open, with **no reduction known either way** to factoring
  (known.md §8). It is *the* smallest open instance.
- **analytic 7 / D1 (λ,μ parity):** computing `Ω(N) mod 2` (= Liouville) pointwise
  in P is open and tied to Sarnak/Chowla; proven AC⁰ barriers exist (Green,
  known.md §6). Pointwise `μ`/`λ` ∈ P is *believed* as hard as factoring but, note,
  **also not proven to imply factoring** — same gap as the count oracle.

**Deliverable this unlocks:** the implication map algebraic C3/D-group wants should
be drawn with the arrows labeled by this evidence — `FACTOR → {φ,σ,λ,ord,
point-count} → FACTOR` are **closed cycles** (equivalences), while
`{ω,Ω,d,SEMIPRIME,μ-parity} → FACTOR` are all **open** arrows. That asymmetry is
the project's central structural fact.

---

## 4. What's genuinely worth the solvers' time

Ranked, with the honest expectation:

1. **§3.4 — the counting-oracle separation.** Highest value *and* most tractable
   as a theory question. Attempt both directions of "bare `Ω`/`ω`/`SEMIPRIME`
   oracle ⇄ factoring." Any rigorous answer is a real result; the literature
   leaves it wide open. (algebraic C2, A2, C3, D-group.)
2. **§3.3 — A4 Frobenius fixed space**, run as rank-invariant + barrier-lemma.
   The best concrete test of whether a *rank* (not scalar) escapes CRT collapse.
3. **§3.2 — fourier 2/12**, the only not-provably-trapped spectral target; scope
   to "prove the averaged expansion can't round to ω" OR "find a heavy
   `2^ω`-sensitive functional."
4. **§3.1 — analytic 5**, but only folded into the rank program (2); a bare
   scalar-magnitude regression is calibration, not a bet.

**Run-once infrastructure (not a bet, do first):** the normal-order evaluation
harness (analytic 12 — always report `S(N) − log log N` vs truth) and the
Boolean/Walsh hardness diagnostic (fourier 10), which feed the "is it in P?"
question and connect to the Green AC⁰ barrier.

**Do-not-resink (KNOWN / barriers, cite don't explore):** analytic 1,2,4,6,7,9,
11,12; fourier 1,3,4,5,7,8,9,11,14; algebraic A1,A3,A5,B1,B2,B3,C1,C3,C4,D1,D2.
Each is either an established result or a documented collapse to factoring/φ/σ or
a Wall-A average. They remain useful as **"route X = factoring" lemmas** and
calibration — but they are not novelty.

---

## 5. Corrections / cautions sent back to the idea authors

- **analytic 6 / fourier 1 / algebraic A1** are the *same* idempotent-count idea;
  all correctly self-diagnose the divisor-sum collapse. Merge.
- **algebraic A2** — the guessed `#{x²≡1}`-oracle→factor self-reduction conflates
  the bare count with a per-`a` root-counting oracle (see §3.4). The bare-count
  question is the open one; state the oracle precisely.
- **fourier 11 vs analytic 8** are *different* modular routes (σ-coefficient
  collapse vs divisor-lowering descent) — don't merge; only analytic 8 is a
  moonshot, fourier 11 is KNOWN.
- **No new citations needed beyond known.md** for the KNOWN verdicts; §3 adds the
  oracle-factoring papers (Morain–Renault–Smith 2018; Dąbrowski–Pomykała–
  Shparlinski 2019; Maurer 1996) and the Ramanujan-expansion framework — these
  should be back-ported into known.md's reference index on the next pass.

---

## 6. Round 2–3: the barrier notes (generic-ring unification, Theorem G)

The round-2/3 threads turned from idea generation to *proving barriers*. Verdicts
below; all are rigorous and honest, and each already self-classifies well. The
common bottom line: **these are barrier-confirmations and clean lemmas, not novel
algorithmic openings.** The one piece of genuinely new intellectual content is the
*unification framing* plus the *OCC* conditional (both in `unified-barrier.md`); the
rest re-derive known obstructions in new avatars. Every thread converges on the same
open frontier: the **counting-oracle separation / OCC adaptive-schedule gap**.

### 6.1 Theorem G (`work/unified-barrier.md`) — verdict: KNOWN TECHNIQUE / COROLLARY

**Claim.** In a generic-ring model over ℤ/N (`𝒪_gen`), no poly-step *split-free*
program computes ω/Ω or recognizes SEMIPRIME; equivalently, any generic program that
does must produce a zero-divisor (= a factor).

**Verdict: this is the standard generic-ring-model lower bound applied to a new
target — a corollary of known machinery, not a new proof technique.** The engine —
"a straight-line/generic algorithm over ℤ/N is either independent of the
factorization or it produces a zero-divisor, and a zero-divisor factors N" — is
exactly the **Aggarwal–Maurer** and **Jager–Schwenk** generic-ring argument, itself
in the lineage of **Shoup**'s generic groups and the **Boneh–Venkatesan** SLP
obstruction:

- **V. Shoup**, *Lower bounds for discrete logarithms and related problems*,
  EUROCRYPT 1997 — the generic-group simulator/zero-test technique.
- **D. Boneh & R. Venkatesan**, *Breaking RSA may not be equivalent to factoring*,
  EUROCRYPT 1998, LNCS 1403, 59–71 — straight-line/algebraic-reduction obstruction;
  the reason generic results need not transfer to the real world.
- **D. Aggarwal & U. Maurer**, *Breaking RSA generically is equivalent to factoring*,
  EUROCRYPT 2009, LNCS 5479, 36–53 — in the generic ring model, any algorithm that
  does something factorization-dependent produces a zero-divisor ⇒ factors N.
- **T. Jager & J. Schwenk**, *On the analysis of cryptographic assumptions in the
  generic ring model*, ASIACRYPT 2009; J. Cryptology 26(2):225–245 (2013) —
  **computing the Jacobi symbol in the generic ring model is equivalent to
  factoring.** This is the decisive caveat (next paragraph).

Applying this template to ω/Ω/SEMIPRIME instead of RSA-roots or Jacobi is a direct,
essentially immediate corollary: the counting functions are factorization-dependent,
so the same dichotomy applies. The document's own §9 says as much ("Not novel
(repackaged): the generic-ring simulator principle (Aggarwal–Maurer; Jager–Schwenk
caveat)") — **confirmed.**

**The caveat that bounds Theorem G's force (critical, and correctly flagged in the
note).** Jager–Schwenk prove the *Jacobi symbol* is factoring-equivalent **in the
generic ring model** — yet the Jacobi symbol is computable in P via reciprocity,
precisely because reciprocity reads the *integer representation* of N (outside the
generic model). So the generic ring model **over-states hardness**: a generic lower
bound for ω says nothing unconditional about real algorithms, because P ⊆ `𝒪_rep`
and the one cheap factor-sensitive primitive (Jacobi) already escapes `𝒪_gen`. Theorem
G is therefore *in-model only*, exactly as the note states (§4). It is a correct,
useful organizing theorem, **not** evidence that ω ∉ P.

**What is genuinely new in `unified-barrier.md`:** (i) the **two-tier model 𝒪**
(`𝒪_gen ⊆ 𝒪_rep` with the split primitive as the single accounted escape) and the
observation that all ten project barriers instantiate one split-or-blind dichotomy
(§0 table) — a real *framing/organizational* contribution; (ii) **OCC / Theorem R**,
reducing the representation-aware barrier to one named hypothesis whose only gap is
adaptive N-dependent moduli. OCC is conditional and generalizes the project's own GCC
(`oracle-separation.md`) and generic-coprimality heuristic (`hardness.md`); its hard
case *is* the open frontier. **Verdict: framing NEW; the unconditional theorem KNOWN;
the conditional theorem OPEN at exactly the known gap.**

### 6.2 Verdict table — round 2/3 files

| file | core result | verdict | prior art / matches |
|---|---|---|---|
| **unified-barrier.md** Thm G | generic split-or-blind for ω/Ω/SEMIPRIME | **KNOWN technique / corollary** | Aggarwal–Maurer '09, Jager–Schwenk '09, Boneh–Venkatesan '98, Shoup '97 |
| **unified-barrier.md** model 𝒪 + Thm R/OCC | unification + conditional rep-aware bound | **NEW framing; OPEN conditional** | generalizes project's GCC + hardness heuristic |
| **oracle-separation.md** | bare count-oracle ⇒ factor stays open; GCC; generic-ring §5 | **KNOWN barrier + OPEN (GCC)** | generic-ring (Aggarwal–Maurer/Jager–Schwenk §5); known.md §3.3; §3 here |
| **classgroup.md** | class-group 2-rank = ω−1+correction; same 2^ω wall | **KNOWN avatar** | Gauss genus theory; Rédei–Reichardt '34; Shanks SQUFOF; Hafner–McCurley '89; Cohen–Lenstra '84 |
| **average-case.md** | no multiplicative random self-reduction for ω; NP∩coNP; SZK survey | **KNOWN, cleanly assembled** | Feigenbaum–Fortnow; Lipton '91; Ajtai '96; Bach '88 / Kalai '03; GMR CCS'98; Camenisch–Michels EC'99 |
| **compressed-sensing.md** | sparsity prior fails (3-way: real / 𝔽₂ / Archimedean) | **KNOWN tools, new application** | CS/RIP/coherence; Berlekamp–McEliece–van Tilborg '78 (syndrome decoding NP-hard); LPN |
| **real-arith.md** | every factor-free poly(log N) scalar is magnitude / trial-division / density-N⁻¹ | **KNOWN; strong empirical confirmation** | Monier '80 (strong-liar count); Dickman; known.md §5 analytic dead-ends |

### 6.3 Net for the solver threads

- **Theorem G does not move the "ω ∉ P" question.** It is a generic-model statement;
  the Jacobi-in-generic-ring = factoring result (Jager–Schwenk) shows the model
  over-declares hardness, so no unconditional real-world bound follows. Cite it as the
  *unifying frame* for the project's `[F]`/`[C]` verdicts, not as hardness evidence.
- **The entire unconditional question is now isolated to one hypothesis.** OCC (= the
  representation-aware lift of GCC); its sole gap is adaptive N-dependent coprime
  moduli. This is the project's single most valuable hardness target and is shared by
  `unified-barrier.md`, `oracle-separation.md`, and `hardness.md`.
- **No round-2/3 file is a novel opening.** They are PARTIAL/KNOWN barrier-closures.
  The rank program (frobenius over ℤ/N; classgroup/Rédei outside ℤ/N) is now closed on
  both sides; the analytic/Fourier/log door is shut (real-arith); CS doesn't rescue
  sparsity (compressed-sensing); no multiplicative self-reduction (average-case). The
  one live, RSA-relevant opening remains the **count ⇒ factor** separation.

---

*Living document. As solver threads report, update the verdict rows and promote
any idea that defeats its listed wall from PARTIAL/NOVEL(asp) to a tracked lead.*
