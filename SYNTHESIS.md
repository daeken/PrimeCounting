# Counting the prime factors of $N$ in polynomial time: a synthesis

*A consolidated, honestly-labeled account of the PrimeCounting project to date.*

> **⚡ Status update (2026-11-30): GRH is now a theorem.** Levent Alpöge, working with
> Anthropic's Claude, announced (20 Nov 2026) a proof of the Riemann Hypothesis **and of the
> Generalized Riemann Hypothesis for Dirichlet $L$-functions**. The proof is a **Lean formal
> development** (≈17 M lines, 175,187 files), independently machine-checked by M. Rubinstein
> (Waterloo, 21 & 26 Nov), A. Sutherland (MIT), E. Arledge, and an independent kernel
> (*nanoda*); a compact re-proof by L. Sernau *et al.* (Anthropic, 25 Nov) passes the same
> checks. It is **not yet journal-peer-reviewed** — the human-readable drafts *rest on* the
> Lean proof, which does not prove the key inequality on paper — but the formal verification
> has held up across independent re-checks (sources in footer).
>
> **Consequence for this project.** The project's hypothesis **(H1) "GRH for a single large
> modulus"** is *exactly* effective equidistribution of primes in arithmetic progressions to
> one modulus — the Dirichlet-$L$ form — so **H1 is now discharged.** With **(H2)
> Bombieri–Vinogradov** already an unconditional theorem, the bare-$\omega$-oracle separation
> (polynomial + structured queries) now rests on **(H3) Erdős–Kac-in-sub-bands alone** — a
> distributional law that is *not* a GRH consequence, so still open (§4.3, §6). The *modular*
> coordinate of GCC is thereby **unconditional**; only the *Archimedean* coordinate's full law
> still needs H3. The adaptive case keeps one *strengthening* of H3 (EK uniform over
> adaptively-chosen histories), but **not** any "GRH stronger than GRH": the GRH-coordinate's
> uniform form is covered, because Alpöge's GRH holds for *all* Dirichlet characters and
> CRT-conditioning leaves each conditioned event a single-modulus AP (§4.5). *Scope caveat:*
> Alpöge covers **Dirichlet** $L$-functions only; the class-group / real-quadratic background
> citations (§4.4; Hafner–McCurley, regulator subexponentiality) invoke GRH for
> **Hecke/Dedekind** $L$-functions of number fields and are **not** covered — though nothing
> in the barrier map depends on them being open.

## Executive summary

**The question.** Can the number of prime factors of $N$ — $\omega(N)$ (distinct) or
$\Omega(N)$ (with multiplicity) — be computed in $\operatorname{poly}(\log N)$ time? Sera
conjectures yes. Deciding $\omega=1$ (prime power) is already in P; the first open case is
$\omega=2$ (recognizing RSA semiprimes). Factoring solves all of this — the open content is
whether counting is strictly *easier*.

**Where it stands after nine rounds.** No algorithm has been found and none proved
impossible; both would be major results, and neither is claimed. The project has instead
built (1) a near-complete **barrier map** of *why* every natural approach fails, organized by
one dichotomy — **split-or-blind**: a cheap operation on $N$ is either CRT-uniform (hence
blind to the prime *count*) or it forms a zero-divisor (hence a factor); and (2) one
genuinely new conditional result — **a bare $\omega$-oracle does not factor $N$** — over
polynomial and *structured* general-integer query models, with an unconditional algebraic
spine. Its analytic hypothesis stack was (GRH + Bombieri–Vinogradov + Erdős–Kac-in-sub-bands);
**after the November 2026 proof of GRH (above), the stack collapses to Erdős–Kac-in-sub-bands
alone** — GRH and Bombieri–Vinogradov are now both theorems.

**The central discovered fact** is an asymmetry: every oracle known to break factoring
reveals *multiplicative structure* ($\varphi,\sigma,\lambda$, orders, point counts); a bare
*count* reveals none of it, and the count$\Rightarrow$factor arrow is open and, on the
project's evidence, plausibly false. If that can be made unconditional, $\omega$ sits *below*
factoring — so "$\omega\in\mathrm P$" would be plausible and RSA-safe.

**Round 9's advance.** Adaptivity — for eight rounds named as *the* sole remaining gap — is
shown **not** to be the bottleneck: a hybrid argument removes the algebraic adaptivity
unconditionally, relocating what remains for true primes into a *uniformity* demand on the
same analytic stack, not a separate barrier. On the constructive side, the one surviving
opening (a "$c\cdot\omega$" additive-in-primes functional) is pinned to exactly the elusive
"hatch-4" primitive — with the arithmetic-derivative route shown to factor semiprimes — and
$\omega,\Omega$ are shown **not** finite-state ($k$-regular) computable.

**Bottom line.** The center of gravity has shifted from "find the algorithm" to "complete the
separation." The live frontier is now *narrower still*: with GRH and BV both theorems, the
analytic stack has collapsed to a **single unproved input — Erdős–Kac-in-sub-bands** (and its
uniform-over-histories form for the adaptive case) — plus the unstructured-query gap; and, on
the constructive side, the single unrealized $c\cdot\omega$ cell. Honest odds favor a completed
*separation* (counting below factoring) over a counting *algorithm*, but the latter is not
foreclosed.

---

**What this is.** A paper-style synthesis of everything the project's threads have
produced so far, on the conjecture that $\omega(N)$ (the number of distinct prime
factors of $N$) or $\Omega(N)$ (with multiplicity) can be computed in time
$\operatorname{poly}(\log N)$. It consolidates `literature/known.md`,
`literature/triage.md`, every note in `work/`, and the idea dumps in `ideas/`.

**Labeling conventions.** Every claim below carries one of:
**[proved]** (unconditional theorem, proof complete at its stated level);
**[proved, model]** (theorem inside a restricted model — generic ring, bounded-degree
proof system — which the project has itself shown *over-states* real hardness);
**[conditional: X]** (true modulo hypothesis X — Erdős–Kac-in-sub-bands, or the OCC
conjecture; **GRH and BV, formerly in this list, are now both theorems** — see the status
callout — so labels reading "[conditional: GRH]" or "[conditional: BV]" below are
**discharged**, kept only where they record the historical dependency); **[heuristic]**; **[empirical]** (numerical evidence at stated
sizes, not a proof); **[known]** (established prior art — the project's contribution is
framing, not the result). Where the adversarial referee (`work/referee-report.md`,
audited at `main=b1a7f41`) found a label over-claimed, **the referee's verdict governs
here**, and I flag it explicitly. Novel-vs-known follows `literature/triage.md`.

**One-paragraph state of the project.** No thread has found a $\operatorname{poly}(\log
N)$ algorithm, and none has proved one impossible — both would be major results and
neither is claimed. What the project *has* built is a largely complete **map of why the
natural approaches fail**, organized around a single dichotomy ("split-or-blind"), plus
one genuinely new conditional structural result: that a **bare counting oracle for
$\omega$ does not, by itself, factor $N$** — over an algebraic query model and modulo a
named analytic hypothesis stack. The project's central discovered fact is an
**asymmetry**: every oracle known to break factoring reveals *multiplicative structure*
($\varphi,\sigma,\lambda$, orders, point counts), whereas a bare *count* names none of
it, and the count$\Rightarrow$factor arrow is open and, on the project's evidence,
plausibly false.

---

## 1. The problem and why it matters

For $N=\prod_i p_i^{a_i}$:

| symbol | meaning |
|---|---|
| $\omega(N)=\#\{p_i\}$ | number of **distinct** primes (primary target) |
| $\Omega(N)=\sum_i a_i$ | number of primes **with multiplicity** (secondary target) |
| $\mu(N)$ | Möbius: $0$ if non-squarefree, else $(-1)^{\omega(N)}$ |
| $\lambda(N)=(-1)^{\Omega(N)}$ | Liouville ($=\Omega\bmod 2$) |
| SEMIPRIME | the predicate $\omega(N)=2$ (equivalently $N=pq$) |

**Three reasons the problem matters.**

1. **It is a recognized open problem with no known answer either way.** No algorithm
   computes $\omega$, $\Omega$, squarefreeness, or SEMIPRIME in $\operatorname{poly}(\log
   N)$ without in effect factoring; and it is *not known* that doing so would be any
   easier than factoring, nor that it would imply a factoring algorithm (Bach, CRYPTO
   '88; Adleman–McCurley, ANTS-I 1994). **[known]**

2. **The relationship to factoring runs one way only.** FACTOR $\in\mathrm P \Rightarrow
   \{\omega,\Omega,\mu,\lambda,\varphi,\sigma,d,\text{squarefree}\}\in\mathrm P$ trivially.
   The downward arrows are the open content. Critically, $\varphi\in\mathrm P\iff$
   FACTOR$\in\mathrm P$ (Miller 1976) and $\sigma\in\mathrm P\iff$ FACTOR$\in\mathrm P$
   (Bach–Miller–Shallit 1986), so **any approach that routes $\omega$ through $\varphi$ or
   $\sigma$ has silently taken on full factoring difficulty**. But $\omega,\Omega$
   *directly* have **no reduction known in either direction** vs factoring (`known.md`
   §3.2–§8). **[known]**

3. **The alarming case is small, which is why the conjecture is not absurd.** Deciding
   $\omega(N)=1$ (prime power) is already in P, via AKS primality + Bernstein perfect-power
   detection. The *first* open case is $\omega=2$ — SEMIPRIME — i.e. recognizing RSA
   moduli. So even a partial counter separating $\omega=1$ / $\omega=2$ / $\omega\ge3$
   would be striking. And because FACTOR $\in\mathrm{NP}\cap\mathrm{coNP}\cap\mathrm{BQP}$,
   $\Omega$ is not expected to be NP-hard, so "$\Omega\in\mathrm P$" is not a priori
   impossible. **[known]**

A standing structural remark that recurs throughout: $\Omega$ is **completely additive**
($\Omega(mN)=\Omega(m)+\Omega(N)$, $\Omega(N^k)=k\Omega(N)$), hence strictly *blinder* to
algebraic manipulation than $\omega$. Every attack below attaches to $\omega$; this is
independent evidence that the project's "$\Omega\in\mathrm P$" conjecture is, if anything,
*safer* against a "this would break RSA" objection than "$\omega\in\mathrm P$." **[proved]**

---

## 2. The known landscape

**In P already (the settled shelf).** GCD, modular exponentiation, the **Jacobi symbol**
(via reciprocity, no factoring); **AKS** primality ($\omega=1$ vs prime); **Bernstein**
perfect-power detection; hence prime-power detection ($\omega=1$) outright. Polynomial
squarefree factorization over $\mathbb F_q$ is in P via $\gcd(f,f')$ — **and the integer
analogue is exactly what is not known**, which is the whole problem. **[known]**

**Not known in P.** Integer squarefree testing (best unconditional
$N^{1/6+o(1)}$, Booker–Hiary–Keating 2015; a subexponential bound that was conditional on GRH
— now *unconditional* insofar as it uses the Dirichlet-$L$ form, but **still
super-polynomial**, so the status is unchanged); $\omega$; $\Omega$; $\mu$; $\lambda$; SEMIPRIME; and $\varphi,\sigma,d$
(these last three factoring-equivalent). **[known]**

**Quantum.** Shor puts all of these in BQP; the entire problem is open *only classically*.
A quantum "count" proposal is subsumed by Shor unless it beats Shor's cost or changes
model. **[known]**

**The analytic / Fourier / log family** (the lens Sera flagged as of special interest) is
rich but every classical result in it describes **averages/distributions**, not pointwise
values:
- Hardy–Ramanujan: normal order of $\omega(n)$ is $\log\log n$. Erdős–Kac: $\omega$ is
  asymptotically Gaussian. **Dead-end:** for a *specific* $N$ these give only
  $\approx\log\log N$ with $\sqrt{\log\log N}$ fluctuations, while the truth ranges from
  $1$ to $\sim\log N/\log\log N$. "$\omega(N)\approx\log\log N$" is not an answer.
- Dirichlet series $\sum 2^{\omega(n)}n^{-s}=\zeta(s)^2/\zeta(2s)$ etc. have clean Euler
  products, but recovering the single $N$-th coefficient needs a Perron/Mellin inversion —
  a contour integral over a *range* near $N$, not local $\operatorname{poly}(\log N)$
  evaluation. No way to read that coefficient without, in effect, factoring is known.
- **Möbius-randomness barrier.** $\mu,\lambda$ (hence $\omega\bmod2$, $\Omega\bmod2$) are
  conjecturally pseudorandom (Sarnak, Chowla), with a **proven** $\mathrm{AC}^0$ lower
  bound: $\mathbb E_{x<N}\,\mu(x)F(x)=o(1)$ for any constant-depth $F$ (Green 2012;
  Bourgain removed the depth restriction). Squarefreeness and primality are likewise not in
  $\mathrm{AC}^0$. **[known]**

**The oracle-factoring boundary — the single most useful fact.** Every oracle known to
enable poly-time factoring reveals **multiplicative structure**: $\varphi$ (Miller),
$\sigma$ (Bach–Miller–Shallit), Carmichael $\lambda$, a multiplicative order
(Morain–Renault–Smith 2018), an elliptic-curve point count
(Dąbrowski–Pomykała–Shparlinski 2019). **No such result exists for $\omega$, $\Omega$, or
$d$.** A bare count ("$N$ has two prime factors") names none of these and is
information-theoretically far weaker. So "count oracle $\Rightarrow$ factoring" is open and
essentially untouched — and this asymmetry is the project's central structural fact and
richest opening. **[known]** (This is the anchor for §4.3's new result.)

---

## 3. The barrier map: one dichotomy, many avatars

Round 1 found, and rounds 2–6 formalized, a single organizing principle. Everything a
$\operatorname{poly}(\log N)$ method can cheaply do to $N$ either:

> **(blind)** is uniform across the primes of $N$ by CRT, hence carries no information
> about *how many* there are; or **(split)** forms a zero-divisor / nontrivial gcd — which
> *is* a factor of $N$.

Call this **split-or-blind**. The difficulty is that $\omega$ lives in an
$\omega$-dimensional space (the $\mathbb F_2$-space $V(N)=\{x:x^2\equiv1\bmod N\}$ of
dimension $\omega$, equivalently the 2-torsion of $(\mathbb Z/N)^\times$) **whose basis is
the list of primes**: reading one coordinate means naming one prime. Every cheap operation
touches only an $O(1)$- or small-prime-dimensional slice.

### 3.1 The unified model $\mathcal O$ and the generic lower bound

`work/unified-barrier.md` (PR #13) organizes all ten project barriers under one model with
two tiers:
- $\mathcal O_{\mathrm{gen}}$ — the **generic ring** over $\mathbb Z/N$: ring ops,
  zero-tests, randomness, and the accounted **split** primitive $\gcd(d,N)$. ($N$ is only a
  modulus.)
- $\mathcal O_{\mathrm{rep}}$ — adds the three primitives that read $N$ *as a number*:
  (D) digits / $N\bmod m$, (J) reciprocity, (A) real $\log N$. **$\mathrm P\subseteq
  \mathcal O_{\mathrm{rep}}$**; every real method lives here.

**Theorem G.** No split-free poly program in $\mathcal O_{\mathrm{gen}}$ computes
$\omega/\Omega/$SEMIPRIME on the hard core with $1/\operatorname{poly}$ advantage; any that
does must produce a zero-divisor (a factor). — **[proved, model]**, but with a label
caveat the referee insists on: the *written* proof is a **sketch** that delegates its
technical core (the Schwartz–Zippel / degree quantification, where a length-$t$ program can
reach degree $2^t$ exceeding the primes of $N$) to the standard **Aggarwal–Maurer /
Jager–Schwenk / Shoup / Boneh–Venkatesan** generic-ring machinery. The conclusion is
almost certainly correct; it should be read as *"following the standard generic-ring degree
analysis,"* not as a self-contained new proof. **[known technique / corollary]** per
triage §6.1.

**Why Theorem G does *not* show $\omega\notin\mathrm P$ — the decisive caveat.**
Jager–Schwenk proved the **Jacobi symbol is factoring-equivalent in the generic ring
model**, yet Jacobi is in P by reciprocity (which reads $N$'s integer representation,
outside the model). So the generic model **over-states hardness**. A generic lower bound
for $\omega$ is a statement *in-model only*. This caveat is load-bearing for the whole
project and the threads handle it honestly. **[known]**

**OCC / Theorem R.** In $\mathcal O_{\mathrm{rep}}$ the barrier holds iff the **Oblivious
Coprimality Conjecture** — that a split-free view $(\{N\bmod m_i:\gcd=1\},\log N)$ is
simulable without factoring. Fragments are proved; the **sole gap is adaptive,
$N$-dependent moduli**. Under OCC, $\omega\in\mathrm P\Rightarrow$ FACTOR$\in\mathrm P$.
**[conditional: OCC]** — the framing is **novel**; the conditional theorem is open at
exactly the known gap.

### 3.2 Closed approach-families (the map)

Each row is a family of ideas, the result that closes it, and its honest status. "Closed"
means "shown to be split-or-blind," i.e. reduces to factoring or is $\omega$-blind — **not**
"proved $\notin\mathrm P$."

| family | the note | result that closes it | status |
|---|---|---|---|
| **In-$\mathbb Z/N$ character / Fourier sums** | `reciprocity.md`, `hardness.md` §1 | cheap quadratic characters span $\operatorname{rank}\le1$ of the $\omega$-dim 2-torsion (all-ones = Jacobi); additive-character sums over $\mathbb Z/N$ are CRT-blind or a divisor-index (= split) | **[proved, model]** (unconditional *within* the oblivious model; standard gcd caveat) |
| **2$^\omega$ / $\sqrt1$-count, idempotents, Gauss sums** | `ramanujan-fourier.md`, triage cluster 1 | the count is a divisor sum; a *witness* $\sqrt1\ne\pm1$ factors; the bare count is $N^{o(1)}$ — too small to sample ($N^{1-o(1)}$ samples), too structured for a cheap exact sum | **[proved]** (sampling no-go) + **[known]** collapse |
| **Ramanujan–Fourier expansion of $\omega$** | `ramanujan-fourier.md` | exact expansion $\omega(N)=\sum_p\frac1p(1+c_p(N))$ is supported **exactly on primes** ($a_p=1/p$); any truncation = trial division; rigorous indistinguishability of $N$ with all factors $>Q$ kills reweighting | **[proved]** |
| **Dirichlet/Mellin/Perron pointwise, $\log N$, integer-relation (LLL)** | `real-arith.md` | every factor-free $\operatorname{poly}(\log N)$ *scalar* of $N$ is magnitude ($=F(\log N)$, $\omega$-blind at fixed size), trial division, or a density-$N^{-1}$ statistic; 14 invariants + best CV classifier at 192/240 bits all AUC $\approx0.5$; the "theta signal" (AUC 0.78) was pure size-leak, collapsing to 0.51 under size control | **[proved]** (Lemma 0) + **[empirical]** |
| **Rank / spectral read of $\mathbb Z/N$ — Frobenius fixed space (AKS-generalized)** | `frobenius.md`, `integer-rank.md` | any $\mathbb Z/N$ nullity is CRT-uniform (= $\min_p\nu_p$, blind to the *count*) or hits a zero-divisor (= split); char-poly *is* division-free computable (Faddeev–LeVerrier) but returns the wrong quantity | **[proved]** (uniform-or-split, Prop 4; $z(N)=\min_p\nu_p$ verified 200/200) |
| **Rank outside $\mathbb Z/N$ — class-group 2-rank, Rédei matrix** | `classgroup.md` | $r_2(\mathrm{Cl}(-4N))=\omega-1+[N\bmod8\in\{0,1,5\}]$ exactly; but 2-torsion elements (ambiguous forms) *are* factorizations (SQUFOF), $h$ costs $\ge N^{1/4}$ and $v_2(h)\ne r_2$, and the Rédei matrix is **indexed by the primes** | **[proved]** identity (classical genus theory) — see §4.1 |
| **Multiplicative pass-rate tests ($a^d$, residuosity)** | `semiprime-aks.md` | $\log(\text{passrate})=\sum_p\log\mathrm{dens}_p$ (CRT); a poly-computable multiplicative test is density-$1$ (blind) or $p^{-\Omega(1)}$ (unsamplable) | **[proved] with a referee GAP:** the stated dichotomy's Dirichlet step fails at $t=2$ — quadratic residuosity *is* a constant-density-$\frac12$ test, so the true exclusion is QR's poly-incomputability (§3, the $2^\omega$/factoring wall), not the density argument |
| **Sparsity prior / compressed sensing of the exponent vector** | `compressed-sensing.md` | three-way obstruction (real / $\mathbb F_2$ / Archimedean); syndrome-decoding NP-hardness; no RIP | **[known tools, new application]** |
| **Average-case / random self-reduction** | `average-case.md` | no multiplicative random self-reduction for $\omega$; $\mathrm{NP}\cap\mathrm{coNP}$ placement | **[known, cleanly assembled]** |
| **Boolean / Walsh spectrum of $\omega\bmod2$** | `hardness.md` §3 | statistically identical to white noise (no low-degree weight, noise sensitivity $\to$ random profile); the measured shadow of Green's proved $\mathrm{AC}^0$ bound | **[empirical, matches proved $\mathrm{AC}^0$ bound]** |
| **SOS / Lasserre degree of non-semiprimality** | `sos-degree.md` | degree grows $4\to6$ — but **identically for in-P primality and for semiprimality**; no degree gap, so growth is *not* hardness evidence (same over-statement trap as the generic model) | **[empirical]**; headline "growth = hardness" **withdrawn** by the note's own control |

**The rank program is closed on all four of its forms** (character-rank, class-group
2-rank, Frobenius-over-$\mathbb Z/N$, integer-lift/division-free), by a clean pincer:
*over* $\mathbb Z/N$, uniform-or-split; *outside* $\mathbb Z/N$, any rank invariant is
indexed by the primes (you cannot write one row without naming a prime). There is no
fourth case. **[proved]** (modulo the in-model caveat of 3.1 for the $\mathbb Z/N$ side).

---

## 4. The main new results, with honest labels

Three pieces are the project's genuine new intellectual content. None is a
$\operatorname{poly}(\log N)$ algorithm or an unconditional lower bound.

### 4.1 The class-group 2-rank identity *(known mathematics; project's clean statement)*

> $r_2\big(\mathrm{Cl}(-4N)\big)=\omega(N)-1+[N\bmod8\in\{0,1,5\}]$, verified with 0
> mismatches on $N\in[2,8000)$. Since $N\bmod8$ is free, **$r_2$ and $\omega(N)$ are
> poly-time inter-reducible.** **[proved]**

This is classical genus theory (Gauss; Rédei–Reichardt; Cohen–Lenstra). Its value to the
project is (a) the clean exact equivalence, and (b) showing that "go *outside* $\mathbb
Z/N$" — the natural response to the in-$\mathbb Z/N$ barriers — relocates the $2^\omega$
wall faithfully rather than breaching it: the 2-torsion elements are factorizations
(SQUFOF/CFRAC), the class number costs $\ge N^{1/4}$ to evaluate *and* $v_2(h)\ne r_2$ when
a 4-rank is present, and the Rédei matrix (a reciprocity-governed rank invariant — the one
shape triage §3.1 flagged as where novelty could live) is **indexed by the primes**. It
supplies the outside-$\mathbb Z/N$ half of the rank-program pincer. **Novelty: framing/
avatar, not the identity** (triage: "KNOWN avatar").

### 4.2 The three-hatch characterization of the generic barrier *(novel)*

`work/jacobi-escape.md` (round 4) answers the sharpest skeptical question — *if the generic
model wrongly calls Jacobi hard, why trust it on $\omega$?* — by pinning down **exactly
which non-generic primitives** the P-algorithms exploit. Theorem G's proof brackets out two
divergence cases; this note identifies them as named primitives and matches each to a real
algorithm:

| hatch | primitive | real algorithm | what it reads of $N$ | reaches $\omega$? |
|---|---|---|---|---|
| **1. split** | $\gcd(e,N)\in(1,N)$ | ECM, Pollard, SQUFOF | a **factor** | yes — *by factoring* |
| **2. RED** | $N\mapsto N\bmod a$ (reducible modulus) | reciprocity, trial division | **congruence functions** $f(N\bmod m)$ | no (Dirichlet) |
| **3. IDZ** | $N\mid v$, $v\ne0$ formally | AKS, Bernstein perfect-power | **prime-symmetric predicates** ($\omega=1$ shell) | no (prime-symmetric) |

Formalizing $\mathcal O^+:=\mathcal O_{\mathrm{gen}}+\{\mathrm{RED},\mathrm{IDZ}\}$ (which
captures *every* representation-aware primitive P-algorithms use):

> **Decision.** In $\mathcal O^+$, Jacobi and primality are **easy**, yet
> $\omega,\Omega,$ SEMIPRIME on the hard core are **hard** — unconditional for
> non-adaptive / algebraic use of RED and IDZ, and **[conditional: OCC]** for adaptive use
> (the *same* gap as the whole model, not a new one). **[proved non-adaptive;
> conditional adaptive]**

The upshot: the Jager–Schwenk / AKS loophole is **real but bounded** — the generic model
over-states hardness *exactly* on congruence functions and prime-symmetric predicates, and
$\omega$ is in neither class. A referee nit, respected here: the one-line claim that the
barrier is "tight at $\omega$" is justified only *relative to the three named hatches* (no
hatch-4 primitive is known); it is not a two-sided tightness theorem. **Novelty: the
three-hatch structure, the $\mathcal O^+$ model, and the decision are new** (built on
cited pieces: Jager–Schwenk, AKS, Bernstein).

### 4.3 The conditional "bare $\omega$-oracle does not factor" theorem *(novel framing; the project's headline opening)*

This is the project's most valuable line, assembled across `oracle-separation.md` (GCC),
`hardness.md`, `gcc.md`, `gcc-archimedean.md`, and closed by `consistency-gate.md` (PR #25).
The target is `known.md` §3.3's open arrow: **does a bare count oracle for $\omega$ (or
$\Omega$, $d$, $2^\omega$), answerable on arbitrary integer queries, imply
$\operatorname{poly}(\log N)$ factoring?**

The structural results boxing it in:
- **Dichotomy (every useful query is coprime to $N$).** For any algebraically-$N$-derived
  query $Q=f(N)$, either $\gcd(f(0),N)$ is already a nontrivial factor (the free-gcd hatch
  — the machine factored *without* the oracle), or $Q$ is coprime to $N$ and $\omega(Q)$
  counts only primes disjoint from those of $N$. This collapses the whole
  additive-multiplicative query family ($N\pm k$, $N^2-1$, $a^t-1$, …) to one wall.
  **[proved]**
- **$\omega$ cannot be the varying oracle of a BGS-style adversary argument** ($\omega$ is
  a fixed total function, not a settable oracle), so a separation must be *distributional*
  over $N$ or relativize the machine's *other* resources. **[proved]** (narrowed correctly
  in PR #10: this does *not* forbid the relativized model §5 then uses.)
- **The Generic/Oblivious Coprimality Conjecture (GCC/OCC)** is the exact distributional
  statement that would close it: $\operatorname{poly}$-many $\operatorname{poly}(\log
  N)$-size count queries derived from $N$ (without an intervening factor-finding gcd) are
  w.h.p. jointly coprime to the large primes of $N$, hence simulable without the
  factorization. Its two coordinates were then closed:
  - **Modular coordinate** (`gcc.md`): $L$ is $\mathcal G$-measurable after conditioning on
    small residues; conditional-MI vanishes in the uniform-prime/CRT model, with BV-mean and
    GRH-full-law upgrades. **Both upgrades are now theorems** (BV unconditional; GRH proved),
    so this coordinate's full-law blindness is **[proved, unconditional]** (was **[proved,
    model]** + **[conditional: BV / GRH]**). *(Referee imprecision, respected: the headline
    should read "$\sigma(\mathcal S\cup\mathcal G)$-measurable; $\mathcal G$-measurable given
    the small residues.")*
  - **Archimedean coordinate** (`gcc-archimedean.md`): the balance $b(N)=|\log p-\log q|$;
    the bulk is **mean-blind** to $b$ (Thm A, unconditional modulo BV for primes in long
    sub-bands — now simply unconditional), the Archimedean-sensitive part is confined to
    $\le4d$ bits (Prop 4.1, deterministic), and the full conditional law is $b$-free under
    GRH + Erdős–Kac-in-sub-bands. With GRH proved, the full-law blindness is now
    **[conditional: EK-in-sub-bands only]**; mean + confinement stay **[proved]**.
  - **Consistency gate** (`consistency-gate.md`, PR #25 — the last algebraic gate): a prime
    shared by two coprime-to-$N$ queries is *itself* coprime to $N$, so exposing it via gcd
    is **not** a witness for $N$. Factor refinement (coprime base, Bach–Driscoll–Shallit /
    Bernstein) discharges every cross-query consistency relation in poly time with no
    factoring; genericity is WLOG. **No algebraic gate remains.** **[proved,
    unconditional]** (numerics: 400 semiprimes, 1995 forced coincidences, 100% coprime to
    $N$, 0 factors).

> **Theorem (bare $\omega$-oracle $\not\Rightarrow$ FACTOR, for polynomial-query
> adversaries).** Against an adversary whose every oracle query is a polynomial $f_i(N)$, a
> bare $\omega$-oracle does not yield poly-time factoring: $\omega\in\mathrm P\Rightarrow$
> FACTOR$\in\mathrm P$ **fails** in that model. The algebraic rows (dichotomy, consistency
> gate, factor refinement, genericity) are **unconditional**; the two blindness coordinates
> carry the conditionality.
> **[formerly conditional on {(H1) GRH for a single large modulus; (H2) Bombieri–Vinogradov;
> (H3) Erdős–Kac for $f(pq)$ in sub-bands}; after Nov 2026, H1 and H2 are theorems, so this is
> now conditional on (H3) Erdős–Kac-in-sub-bands alone].** The giant-prime full-law blindness
> that previously *required* H1 — the single hardest analytic input, which `consistency-gate.md`
> and `gcc-archimedean.md` §7 flagged as removable by no averaging argument — is now
> unconditional; what remains is the EK spread against which blindness is stated.
>
> **(H0) is constitutive, not a peer hypothesis** (referee addendum, PR #27). The
> restriction "every query is a polynomial $f_i(N)$" *defines the object the argument
> reasons about* — residue-measurability and the whole coprime-base argument are **vacuous**
> for a non-polynomial query — so it stands apart from the analytic hypotheses H1–H3 rather
> than alongside them. The **general-integer-query** refinement (round 8) is given next.

**General-integer queries (round 8, `general-queries.md`, PR #33; referee PR #34).** The
picture refines into three strata:
- the **algebraic spine** (dichotomy, consistency gate, coprime base) is
  **query-form-independent and unconditional for *all* general-integer queries** — every step
  is a gcd/division fact about the explicit query integers, blind to the circuit that formed
  them. **[proved]**
- **structured** families — floor-quotient $\lfloor N/a\rfloor$, integer square root, Beatty
  $\lfloor\alpha N\rfloor$, bit-masks — **reduce to the polynomial theorem plus a free
  $\operatorname{poly}(n)$-bit residue witness** (e.g. $p\mid\lfloor N/a\rfloor\iff
  p\mid(N\bmod a)$), so they inherit the separation under the *same* stack — now just
  {EK-in-sub-bands}, GRH and BV being theorems — with **no new hypothesis**. **[proved]**
- the **fully unstructured** case (digit reversal, mid-bit scramble) **stays open.** The
  proposed closure rests on an *Equidistribution Hypothesis* (EH), but the referee (PR #34)
  confirmed EH is **circular** there — it is essentially the conclusion itself
  ("$\omega_{>T}(Q)\perp(p,q)\mid\mathcal G$" *is* "the transcript is simulable from $N$
  alone"), not an oracle-free analytic input like H3. For polynomial/structured queries
  residue-measurability *derives* blindness from GRH/BV/EK; for unstructured circuits that
  derivation is gone, so EH merely *posits* blindness. *(The derivation now draws GRH/BV as
  theorems, so for structured queries blindness rests on EK alone; the unstructured gap is
  unaffected — it was never a GRH question.)* The claim that general-query
  *adaptivity* reduces to the *identical* OCC clause likewise rests on an unproved,
  EH-flavored genericity assumption about $\omega(\lfloor N/a\rfloor)$.

So the honest current statement is: **proved for polynomial-query *and structured*
general-integer adversaries, modulo Erdős–Kac-in-sub-bands alone (GRH and BV now theorems),
with a form-free unconditional algebraic spine; open for fully unstructured integer queries
(there EH is tantamount to the conclusion).**

**Honest reading of the stack — the referee's most important correction.** The compounded
top-line ("bare $\omega$-oracle $\not\Rightarrow$ FACTOR") is true only for
**polynomial-query adversaries** (H0 defines that class; the general-integer-query case is
open — §4.3) and only under **CRT-model $\lor$ Erdős–Kac-in-sub-bands** (GRH and BV, formerly
the other two disjuncts' inputs, are now theorems). The strongest *unconditional*
statements have correspondingly **strengthened** — the modular full-law blindness and the
giant-prime-bit blindness, formerly GRH-conditional, are now unconditional — but the headline
still must not be inflated past the one remaining input:
- the coprimality dichotomy and consistency gate (algebraic, unconditional);
- generic-ring simulability of a count oracle (modulo the degree analysis);
- **mean-blindness** of the modular and Archimedean bulks (no *linear* distinguisher beats
  $1/2+o(1)$) — a statement about the mean/linear channel, which is all the AUC numerics
  test;
- the deterministic $\le4d$-bit / $H(\omega_{\mathrm{big}})=O(1)$ confinement.

In particular, **`gcc-archimedean.md` Corollary 4.2's "unconditional $O(1)$-bit
mutual-information cap" over-claims** (referee GAP): mean-blindness does *not* bound mutual
information, so the honest unconditional residue *at the time* was mean-blindness + the
$O(1)$-entropy confinement, *not* an MI cap. The full MI / full-law blindness needed GRH
(Thm B) — **which is now a theorem**, so the full-law blindness *is* available, and the full
separation goes through modulo EK-in-sub-bands (the consistency-gate note, PR #25, was careful
to rely on **no mean$\to$MI shortcut** precisely so that this upgrade would be clean once GRH
landed). **Novelty: the GCC/OCC framing
and the whole separation program are new**; the generic-ring unconditional fragment is
known technique; the conditional theorem sits exactly at the known-open gap.

A pervasive caution the referee raised, worth stating for future rounds: **AUC $\approx0.5$
is evidence against a *linear* leak, not a proof of independence.** Several threads' numerics
test the mean/linear channel only; do not promote them to information-theoretic claims.

### 4.4 The hatch-4 hunt (round 7) and an unanchored cross-check (round 8)

**Round 7 — the search for a "hatch-4" primitive** (`ideas/round7-hatch4.md`,
`work/lattice-hatch4.md`). With the three hatches (split / RED-congruence / IDZ-prime-symmetric)
mapped, a $\operatorname{poly}(\log N)$ $\omega$-algorithm would need a *fourth*, unknown
primitive. Round 7 wrote a precise **six-part specification** for such a primitive (not ring
arithmetic, not a split, not congruence, not a prime-symmetric divisibility bit, not magnitude,
not a $\mathbb Z/N$ character sum — yet reading one large-prime coordinate without naming it),
proposed nine candidates, and closed all of them:
- **C1 — lattice reduction (Coppersmith/LLL)**, the strongest candidate (the one textbook
  poly-time primitive that provably escapes the generic-ring model, never examined before):
  **collapsed** (`lattice-hatch4.md`, PR #31). On magnitude-matched hard-core samples the
  held-out AUC of every reduced-basis shape feature is **0.50–0.54 with 0 factor-producing
  runs**; mechanically, **shape-deviation $\iff$ short vector $\iff$ small root $\iff$ a
  divisor** — so LLL's non-generic power is spent entirely on hatch 1 (its small-root success
  *is* a found factor) plus magnitude (the $\det$-determined profile) plus the build-moduli
  (hatch 2). **[empirical + heuristic]** — the referee rates the methodology exemplary
  (out-of-sample transfer, a provably-blind negative control that exposed in-sample CV as
  overfitting, a positive control, a real numerical-precision trap disclosed) but notes the
  "$\iff$" chain is a **heuristic argument, not a theorem**.
- **C2 — real-quadratic regulator / Pell CF period** and **C3 — Dedekind sums / $\eta$-defect
  of the lens space**: both **collapsed** under PI pushback. C3 is hatch 2 + magnitude by
  Dedekind reciprocity ($s(a,N)$ is magnitude $+\,f(N\bmod a)$); C2's poly-accessible pieces
  are magnitude (period length tracks nearness-to-a-square, not $\omega$; the deep regulator is
  not poly-computable). Six further candidates (point-count mod $N$, digit/carry automata,
  iterated reciprocity, NFS components, log-subset-sum, Igusa zeta) collapse on sight.

**Consequence:** the representation boundary now accounts for **every known classical
poly-time integer primitive** — generic ring arithmetic, congruence functions,
prime-symmetric predicates, magnitude/real-analytic functionals, Fourier-over-$\mathbb Z/N$,
**and lattice reduction / CF–Diophantine / topological defects**. No hatch-4 primitive is
known. (Caveat, per the referee: "the barrier is tight at $\omega$" remains *relative to the
named hatches*, resting on empirical + heuristic closure of C1 and the sketch-level Theorem G,
not a two-sided theorem.)

**Round 8 — unanchored cross-check** (`ideas/round8-unanchored.md`). A generator produced ten
from-scratch approaches *before* reading the corpus; on cross-check, **all ten land in clusters
the project had already mapped** — an independent signal that the barrier map is complete. Two
new *avatars* close on inspection (divisor-lattice poset topology; a spectral-zeta small
matrix — both have "eigenvalues/atoms = the primes," so Theorem G applies). One genuinely new
*framing* survives as a cheap **diagnostic** (not an algorithm): placing $\omega$ in the
**automatic / $k$-regular sequence** hierarchy (Allouche–Shallit), a finite-state lower-bound
model possibly orthogonal to Green's $\mathrm{AC}^0$ bound. And two fresh angles re-derive the
*same* live frontier — the "$\lambda\in\mathrm P\Rightarrow$ FACTOR?" open parity arrow, and
the one constructive opening: a **non-multiplicative, additive-in-the-primes functional scaling
as $c\cdot\omega$** (not $c^\omega$, not rank-1) — `semiprime-aks.md` §6's crack.

### 4.5 Round 9 — adaptivity dissolved, the additive fork, finite-state placement

**Adaptivity is not the bottleneck** (`adaptive-schedule.md`, PR #37). For eight rounds the
program named "adaptive, $N$-dependent moduli" as *the* sole remaining gap of the
representation barrier and the oracle separation. Round 9 shows that attribution is wrong:
- **Theorem 1 (hybrid reduction) [proved, unconditional].** A standard $t$-step GGM hybrid
  localizes an adaptive $t$-query schedule into $t$ *single-query* comparisons, each against a
  frozen history; the cross-query algebraic coupling is already discharged by the consistency
  gate. This repairs a real hole — `consistency-gate.md` Cor 2's "general → generic via a
  fixed incidence map" is non-adaptive only. **The algebraic adaptivity is removed
  unconditionally.**
- **RED-only adaptivity is dead unconditionally** (§4.1 of the note): a pure residue schedule
  is literally simulable (residues are cheap), so $\delta_j=0$.
- **Lemma 2 (CRT conditioning) [proved, model].** Conditioning on a $\operatorname{poly}(n)$
  residue history at moduli coprime to a fresh prime $r$ leaves $N\bmod r$ equidistributed, so
  a fresh atom divides the next query at the split-blind baseline $|E(r)|/r$ — the rigorous
  content of "the $1/p$ bound survives an adversarial schedule," in the CRT model.
- **The referee's correction (coordinator's steer), respected:** for **true primes** the
  collapse "OCC open #2 → open #1, no new hypothesis" **overclaims**. Fixing the history does
  not make the next query $N$-independent ($f_j$ is *selected by* the history), so $\delta_j$
  needs BV/Erdős–Kac blindness for the **adaptively-selected** query over $N$ restricted to a
  $\operatorname{poly}(n)$-size, answer-dependent residue set — i.e. the analytic inputs must
  hold **uniformly over adaptive conditionings / adaptively-chosen value sequences**, a
  *strengthening* of the non-adaptive stack.
- **Post-GRH refinement of exactly which part strengthens (2026-11-30).** Of that uniform
  demand, the **GRH- and BV-coordinate parts are now discharged with no strengthening smuggled
  in**: Alpöge's GRH holds for *all* Dirichlet characters, and by CRT a $\operatorname{poly}(n)$
  residue history at moduli coprime to a fresh modulus $r$ leaves $N\bmod r$ a *single-modulus*
  AP event (Lemma 2), to which the already-proved GRH applies verbatim — so the adaptive case
  uses **no "GRH stronger than GRH."** The residual strengthening lives **entirely in the EK
  input**: Erdős–Kac-in-sub-bands must hold uniformly over the adaptively-selected value
  sequences. That — and only that — is the adaptive case's surplus over the non-adaptive EK
  hypothesis.

**Net:** the algebraic/combinatorial part of adaptivity is **dissolved unconditionally**
(Theorem 1 + the RED-only $\delta_j=0$); what remains is not "adaptivity" but a
**worst-case-history uniformity** demand on *EK alone* for true primes (its BV/GRH companions
now theorems, the GRH part needing no strengthening) — which merges into the non-adaptive
analytic frontier rather than standing beside it. **[proved (Thm 1); CRT-model (Lemma 2); the
true-prime residue is a *strengthened EK* input, per the referee].**

**The additive fork** (`additive-functional.md`, PR #36) — pressing the one live constructive
shape, $F(N)=\sum_{p\mid N}g(p)\approx c\cdot\omega$:
- **No free lunch [proved].** "A $\operatorname{poly}$ additive-in-primes functional $\approx
  c\cdot\omega$" is *equivalent to* $\omega\in\mathrm P$, not weaker (Cauchy / free-abelian
  structure of $\mathbb Q_{>0}^\times$); the only additive function free as a continuous
  function of $N$ is $c\log N$, weight $\log p$.
- **The 2×2 fork [proof sketch].** On the squarefree-semiprime hard core every weight $g$ lands
  in one cell: **LEAK** ($g=1/p$, $p$ → determines $\{p,q\}$, factors), **COLLAPSE-to-$N$**
  ($\log$, magnitude, blind), **CONGRUENCE** (Dirichlet, blind), or **COLLAPSE-to-$\omega$**
  ($g\equiv c$ = the target, *no realization*). The **arithmetic derivative** is the clean LEAK
  witness: $N'=N\sum_{p^a\|N}a/p = p+q$ for a squarefree semiprime, so a poly algorithm for
  $N'$ **factors every semiprime** (via $x^2-N'x+N$). The surviving cell is exactly hatch 4,
  now with a sharpened necessary condition: a non-trivial, non-congruence, constant-on-primes
  character that is $\operatorname{poly}$-samplable without naming a prime. **None known.**

**Finite-state placement [settles round-8 B-i].** $\Omega$ is **not $k$-regular** for any $k$
(no finite-state transducer computes it from the base-$k$ digits) — **unconditional**, via
Müllner's Möbius-orthogonality theorem (the clean $\mu$-route the referee supplied: if
$\lambda=(-1)^\Omega$ were automatic then $\frac1x\sum_{n\le x}\lambda\mu\to 6/\pi^2\ne0$,
contradiction); $\omega$ likewise modulo the automatic-multiplicative classification
(Klurman–Kurlberg), both confirmed by a $k$-kernel rank blow-up. A new (modest) lower-bound
instrument, logically **orthogonal** to Green's $\mathrm{AC}^0$ bound. **[proved ($\Omega$);
proved modulo a cited classification ($\omega$) + empirical]**

---

## 5. What any successful algorithm must do

The barrier map yields a concrete, falsifiable guard-rail. A $\operatorname{poly}(\log N)$
algorithm for $\omega$ (or SEMIPRIME) must do **one** of:

1. **Produce a factor** — i.e. use hatch 1 (split). Then $\omega\in\mathrm P\Rightarrow$
   FACTOR$\in\mathrm P$ *for that method*: it is a factoring algorithm, and (if
   unconditional) would break RSA. Every rank/character/class-group route that "works" does
   so only by landing here.
2. **Use a genuinely new primitive outside $\mathcal O^+$** — a *hatch-4* operation that
   reads a single large-prime coordinate of $V(N)$ **without** naming the prime, and is
   *none of*: generic ring arithmetic, a split, congruence data (RED), or a prime-symmetric
   divisibility predicate (IDZ). **No such classical primitive is known, and round 7 closed
   every candidate anyone has named** (§4.4): lattice reduction, the real-quadratic
   regulator, and quantized topological/$\eta$-defects all collapse into hatch 1 + magnitude +
   congruence. The two "alternative perspectives" Sera flagged are provably *not* it: $\log N$
   is Archimedean magnitude ($\omega\ne F(\log N)$, `real-arith.md`), and Fourier over
   $\mathbb Z/N$ is CRT-blind or a divisor-index (= split). The sharpest open shape for a
   hatch-4 primitive is a **non-multiplicative functional additive over the primes, scaling as
   $c\cdot\omega$** (not $c^\omega$, not rank-1) — `semiprime-aks.md` §6's crack, re-derived
   independently in round 8.

Equivalently: any factor-free, $\omega$-sensitive invariant must live in the **global
integer structure over $\mathbb Z$ of a matrix whose entries are reductions mod $N$** — the
one experiment `real-arith.md` §4 and `integer-rank.md` isolated and then closed negatively
— *not* in any scalar read off $N$ itself. **[proved / empirical, per the notes above].**
For RSA specifically: a split-free oblivious $\Omega\in\mathrm P$ is impossible in the
model; a splitting one *is* a factoring algorithm; only a true out-of-model primitive would
be both real and RSA-safe.

---

## 6. Open questions, ranked

1. **Make the bare-$\omega$-oracle separation unconditional (or refute it).** The algebraic
   spine is unconditional (§4.3), and **after the Nov 2026 GRH proof the hardest analytic input
   — GRH for a single large modulus, long flagged as the one obstruction no averaging removes —
   is discharged**, together with BV. What remains is a *single* unproved input: **make (H3)
   Erdős–Kac-in-sub-bands rigorous** (and, for the adaptive case, in its uniform-over-histories
   form). A clean *no* (counts are strictly weaker than factoring) would place the project's target
   *below* factoring and strongly support "$\omega\in\mathrm P$ is plausible and
   RSA-safe." The separation now covers **polynomial-query *and structured* general-integer
   adversaries** (round 8, §4.3); the still-open piece is the **fully unstructured** query
   class, where the proposed EH is **circular** (it restates the conclusion) — so the real sub-
   problem is to *derive* unstructured-query blindness from an oracle-free fact, or prove
   unstructured queries genuinely add power. *(Highest value; the algebraic spine is done.)*

2. **The OCC adaptive-schedule clause — now largely relocated, not open on its own** (round 9,
   §4.5). The hybrid reduction removes the *algebraic* adaptivity unconditionally, and RED-only
   adaptivity is dead unconditionally; what remains for true primes is not adaptivity but a
   **worst-case-history uniformity of Erdős–Kac** — and *only* EK: its GRH/BV companions are
   now theorems, and the GRH coordinate needs no strengthening (Alpöge's GRH is for all
   characters; CRT keeps each conditioned event a single-modulus AP, §4.5). The open task is
   therefore to establish the uniform-over-histories form of EK-in-sub-bands — which then
   certifies both the non-adaptive and the adaptive separation at once. *(Merges into #1.)*

3. **Find a hatch-4 primitive — or prove none exists.** Round 7 (§4.4) closed every named
   candidate (lattice reduction, real-quadratic regulator, Dedekind/$\eta$-defects), so the
   question is now sharply posed: is there a factor-free, $\omega$-sensitive operation that is
   neither congruence, nor prime-symmetric, nor a split, nor magnitude? The honest expectation
   is no, but a proof the hatches are exhaustive (for a well-defined primitive class) would be
   a real structural theorem, and a *positive* answer the breakthrough. Round 9 sharpened the
   target from the additive side (§4.5): the only unrealized shape is a **non-trivial,
   non-congruence, constant-on-primes character, $\operatorname{poly}$-samplable without naming
   a prime** ($g\equiv c$ in the additive fork; $\approx c\cdot\omega$); the arithmetic-derivative
   ($g=1/p$) route is closed, as it factors semiprimes. Remaining sub-target: does
   $\operatorname{rank} H_N\le1$ extend from quadratic to cheap order-$\ell$ characters (the one
   crack in `hardness.md` Thm 1)? *(The $k$-regular finite-state placement is now settled —
   §4.5 — $\Omega,\omega$ are not $k$-regular, a completed negative, not an open target.)*

4. **SEMIPRIME $\in\mathrm P$ directly** — the smallest open wedge, with no reduction known
   either way to factoring. Separating $\omega=1$/$\omega=2$/$\omega\ge3$ would already be
   striking. The SOS/Lasserre probe (`sos-degree.md`) found *no* primality$\leftrightarrow$
   semiprimality degree gap at reachable sizes; the airtight within-system control (a
   $k$-th-power predicate vs $\Omega\le k$ in one layout) is the next experiment, and a
   provably-zero gap would itself be a clean negative ("the count-vs-witness cliff is
   invisible to bounded-degree SOS").

5. **Upgrade the empirical $\mathrm{AC}^0$ flatness of $\omega\bmod2$** to a
   $\operatorname{poly}(\log)$-degree lower bound for a *fixed* dyadic window, via
   Green/Bourgain. Diagnostic, not an algorithm, but it would harden the hardness side.

6. **Back-port the oracle-factoring and Ramanujan-expansion citations into `known.md`**
   (Morain–Renault–Smith 2018; Dąbrowski–Pomykała–Shparlinski 2019; Maurer 1996; the
   Cohen–Ramanujan line) and keep `triage.md`'s verdict rows current. *(Housekeeping.)*

---

## 7. Bottom line for the PI

The project has **not** settled whether $\omega/\Omega\in\mathrm P$, and has been honest
that it hasn't. What it has produced is:

- a **complete, unified barrier map** (split-or-blind; the model $\mathcal O$; the rank
  pincer; the three hatches) explaining *why* every natural approach — analytic, Fourier,
  log-scale, rank/spectral, class-group, sparsity, proof-complexity — fails, each reduced
  to either factoring or $\omega$-blindness, with prior art correctly credited;
- one genuinely new conditional structural result — **a bare $\omega$-oracle does not factor
  $N$ against polynomial-query and structured general-integer adversaries**, with an
  unconditional, query-form-free algebraic spine; its analytic hypothesis stack, formerly
  (GRH + BV + EK-in-sub-bands), **has collapsed to Erdős–Kac-in-sub-bands alone** after the
  Nov 2026 GRH proof; the fully *unstructured* query case stays open (its EH is circular) —
  which, if completed, places the target *below* factoring;
- a precise guard-rail: **any winning algorithm must either factor (hence break RSA, if
  unconditional) or use a primitive no one has exhibited.**

The strongest *unconditional* facts have **grown** with the GRH proof — the coprimality
dichotomy and consistency gate; generic-ring simulability; and now the **modular full-law
blindness and giant-prime-bit blindness** (formerly GRH-conditional); the mean-blindness and
$O(1)$-entropy confinement were already unconditional. The headline words ("closed", "tight",
"fully blind") are now accurate at the **full-law level modulo one input** — Erdős–Kac-in-sub-
bands — rather than modulo the whole {GRH, BV, EK} stack. The live frontier is singular and
well-isolated: the **counting-oracle vs factoring separation** — and, after round 9 *and* the
GRH proof, its remaining content is a **single distributional law (EK-in-sub-bands) holding
uniformly (adaptive case included)**, not a stack and not a separate adaptivity gap.

---

## 8. The three most promising next directions (my honest judgment)

Nine rounds in, the barrier map is essentially complete and round 9 cleared the long-standing
adaptivity gap. Ranked by expected value — likelihood of a real result (either way) times its
significance:

1. **Make Erdős–Kac-in-sub-bands rigorous — now the *sole* analytic gate, and it carries the
   adaptive case too.** The Nov 2026 GRH proof discharged H1 (and BV was already a theorem), so
   the whole analytic stack has collapsed to **one unproved input: EK-in-sub-bands**. Round 9
   (§4.5) showed adaptivity is not a separate gap: the hybrid dissolves it algebraically,
   leaving only a demand that *EK* hold **uniformly over adaptively-selected value sequences and
   $\operatorname{poly}(n)$ conditionings** (its GRH/BV companions now theorems, the GRH part
   needing no strengthening). The concrete program: prove Erdős–Kac-in-sub-bands — first along
   the *structured* sequences ($\lfloor N/a\rfloor$, $\lfloor\alpha N\rfloor$,
   $\lfloor\sqrt{cN}\rfloor$), in the mature BV/EK area — in that *uniform* form. One analytic
   advance here certifies the non-adaptive *and* adaptive separation at once, for the
   polynomial + structured classes, leaving no GRH to remove. Highest leverage and most likely
   to yield a clean theorem near-term — and markedly closer to reach now that GRH is settled.

2. **Close the unstructured-query gap non-circularly.** The separation's one genuinely open
   query class is the fully unstructured (digit-scramble) circuits, where the proposed EH is
   **circular** (it restates the conclusion). For structured queries, residue-measurability
   *derives* blindness from an oracle-free fact; the real question is whether an analogue can be
   *derived* for unstructured circuits — or whether unstructured queries genuinely add power (a
   result either way). Harder than (1), but it is the honest boundary of the headline result.

3. **The one live constructive opening — the $c\cdot\omega$ cell.** Every primitive class is
   closed *except* one shape: a **non-trivial, non-congruence, constant-on-primes character,
   $\operatorname{poly}$-samplable without naming a prime** — the additive fork's
   COLLAPSE-to-$\omega$ cell (§4.5), equivalently `semiprime-aks.md` §6's crack and the elusive
   hatch 4. Round 9 sharpened its necessary condition and closed the arithmetic-derivative
   sub-route (it factors semiprimes); the finite-state lower bound ($\Omega,\omega$ not
   $k$-regular) is now settled. If a $\operatorname{poly}(\log N)$ algorithm exists at all, it
   lives in this one cell. Lowest probability, highest payoff — the moonshot, worth a bounded
   honest attempt, where (1)–(2) are the consolidation that completes the separation.

My overall read: the center of gravity has shifted decisively from "find the algorithm" to
"complete the separation," and round 9 removed the obstacle everyone expected to be hardest
(adaptivity) by showing it was mis-attributed. Directions 1–2 are where the next *provable*
results are; direction 3 is the only remaining path to the original conjecture — keep it alive,
but the honest expectation is a completed separation (counting below factoring), not an
algorithm.

---

*Sources consolidated: `literature/known.md`, `literature/triage.md`; `work/` notes
`unified-barrier`, `jacobi-escape`, `semiprime-aks`, `gcc`, `gcc-archimedean`,
`oracle-separation`, `consistency-gate`, `general-queries`, `lattice-hatch4`,
`adaptive-schedule`, `additive-functional`, `hardness`, `classgroup`, `frobenius`,
`integer-rank`, `rank-descent`, `reciprocity`, `higher-reciprocity`, `real-arith`,
`ramanujan-fourier`, `compressed-sensing`, `average-case`, `sos-degree`, `bare-counts`;
`ideas/round7-hatch4`, `ideas/round8-unanchored`; and `work/referee-report.md` (through its
round-10 addendum, which audits the GRH discharge), whose verdicts govern all labels above.*

*GRH status (status callout, §4.3, §4.5): L. Alpöge, "Remark" (announcement, 20 Nov 2026,
alpo.ge/remark.pdf), proof found with Anthropic's Claude; Lean formal development with
independent verification tracked at `math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/`
(M. Rubinstein, checks 21 & 26 Nov 2026; further checks by A. Sutherland (MIT), E. Arledge,
and the `nanoda` kernel); compact Lean re-proof by L. Sernau et al. (Anthropic),
`github.com/lsernau/grh-lean`, 25 Nov 2026. Covers RH and GRH for **Dirichlet $L$-functions**;
Lean-verified, not yet journal-peer-reviewed as of this writing.*
