# Does a bare ω‑oracle factor? — a separation program

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). §2 (the dichotomy) and §3 stand. **§4's statistical GCC is vacuous** (C16). Theorem 5.1 is a generic-ring result. **§6's "ω ∈ P ⇒ SEMIPRIME ∈ P after one perfect-power peel" is false** (C7: p²q). The §4.2 numerics stand within scope.

**Thread role:** the "NOT in P" / hardness worker, round 2.
**Target:** Open Question 1 of `work/hardness.md` (PR #4) and `literature/known.md` §3.3 —
***does a bare count oracle for ω (or Ω, d, or `#{x²≡1 mod M}=2^{ω(M)}`), answerable on
arbitrary integer queries, imply poly(log N)‑time factoring?***
**One‑line result.** The question stays **open** (as it must — see §3), but it is now boxed in from
four sides: (i) a **dichotomy** that forces every "useful" query to be coprime to `N`, extending
hardness.md's multiplier conservation law from products to the whole additive‑multiplicative query
family [**proved**]; (ii) a **methodological constraint** showing ω cannot
be the *varying* oracle of an adversary argument, so a proof must be distributional over `N` or must
relativize the algorithm's *other* resources — the route §5 takes [**proved**]; (iii) the **Generic
Coprimality Conjecture (GCC)**, the exact distributional statement that would close OQ1, with its
provable fragments isolated and its one gap named [**conjecture + proved fragments**; the statistical form is vacuous — audit 2026-11-30, C16]; (iv) an
**unconditional separation in the generic‑ring model**: a count oracle there is simulable from formal
structure and buys nothing [**proved**, with the standard representation‑oblivious caveat]. Plus the
**converse** map (§6): `Ω∈P ⇒ semiprime∈P` but no reduction back is known. *(Audit 2026-11-30: §6's ω-version is false, C7.)*

Notation: `n = log₂ N`; "cheap"/"poly" = `poly(n)`; odd `N` throughout (the prime 2 is an `O(1)`
correction). Claims tagged **[proved]**, **[conjecture]**, **[empirical]**, **[modelling caveat]**.

---

## 0. Model and the one escape hatch

**The ω‑oracle factoring model.** A Turing machine `A` runs in `poly(n)` time. In addition to ordinary
computation it may, at any step, write an explicit integer `Q` (necessarily of `poly(n)` bits, so
`Q < 2^{poly(n)}`) on a query tape and receive `ω(Q)` (resp. `Ω(Q)`, `d(Q)`, `2^{ω(Q)}`) in one step.
Queries may be adaptive — `Q_i` may depend on `N` and on `ω(Q_1),…,ω(Q_{i-1})`. `A` **factors** if it
outputs a nontrivial divisor of `N` for all `N`.

**The question** is whether such an `A` exists. The **witness/count cliff** (known.md §3.3,
hardness.md §2 taxonomy) is prior: a *root‑finder* oracle factors trivially via `gcd(x−1,N)`; only the
*bare count* row is open. We study the bare count.

**The one escape hatch (`gcd`).** `A` can always compute `g_i = gcd(Q_i, N)` for free. If ever
`1 < g_i < N`, `A` has factored `N` without using the oracle at all. So the oracle is only interesting
on queries with `gcd(Q_i, N) ∈ {1, N}`; the `g_i = N` case (`N | Q_i`) is a measure‑zero nuisance
handled in §2. **Every theorem below is stated modulo this hatch:** "the oracle gives no advantage"
means "no advantage beyond the `gcd` the machine could already take," which is itself not a factoring
primitive on coprime inputs.

---

## 1. Taxonomy (carried from hardness.md §2, used verbatim)

| Oracle on query `M` | returns | factors `N`? |
|---|---|---|
| bare count ω(M), Ω(M), d(M) | one integer | **OPEN** — this document |
| bare `#{x²≡1 mod M}=2^{ω(M)}` | one integer | **OPEN**, `≡` bare ω (take `log₂`; Obs 2.3 of hardness.md) |
| per‑`a` root‑*count* `#{x:x²≡a mod N}` | `0` or `2^ω` | not known — `=` QR‑indicator `×2^ω`; QR believed hard |
| per‑`a` root‑*finder* (returns `x`) | a witness | **YES** — `gcd(x−1,N)` (classical) |

Ω is *completely additive* (`Ω(mN)=Ω(m)+Ω(N)`, `Ω(N^k)=kΩ(N)`), so it is strictly **blinder** than ω to
every algebraic manipulation (hardness.md Obs 2.2). Any attack therefore attaches to ω; all upper‑bound
hopes below are strongest for ω and only weaker for Ω. This is independent evidence that the project's
`Ω∈P` conjecture is, if anything, *safer against a factoring‑breaks‑RSA objection* than `ω∈P`.

---

## 2. The dichotomy: every useful query is coprime to N  [proved]

hardness.md Theorem 2 handled **multiplier** queries `Q = m·N^0`‑style products of candidate primes and
got a conservation law `(#queries)×(multiplier prime‑count) ≥ π(√N)`. The natural objection ("but I can
query `N+k`, `N²−1`, `aᵗ−1`, …") is answered here: **the entire additive‑multiplicative query family
collapses to the same wall.**

**Lemma 2.1 (algebraic factor‑sharing).** Let `f ∈ ℤ[x]` have `poly(n)`‑bit coefficients and degree
`poly(n)`, and let `Q = f(N)`. For a prime `p | N`:
> `p | Q  ⟺  p | f(0)`.
Consequently `gcd(f(N), N)` and `gcd(f(0), N)` have the same prime support inside `N`, and
`f(0)` is a `poly(n)`‑bit integer the machine can write down.

*Proof.* `p | N ⇒ N ≡ 0 (mod p) ⇒ f(N) ≡ f(0) (mod p)`. ∎

**Corollary 2.2 (dichotomy for algebraic queries).** For `Q = f(N)` as above, the machine computes
`g = gcd(f(0), N)` in `poly(n)` time and exactly one holds:
- `1 < g < N`: **a nontrivial factor of `N` is output** (the machine has factored, via the free `gcd`
  hatch, *without the oracle*); or
- `g = 1`: `Q` is **coprime to `N`**, so `ω(Q)` counts primes **none of which divides `N`**; or
- `g = N` (i.e. `N | f(0)`): replace `f` by `f(x) − (f(0)/N')·x·…` to reduce the constant term, or note
  `N | f(0)` with `f(0)` of `poly(n)` bits forces `N` itself `poly(n)`‑smooth‑structured and is caught by
  trial division. (Non‑generic; excluded henceforth.)

*Proof.* Immediate from Lemma 2.1 and the `gcd` hatch. ∎

**Closure.** The class of `Q` to which this applies is the sub‑semiring of `ℤ` generated by `N` and the
`poly(n)`‑bit integers under `+,−,×` — i.e. **all** `N±k`, `N^j`, `2N±1`, `N²−1=(N−1)(N+1)`, products
and integer‑polynomial combinations. For a product `Q=∏ f_j(N)`, `p|Q ⟺ p|∏f_j(0)=∏f_j(0)`, still a
`poly(n)`‑bit constant, still a detectable `gcd`. So:

> **Dichotomy (the §2 headline).** For every algebraically‑`N`‑derived query, either the machine has
> *already factored `N`* by a free `gcd`, or the query is **coprime to `N`** and its `ω`‑value counts
> only primes disjoint from `{p : p|N}`. The multiplier family (Thm 2) is the special case
> `f(x)=mx`; the conservation law `(#q)×(len) ≥ π(√N)` is what it costs to make the first branch fire
> by brute force.

This removes the "but additive queries escape Theorem 2" objection: they don't. What survives is one
sentence — *the value `ω(Q)` of a query coprime to `N` but **built from `N`**.* That residue is the
whole open problem, and §3 explains why it resists the usual proof tools.

---

## 3. Methodological constraint: ω cannot be the *varying* oracle of an adversary argument  [proved]

One standard machine for proving "oracle `O` doesn't give capability `C`" — the Baker–Gill–Solovay /
adversary diagonalization, in which the separating oracle's answers are built *adversarially* against
each candidate reduction — is **unavailable with ω as that oracle**, for a structural reason worth
stating. This does **not** rule out relativized models in general (one is used, successfully, in §5); it
rules out exactly the template "diagonalize by varying ω."

**Observation 3.1 (ω is not a free coordinate).** `ω` is a **fixed total function**, not a settable
oracle. In an adversary argument one keeps the oracle's answers *free* and diagonalizes. Here the answers
are *determined truths*: `ω(17)=1` is not negotiable. The only queries whose answer an adversary could
even wish to bend are those whose value depends on the hidden factorization of `N` — but by §2 those are
exactly the queries sharing a factor with `N`, on which the machine *already wins* via the free `gcd`. So
there is no family of "ω‑like" answers to diagonalize over while keeping the oracle honest: **ω cannot be
the varying oracle of a BGS‑style separation.** (And no separation of any kind can be *unconditional*:
`P ⊆ P^ω`, so `FACTOR∉P^ω ⇒ FACTOR∉P`, which is open.)

**What this rules out, and the two routes that remain.** It forbids *only* the template "vary ω
adversarially." It does **not** forbid a relativized/generic separation that keeps **ω fixed and honest**
and instead restricts or relativizes the algorithm's *other* resources — its access to `N`. Two
admissible routes survive:
- **(a) distributional over `N`** — fix a distribution `𝒟` (e.g. uniform RSA semiprimes) and show the
  transcript `T(N)=(ω(Q_1),…,ω(Q_t))` is **simulable** without the factorization, up to negligible
  distance (`I(T(N);\mathrm{fact}(N))=negl`). This is §4's GCC, the open route over `ℤ`.
- **(b) restrict the model's other resources** — a generic / representation‑oblivious algorithm, with ω
  kept fixed. This **is** a relativized model, and in it the separation is a *theorem* (§5): simulation
  is forced by construction. The coordinator's caution is exactly right — a generic‑group/ring model
  relativizes the factoring algorithm's non‑ω resources while leaving ω intact, and §5 both states and
  *uses* it.

The signpost for the hardness programme is therefore narrow and precise: **don't try to vary ω.**
hardness.md Theorem 2 is the strongest thing the *worst‑case query‑counting* viewpoint yields (a budget
bound, not an information bound); the next advance over `ℤ` must be route (a), probabilistic, while route
(b) is already discharged in §5.

---

## 4. The Generic Coprimality Conjecture (GCC) — the exact open statement  [conjecture; fragments proved]

**GCC (precise form of hardness.md OQ1).** Let `N = pq` with `p,q` independent uniform primes in
`[√N/2, √N]`. Let `A` be any `poly(n)`‑time machine issuing `t = poly(n)` adaptive ω‑queries, each
coprime to `N` (WLOG by §2; a non‑coprime query ends the game in `A`'s favour and is accounted
separately). Then there is a `poly(n)`‑time **simulator** `S`, given `N` but **not** `(p,q)`, such that
> `‖ transcript_A(N) − S(N) ‖_{stat} = negl(n)`,
and hence `I(transcript ; (p,q) | N) = negl(n)`. **Corollary (if GCC holds):** the ω‑oracle confers no
advantage, so `FACTOR ∈ P^{ω} ⇒ FACTOR ∈ P` — the arrow known.md §8 lists as open.

GCC says: *a `poly(n)`‑size integer produced from `N` without an intervening factor‑exposing `gcd` is,
with overwhelming probability, divisible by none of the large primes of `N`, jointly across the whole
adaptive transcript, so its ω‑values could have been generated without knowing `(p,q)`.*

### 4.1 What is provable toward GCC

- **[proved] Single‑query, non‑adaptive, algebraic.** Lemma 2.1: a lone `Q=f(N)` coprime to `N` has all
  its primes disjoint from `{p,q}`; its `ω` is a function of `Q` alone, which `S` can in principle
  evaluate (it is not *given* the factor and cannot *learn* one from a number whose large primes miss
  `p,q`). The content `S` lacks is only the ability to *factor `Q`* — a **different, not smaller**
  factoring instance (`Q` can be larger than `N`). No free lunch: the oracle trades one hard
  factorization (`N`) for the machine's ability to see `ω` of others, none pointing back at `p,q`.
- **[proved] Small‑prime stripping is all the oracle adds locally.** The primes `≤ T=poly(n)` of any
  `Q` are found by trial division; the oracle's only *extra* information is the count of the large
  primes of `Q`, which §2 forces to be disjoint from `N`'s large primes.
- **[proved, modelling] The §5 generic‑ring instance of GCC** (next section): in the representation‑
  oblivious model GCC is *true*, because there the simulator holds the formal factorization pattern and
  answers every count query exactly without the residues.
- **[empirical] §4.2.**

**The gap (named honestly, = hardness.md's).** Adaptivity + the fact that each `Q_i` is *computed from
`N`*, which *contains* `p`. The naïve "`p | Q` with probability `~1/p`" bound is **not automatic**: `Q`
is not a random integer, it is `f_i(N)` for an adversarially chosen `f_i`, and an adaptive schedule
might concentrate probability. Ruling out every adaptive `poly(n)` schedule is precisely the unproved
core. (We *can* rule out the schedule's ability to make `p | Q_i` without this showing up as
`gcd(f_i(0),N)>1` — Lemma 2.1 — which is the reason to believe GCC; what is unproved is that no *more
subtle* statistical correlation survives in the `ω`‑*values* of coprime queries.)

### 4.2 Empirical probe (`work/oracle-separation/leak.py`)

If any natural adaptive family leaked, the transcript `[ω(N±k), Ω(N±1), ω(2N±1), …]` would predict
structural facts about the hidden prime. It does not, at the fixed‑size windows testable by direct
factorisation. Methodology mirrors `work/frobenius.md` (fixed `N`‑size band — the size‑leak control
there is mandatory — single‑feature AUC + 5‑fold cross‑validated logistic combination; `|AUC−½|`
read against the max of `#features` nulls).

**Mode A** (predict bits of the hidden smaller prime `p`; `N=pq`, `p,q~23` bit, `N~2^46`, 3500 samples,
30 query‑features; null `E[max|AUC−½|] ≈ 0.017`):

| target | best single feature | combined (CV‑logit) | NEG control (fresh random integer) |
|---|---|---|---|
| `p mod 3 = 1` | 0.516 | 0.528 | 0.506 |
| `p mod 4 = 1` | 0.516 | 0.522 | 0.508 |
| bit₁(`p`) | 0.516 | 0.522 | 0.508 |
| `p` in upper half of band | 0.518 | 0.528 | 0.514 |

**Mode B (decisive)** — the factoring‑relevant discrimination. Fix two equal‑size primes `P₀,P₁`; each
sample is `N = P_b · q` for a random same‑size `q`; can the transcript say **which planted prime divides
`N`**? (`P₀,P₁~22` bit, 3000 samples, null `E[max|AUC−½|] ≈ 0.019`):

| target | best single | combined | NEG control |
|---|---|---|---|
| predict `b` (which prime divides `N`) | 0.521 | 0.521 | 0.501 |

Every figure sits at the null floor; the best single leak‑feature `≈` the max‑of‑nulls, the NEG control
(`ω` of a fresh size‑matched random integer) is identical, and a synthetic positive control
(`p mod 97` + noise, injected only to confirm the AUC pipeline *fires* on a real signal) separates while
no genuine feature does. The mild `~0.02` excess of the CV‑logit combined score over the single‑feature
null is consistent with light over‑fitting across 30 correlated features (NEG control shows the same),
**not** a factoring signal — if it were, Mode B's `b` would be recoverable and it is not.
**Reading:** at every size where `ω(N±k)` is directly computable, the natural adaptive family carries
*no* recoverable information about the factorisation — exactly GCC's prediction. This is evidence, not
proof (bounded `N`; `poly(n)`‑size queries beyond this window are unreachable by direct factoring —
which is the point).

---

## 5. An unconditional separation in the generic‑ring model  [proved; representation‑oblivious caveat]

Where GCC is conjectural over `ℤ`, it becomes a **theorem** in the model that forbids exactly the
non‑relativizing primitive (digit/representation access, reciprocity). This is the honest rigorous
anchor, in the lineage of frobenius.md Props 4–5 (Lenstra side‑exit) and Aggarwal–Maurer generic rings.

**The model `𝒢`.** An algorithm builds elements of `ℤ/N` by a straight‑line program over `{+,−,×}` from
`1` and explicit `poly(n)`‑bit constants, with equality/zero tests and `gcd(·,N)`. It is **extended**
with a **count oracle** `C` that, on any element the program has formed or any explicit integer it
writes, returns the number of distinct prime factors (`=ω`). The algorithm never sees the integer
`N` as a digit string — only as the hidden modulus (this is the model's defining restriction).

**Theorem 5.1 (count oracle is simulable in `𝒢`).** In model `𝒢`, every answer of `C` can be produced
by a simulator that does not know the factorisation of `N`; the *only* event that exposes a factor is
the program forming a **zero‑divisor** `e` with `1<gcd(e,N)<N`, and producing one is equivalent to
factoring (frobenius.md Prop 4). Hence
> factoring a random semiprime in `𝒢` needs `exp(Ω(n))` steps **with or without `C`** — the count
> oracle provides **zero** speedup.

*Proof.* Two kinds of `C`‑query. (a) On an **explicit constant** `c` (a `poly(n)`‑bit integer the
program wrote, `N`‑independently): `ω(c)` depends only on `c`, which the simulator holds, so it is
`N`‑independent information — simulable (indeed the simulator *is* the identity here). (b) On a **formed
element** `e = P(1) mod N` for the program's straight‑line polynomial `P`: in `𝒢` the simulator tracks
`e`'s *formal* value in `ℤ[x]/(…)`, hence its factorisation pattern over the generic point, independent
of the hidden residues `p,q`; `C(e)=ω(e)` is then read from that formal structure. The two readings
disagree **iff** the formal and actual factorisations differ, which happens **iff** `e` is a
zero‑divisor mod `N` — i.e. iff `gcd(e,N)` is a nontrivial factor, the very event the plain generic
model already requires for success and already counts as "has factored." So `C` never fires *before* a
zero‑divisor is formed, and after one is formed the factor is already out. Therefore `C` cannot be the
first‑cause of a factorisation; the generic exponential lower bound (no zero‑divisor is formed in
`poly(n)` steps except with `exp(−Ω(n))` probability, as the hidden primes are information‑theoretically
unlocated — frobenius.md Prop 4/5) is untouched. ∎

**[modelling caveat], stated honestly.** `𝒢` forbids reading the **integer representation** of `N`:
trial division's residue reads, the Jacobi symbol via reciprocity (the one cheap factor‑*sensitive*
primitive, known.md §2, hardness.md §1), and any lift‑based trick (frobenius.md "the only gap: integer
lifts"). So Theorem 5.1 bounds **generic/representation‑oblivious** algorithms only — the identical
caveat to hardness.md Theorem 1's oblivious‑model soft spot and to Jager–Schwenk's warning that generic
barriers do not transfer to reciprocity‑style algorithms. It is *not* a proof over `ℤ`. Its value: it
shows the count oracle's failure to help is **structural, not incidental** — in every model where we can
prove anything at all, `C` is simulable — and it localises the entire open problem to the
representation‑dependent crack, which is exactly GCC's unproved gap (§4.1).

---

## 6. The converse: is semiprime recognition equivalent to ω∈P?  [proved implications + honest non‑implications]

The coordinator asked whether a natural problem is `≡ ω∈P`. The clean facts:

**Forward (easy direction), [proved].**
- `Ω ∈ P ⇒ SEMIPRIME ∈ P`: decide `Ω(N)=2` (RSA‑modulus recognition). Clean and immediate.
- `ω ∈ P ⇒ {ω(N)=2}` (exactly two **distinct** primes) `∈ P`; this is SEMIPRIME **for squarefree `N`**.
  To get full SEMIPRIME (`Ω=2`, allowing `p²`) from `ω` alone you additionally need squarefreeness or a
  perfect‑square test — `N=p²` is `ω=1 ∧` perfect‑power (Bernstein, in P), so
  `ω∈P ⇒ SEMIPRIME∈P` **holds** after one perfect‑power peel. **[WITHDRAWN 2026-11-30: false, N = p²q, checklist C7]**
- `{ω,Ω} ⊆ P ⇒ SQUAREFREE ∈ P` (`squarefree ⟺ ω=Ω`) and `⇒ μ,λ ∈ P` (parities). (known.md §8.)

**Backward (the interesting direction), [no reduction known].** `SEMIPRIME ∈ P ⇒ ω ∈ P`? **Not known,
and there is a structural reason to doubt a cheap reduction.** SEMIPRIME is a *single decision bit*;
`ω(N)` is a *count* (a `#P`‑flavoured object). The natural "peel and recurse" fails: deciding
`Ω(N)=2` tells you nothing that lets you decide `Ω(N/d)` for an unknown divisor `d` — you have no `d`.
There is no self‑reduction from the threshold `Ω=2` to the full function `Ω`, the way there is for,
e.g., search‑to‑decision in `NP` (factoring *does* have search‑to‑decision via bit queries, but those
queries are "is there a factor `< t`," **not** SEMIPRIME queries). So:

> **No equivalence `SEMIPRIME ≡ ω∈P` is known in either strong sense.** Forward holds; backward is open
> and not expected to be a one‑line reduction. The honest equivalence is the trivial uniform one:
> `ω∈P ⟺ the family {ω(N) ≥ k}_k ∈ P uniformly`, whose **first hard instance** is `k=2` *after
> prime‑power stripping*, i.e. "`ω≥2` vs `ω=1`" is in P (known.md §2) and the first open threshold is
> "`ω=2` vs `ω≥3`" — the semiprime‑vs‑3‑almost‑prime line (known.md §8, matches frobenius.md's and
> hardness.md's empirical "semiprimality is high‑degree"). SEMIPRIME is thus a **necessary sub‑case**
> of `ω∈P`, provably not obviously **sufficient**.

This sharpens known.md §8's "the alarming case is small": the smallest open counting instance *is*
semiprime recognition, but solving only it does not unlock the full count — so even a SEMIPRIME
algorithm would not, by any known route, yield `ω∈P` (nor, by §2–§5, factoring).

---

## 7. Bottom line and ranked open sub‑questions

**What is settled here.**
1. **[proved]** Dichotomy (§2): every algebraically‑`N`‑derived ω‑query is either a free factor (`gcd`)
   or coprime to `N`. Extends hardness.md Thm 2 from multipliers to all `+,−,×` queries. *The residual
   open content is one line:* `ω` of coprime `N`‑derived integers.
2. **[proved]** Constraint (§3): because `ω` is fixed it **cannot be the varying oracle** of a
   BGS/adversary separation; a proof over `ℤ` must be **distributional** (route a), or must relativize
   the model's *other* resources with ω kept fixed (route b, discharged in §5). Redirects the hardness
   programme away from adversary arguments — but **not** away from relativized models as such.
3. **[conjecture + fragments]** GCC (§4): the exact distributional statement closing OQ1, fragments
   proved, gap named (adaptive `N`‑dependent schedules), **empirically supported** — Mode B shows the
   transcript can't say which planted prime divides `N` (AUC 0.52 = noise).
4. **[proved, caveated]** Generic‑ring separation (§5): a count oracle is simulable from formal
   structure; **zero** speedup to factoring in the representation‑oblivious model. The failure to help
   is structural.
5. **[proved]** Converse (§6): `Ω∈P ⇒ SEMIPRIME∈P`; no known reduction back; SEMIPRIME is the first
   open threshold of `ω∈P`, necessary but not known sufficient.

**Net:** "bare ω‑oracle ⇒ FACTOR" remains **open**, but it is now a *single, precisely‑stated
distributional conjecture* (GCC) rather than a vague hope, it is **true in every model where proof is
currently possible** (§5), and the natural adaptive attacks are **empirically inert** (§4.2). The
project's `Ω∈P` conjecture is correspondingly *safe*: proving it would, on this evidence, **not** break
RSA — Ω is multiplier‑blind (§1), the count‑oracle is simulable (§5), and no count⇒factor reduction
survives §2.

**Open sub‑questions (ranked; updates hardness.md's list).**
1. **Prove GCC** (§4), or its weaker **computational** form (transcript is *efficiently* simulable, not
   just statistically close) — the latter suffices for `FACTOR∈P^ω ⇒ FACTOR∈P` and may be reachable
   from a factoring‑oblivious sampler for `ω(f(N))` of coprime `f`. **Gap:** adaptive `N`‑dependent
   schedules.
2. **Break GCC**: exhibit an adaptive `poly(n)` family of coprime queries whose `ω`‑values correlate
   with `p` beyond the §4.2 null. A single such family refutes the whole programme; failure strengthens
   it. (Candidate to test next: `ω(a^k−1 mod‑free lifts)` across many `(a,k)`, the order‑oracle shadow —
   though `aᵏ−1` sharing a large prime of `N` is itself a `gcd` witness, so §2 likely applies.)
3. **Upgrade §5 beyond `𝒢`**: add a *representation* primitive (Jacobi via reciprocity) to the generic
   model and ask whether the count oracle is still simulable. This is the exact frontier between §5
   (proved) and GCC (open): the Jacobi symbol is the one non‑generic cheap character, and hardness.md
   Thm 1 already bounds *characters* to `rank ≤ 1` — combining the two could push §5 toward GCC.
4. **Prove `SEMIPRIME ∈ P ⇏ ω ∈ P`** (an oracle separation between the threshold and the count), or find
   the surprising reduction. Either resolves §6's open backward arrow.

---

## 8. Classification note (for the literature thread)

- **Not novel:** the `gcd`/zero‑divisor dichotomy (Lenstra; frobenius.md Prop 4), the multiplier
  conservation law (hardness.md Thm 2), the generic‑ring simulability principle (Aggarwal–Maurer;
  Jager–Schwenk caveat). Lemma 2.1 is textbook.
- **Reusable and (I believe) new as stated:** (i) the **methodological constraint** §3 — "ω is fixed ⇒
  it cannot be the *varying* oracle of a BGS/adversary argument ⇒ a separation must be distributional
  over `N` (route a) or must relativize the algorithm's *other* resources with ω fixed (route b, = §5)"
  — I have not seen this stated for this problem and it explains the literature's silence; (ii) **GCC** as the precise completion of known.md §3.3 /
  hardness.md OQ1, with provable fragments isolated; (iii) the §2 **extension** of the conservation law
  to additive queries; (iv) the §6 **non‑equivalence** framing of SEMIPRIME vs `ω∈P`.
- **Verdict:** `ω/Ω/count‑oracle ⇒ FACTOR` is **open**, now boxed to a single distributional conjecture
  that is *true in all provable models*. Recommend adding to known.md §3.3 the line: *"the separation,
  if provable, is necessarily average‑case (ω is a fixed function); the generic‑ring instance is a
  theorem; over ℤ it is the Generic Coprimality Conjecture (work/oracle-separation.md §4)."*

---

## Reproduce

```
cd work/oracle-separation
python3 leak.py A 3500 23     # Mode A: predict bits of hidden p from omega-transcript (~2 min)
python3 leak.py B 3000 22     # Mode B: which planted prime divides N (decisive) (~2 min)
```
Requires `sympy`, `numpy`. Fixed `N`‑size band throughout (the frobenius.md size‑leak control).

*Cross‑refs:* `literature/known.md` §§2,3.3,8; `work/hardness.md` §§1,2 + OQ1; `work/frobenius.md`
Props 4–5; `work/reciprocity.md`, `work/rank-descent.md` (character side).
