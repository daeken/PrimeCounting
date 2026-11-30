# Is ω worst-case-to-average-case reducible? A structural barrier, and the ZK-certificate map

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Theorem 1 is restricted to the multiplicative self-reduction family; NP ∩ coNP membership is known.

**Thread:** worker on `ideas/round2.md` **A4** (random self-reduction) with a rider on **A2**
(factor-hiding certificates).
**Prompt.** Make precise whether ω(N) (distinct prime factors), Ω(N) (with multiplicity),
or semiprime recognition is **worst-case-to-average-case reducible** over some natural
distribution, and say what an average-case algorithm would buy. Then survey prior art on
**short / zero-knowledge proofs that N has k prime factors** and place ω-counting in the
complexity hierarchy.

**Verdict.** The reduction proposed in A4 — `ω(N) = ω(N·s) − ω(s)` for random known-factored
`s` — is **not** a random self-reduction and cannot be fixed into one. I prove a clean
structural obstruction (Theorem 1): ω lives on the multiplicative **monoid** (ℕ,×), which has
no group structure, and random self-reduction needs *both* a randomizing action *and* a
recoverable answer — for ω these two requirements are mutually exclusive (**the randomize-vs-
recover dichotomy**). Separately I correct the "paradox" that motivated A4: it conflates
*sampling a factored random integer* (Bach/Kalai, easy) with *computing ω of a given random
integer* (believed hard). So even if the reduction worked it would route to an **equally hard**
place — the average case is not easy. The salvage is real but belongs in the **hardness
column**: a cited "no random self-reduction for ω" lemma, plus a sharpened map placing
ω-counting in **NP ∩ coNP unconditionally** (factorization is a two-sided witness) with
**ZK proofs that exist only for a prover who knows the factors** — which isolates the genuine
open question (factor-*hiding* upper-bound certificates) and hands it cleanly to A2.

This is a **clean negative result with positive structure**, in the sense the project values:
it tells future average-case ideas exactly which door is locked and why, and it repositions the
one adjacent door (A2) that is still ajar.

---

## 0. What A4 claimed, stated precisely

A4's mechanism: we can sample an integer *together with its factorization* by multiplying random
primes, so the average case "with planted factorization" is trivial — yet random semiprimes are
believed hard. The proposed resolution was a worst-case-to-average-case reduction:

> Given worst-case `N`: trial-divide primes `≤ B`, let `N'` be the `B`-rough part. Pick random
> `s = ∏(known primes ≤ B)` coprime to `N'` (roughness guarantees `gcd(N',s)=1`), form `M = N'·s`.
> Then `ω(N') = ω(M) − ω(s)`. If random `M` of this shape were easy, worst-case `N` would be.

The hoped-for payoff: a **dichotomy** "worst-case ω ∈ P ⟺ average-case ω ∈ P," which would let
us either (a) hunt an average-case algorithm for an instant worst-case win, or (b) prove
average-case hardness and transfer it to worst case (the Impagliazzo / cryptographic route).

I take each piece in turn. The algebra of the identity is correct; **the randomization is the
flaw**, and it is fatal and instructive.

---

## 1. The naive reduction does not randomize (Lemma 1)

**Definition (random self-reduction, Feigenbaum–Fortnow form).** `f` is **non-adaptively random
self-reducible** over distribution `D` if there is a poly-time algorithm that, on input `x`,
produces queries `y_1,…,y_k` each **individually distributed as `D`**, and reconstructs `f(x)`
from `x, y_1,…,y_k, f(y_1),…,f(y_k)`. The force of the definition is the word **individually**:
every query must look like a fresh average-case instance, so that an oracle correct on a
`1−1/poly` fraction of `D` is usable (via self-correction / majority).

**Lemma 1.** In the A4 reduction, the query `M = N'·s` is **not** distributed as a uniform
`n`-bit integer, nor as any distribution independent of the secret `N'`. Concretely `N' ∣ M`
always, so `M` is confined to the arithmetic progression (indeed the multiplicative coset)
`N'·⟨p : p ≤ B⟩`, a set of density `≤ 1/N'` among integers of its size. An average-case oracle
is permitted to be wrong on exactly such negligible, instance-correlated subsets.

*Proof.* `M = N'·s` with `s` supported on primes `≤ B`; every prime factor of `N'` (all `> B`)
divides `M` with the same exponent as in `N'`. The map `s ↦ N'·s` is injective, so the
pushforward of any distribution on `s` lands entirely in multiples of `N'`. The uniform measure
of the multiples of `N'` up to `x` is `⌊x/N'⌋ / x ≤ 1/N'`. ∎

So the "query" carries the worst-case secret `N'` in plain sight. Multiplying by a *known* `s`
re-labels the easy (smooth) part of the instance and does nothing to the hard part. This is not
a defect of bookkeeping; it is the whole phenomenon, and Theorem 1 shows it is unavoidable.

---

## 2. The randomize-vs-recover dichotomy (Theorem 1 — the barrier)

The successful worst-case-to-average-case reductions (permanent over a large field, Lipton 1991;
discrete log; the Ajtai lattice reductions) all share one engine: an **abelian group action** on
the instance space under which `f` transforms by a *known, invertible* rule, and whose orbit of a
single random element is the whole average-case domain. You hide `x` by moving it by a random
group element `r`, query `f` at the random point `x·r`, and *recover* `f(x)` because you know how
`f` responds to multiplication by `r` (low-degree polynomial interpolation for the permanent;
homomorphism for discrete log; linearity mod the lattice for Ajtai).

ω has a candidate action — multiplication of integers, under which ω is "additive on coprimes"
— but the integers under multiplication are a **monoid, not a group**. This is exactly what kills
the reduction, and the kill is a dichotomy.

**Theorem 1 (randomize-vs-recover).** Let the available operations on an instance be:
multiply by an integer `s`, and (to recover) subtract `ω(s)` or `Ω(s)`. Then for any such
reduction mapping worst-case `N` to a query `M`:

1. **(Recover ⇒ not random.)** If the reduction knows the correction term `ω(s)` (equivalently,
   knows the factorization of everything it multiplied in), then the multiplied-in part has
   *known* prime support, so `M`'s unknown part equals `N`'s unknown part verbatim; `M` is a
   deterministic-up-to-known-smooth function of `N` and is **not** `D`-distributed for any `D`
   independent of `N` (Lemma 1).

2. **(Random ⇒ not recoverable.)** To make `M` reach a uniform (or any `N`-independent) integer,
   the reduction must multiply `N` by an integer `t` whose **prime support is not known** (it must
   introduce fresh large primes outside `N`'s control). But then `ω(t)` (resp. `Ω(t)`) is
   **unknown** — computing it is another instance of the very problem — so `ω(N) = ω(M) − ω(t)`
   is not evaluable. Dividing `t` back out requires factoring `t`.

There is no third operation: the only ω-compatible move on (ℕ,×) is multiplication by an integer,
and (ℕ,×) has **no inverses** (you cannot divide out an unknown prime without factoring). Hence a
single move cannot be *both* randomizing *and* answer-preserving. ∎

**Reading.** The group structure that makes Lipton/Ajtai work is precisely what (ℕ,×) lacks.
This is the structural reason — not an accident of the specific construction — that **ω (and Ω,
and semiprimality) are not known to be random self-reducible, and the obvious route provably is
not one.** It mirrors, and explains, the long-standing fact that **factoring itself has no known
worst-case-to-average-case reduction** (the reason factoring-based cryptography must assume
hardness of a *specific* distribution, RSA primes, rather than inheriting worst-case hardness the
way lattice cryptography does from Ajtai). ω inherits factoring's missing group structure.

**Scope / honesty.** Theorem 1 rules out the *multiplicative* family of reductions — every
reduction whose only instance operation is "multiply by an integer, correct by additivity." It
does **not** rule out an exotic reduction through some other representation of the problem (e.g.
embedding N into a lattice or a function field where a group action *does* exist and ω survives
the embedding). Finding such an embedding — or proving none keeps ω legible — is the honest
residual, and it is the same wish as the rest of the project (an alternative perspective, §A3/§B
of round 2). What dies here is the *direct arithmetic* self-reduction, decisively.

### 2.1 Ω is algebraically cleaner but hits the identical wall

Ω is **completely additive**: `Ω(N·s) = Ω(N) + Ω(s)` for *all* `s`, coprime or not. This removes
the roughness/coprimality bookkeeping (no need to strip `N`'s small primes first; no `gcd`
condition), so the *recovery identity* `Ω(N) = Ω(N·s) − Ω(s)` is exact and unconditional. One
might hope the extra freedom (multiply by *anything*, including primes already dividing `N`) buys
a randomization. It does not: Theorem 1(2) still bites — to reach a uniform `M` you must inject a
`t` of unknown support, and then `Ω(t)` is unknown. Complete additivity improves the *algebra* of
recovery, never the *randomization*. The barrier is about randomization, full stop. (This settles
the coordinator's note that Ω's additivity is exact: yes, and it is irrelevant to the obstruction.)

### 2.2 Semiprime recognition: same barrier, and it is a *promise* problem

`SEMIPRIME = {N : ω(N) = Ω(N) = 2}` (or the looser `ω(N)=2`). Multiplying a candidate by known
`s` changes the factor count by a known amount but, again, never randomizes the hard cofactor.
There is an extra wrinkle: SEMIPRIME is a *decision/promise* problem, and `ω(N·s)=2+ω(s)` only
preserves membership trivially (it never maps a non-semiprime to a semiprime instance you could
test cheaply). No self-correction is available for the same reason. Semiprime recognition is thus
no more worst-case/average-case reducible than ω, and is the recognized hard core (SEMIPRIME ∈ P
is open; see `prime-counting-framing`).

---

## 3. The "trivial average case" was a category error (and the average case is actually hard)

A4's motivating paradox — "we can sample factored integers, so the planted-factorization average
case is trivial, yet random semiprimes are hard" — dissolves once two different problems are
separated. This is worth stating because it changes *where the difficulty lives*.

**Two distinct problems.**

- **SAMPLE-WITH-FACTORIZATION.** Output `(M, factorization of M)` with `M` distributed uniformly
  on `[1,x]`. **This is in BPP** — the classic result of **Eric Bach (1988), "How to generate
  factored random numbers,"** and the much simpler **Adam Kalai (2003), "Generating random
  factored numbers, easily."** You build the integer *out of* known primes with exactly the right
  distribution; ω of the output is known for free because you constructed it.

- **COMPUTE-ω-OF-A-GIVEN-RANDOM-INTEGER.** Given `N` drawn uniformly from `[1,x]` and presented
  **without** its factorization, output ω(N). This is the actual average-case problem A4 wanted.

Bach/Kalai solve the first and say **nothing** about the second: generating a fresh factored
random is not the same as factoring (or ω-counting) a handed-in random. The "paradox" was a
conflation of these. There is no paradox.

**And the second problem is believed hard.** The intuition "a random integer is mostly easy
because you can strip its smooth part" is *false* for the purpose of ω. A uniform `n`-bit integer
has largest prime factor `≈ N^{0.624}`, second-largest `≈ N^{0.21}`, third `≈ N^{0.07}`
(Dickman / Billingsley–Donnelly–Grimmett Poisson–Dirichlet law for `(log p_i / log N)`). All of
these are **super-polynomial in `n = log N`**, so trial division and even ECM up to `poly(n)`
leave a cofactor that *still* typically contains `≈ log log N` large prime factors. Determining
how many is exactly counting large prime factors of a random integer — an average-case cousin of
factoring, widely believed hard, with no poly-time algorithm known. (It is *plausibly* a touch
easier than worst-case RSA factoring because uniform integers usually carry an ECM-reachable
mid-size factor, but the fully-hard stratum — rough cofactor that is a product of two or more
`N^{Ω(1)}` primes — has constant density, so uniform-average ω is not in any known easy class.)

**Consequence for A4.** Even granting a working reduction (which §2 denies), the dichotomy
"worst-case ω ∈ P ⟺ average-case ω ∈ P" would connect two problems that are **both** believed
hard. It would *not* reduce the problem to a solved or easier one. A4's promised payoff
evaporates from both ends: no reduction exists (§2), and the destination is not easier (§3).

---

## 4. Prior art: short / zero-knowledge proofs that N has k prime factors

The coordinator asked what complexity class the ZK literature places ω-recognition in. The
precise answer separates **two-sided NP certificates** (which reveal factors) from **ZK proofs**
(which hide factors *from the verifier* but need a prover who *knows* them). The hiding in the
literature is never the hiding A2 wants.

### 4.1 First, the unconditional placement (no cryptography)

**Proposition.** For every fixed `k`, the language `{N : ω(N) = k}` is in **NP ∩ coNP**, with the
**full prime factorization** `N = ∏ p_i^{a_i}` (each `p_i` carrying a Pratt or AKS primality
certificate) as a **two-sided witness**:

- `ω(N) ≥ k`: exhibit `k` pairwise-coprime nontrivial factors (verify by multiplication + pairwise
  gcd). Short, and does *not* need full factorization.
- `ω(N) ≤ k`: exhibit the *entire* factorization with primality proofs; the verifier counts the
  distinct primes and checks `≤ k`. This is the only known short certificate for the upper bound,
  **and it reveals every prime.**

Both directions run in poly(log N), so `{ω(N)=k} ∈ NP ∩ coNP`. (Analogously `Ω`, `SEMIPRIME`,
`SQUAREFREE` are all in NP ∩ coNP via the factorization.) This is consistent with the folklore
that these problems are **not expected to be NP-hard** (an NP-hard problem in NP ∩ coNP collapses
PH), exactly as for FACTORING — see `prime-counting-framing`, `known-results-map`. The NP ∩ coNP
placement is the ceiling the ZK results live under.

### 4.2 The zero-knowledge proofs — prover knows the factors

A line of work gives interactive / non-interactive **zero-knowledge** proofs that `N` has a
*specified* multiplicative shape, revealing nothing beyond the claim. In every case **the prover
holds the factorization** and proves a statement about ω/Ω to a verifier who learns no factor:

| Work | Statement proven in (S)ZK | ω/Ω content | Prover needs |
|---|---|---|---|
| **van de Graaf & Peralta (CRYPTO '87)** | `N` is a Blum integer: `N = p^a q^b`, `p≡q≡3 (mod 4)` | ω(N)=2 (two distinct primes), a side condition | factorization |
| **Gennaro, Micciancio & Rabin (ACM CCS '98)** | `N` is a **quasi-safe prime product** `p^i q^j`; **non-interactive statistical ZK**; includes a NISZK proof that `N` is **square-free** (⇒ Ω=ω) and has **≤ 2 prime factors** | ω(N)=2 *and* a squarefreeness (Ω=ω) test | factorization |
| **Camenisch & Michels (EUROCRYPT '99)** | `N = pq` with `p,q` **both safe primes** | ω(N)=Ω(N)=2 with structure | factorization |
| modern SNARK/lattice "RSA modulus well-formedness" proofs | `N = pq`, product of two primes of prescribed form | ω(N)=2 | factorization |

**What this buys, precisely.** These results place the *promise* statements "ω(N)=2 (of
prescribed form)" and "N is square-free" in **statistical zero-knowledge**, hence (perfect/
statistical ZK for a language ⇒) in **SZK ⊆ AM ∩ coAM**. In particular the *squarefreeness* proof
is a genuine ZK certificate of the **Ω=ω** predicate (the project's squarefree sub-target,
`prime-counting-framing` §squarefree) — but, again, produced by a prover who already knows the
factorization.

**What this does *not* buy — and why it is exactly the A2 gap.** In all of the above the verifier
is convinced *without learning the primes*, but the **prover must know them**. None of these is a
certificate **computable without factoring**. The A2 question — *is there a `poly(log N)`
upper-bound certificate for `ω(N) ≤ k` that can be produced, or verified, without anyone
possessing a factor?* — is **untouched** by this literature. The ZK results hide factors *on the
wire*; A2 asks to hide them *from existence*. Formally: ZK gives
`{ω(N)=2 (promise form)} ∈ SZK`; A2 asks whether `{ω(N) ≤ k}` has a certificate placing it in,
e.g., `MA ∩ coMA` with a **factor-oblivious** honest prover. That remains open and is the right
place to push.

> **Note 2026-11-30** ([`ideas/rerun-wildcard.md`](../ideas/rerun-wildcard.md) W4; [`ideas/rerun-merged.md`](../ideas/rerun-merged.md) §4). The SZK placement extends past the promise form: for x uniform on the units, H(x) − H(x² mod N) = ω(N), so {N : ω(N) ≤ k} ∈ SZK for every k via Entropy Difference, with no promise needed [sketch]. The factor-oblivious-prover question above is untouched; W4 argues that factor-free certificates of non-negligible density under a samplable distribution would amount to a randomized algorithm.

### 4.3 Net complexity map for ω-recognition

```
            reveals factors          hides factors from verifier      hides factors from existence
ω(N) ≥ k :  NP   (k coprime parts)   —                                 (same short witness; no factor named!) ✓ partial
ω(N) ≤ k :  NP   (full factoriz.)    SZK for promise forms (GMR,CM)     OPEN  ← A2
ω(N) = k :  NP ∩ coNP                SZK for k=2 promise forms          OPEN for the hiding version
```

Note the asymmetry the table exposes: the *lower* bound `ω(N) ≥ k` already has a factor-light
witness (coprime parts need not be prime, so no prime is named). It is the *upper* bound that
forces either the full factorization (reveals all) or a ZK proof (prover knows all). **The entire
difficulty of factor-hiding ω-certification is on the `≤` side** — which is the coNP / "no further
factor exists" direction, precisely the count-vs-witness cliff (`hardness-results`, `triage.md`
§3.4) seen now through the lens of certificate secrecy.

---

## 5. What this means for the project

1. **A4 is closed as an algorithmic lever, moved to the hardness column.** There is no
   multiplicative random self-reduction for ω/Ω/SEMIPRIME (Theorem 1), and the average case is not
   easier anyway (§3). The proposed dichotomy would not have reduced difficulty. **Do not spend
   worker time hunting an average-case ω algorithm as a shortcut to the worst case** — the two are
   equally hard and not bridged by self-reduction.

2. **The reusable lemma for the hardness file:** *ω is a function on the multiplicative monoid
   (ℕ,×), which lacks the group structure that powers all known worst-case-to-average-case
   reductions; the unique ω-compatible instance operation (multiply-and-correct) cannot be
   simultaneously randomizing and answer-preserving (randomize-vs-recover dichotomy). Hence ω
   inherits factoring's lack of a known worst-case/average-case reduction, for a precise
   structural reason.* This belongs next to the cheap-character and oracle-conservation lemmas in
   `work/hardness.md` as a third barrier (self-reduction barrier). It also sharpens *why* "an
   alternative perspective" (log-scale, Fourier, lattice embedding) is the only hope: one would
   have to re-home ω in a structure that **does** have a group action, which is the §A3 /
   §B program, not arithmetic.

3. **The live door is A2, now sharpened.** Prior art places the *promise* statements ω=2 and
   square-free in **SZK** (with a knowing prover) and places ω-recognition in **NP ∩ coNP**
   unconditionally. The genuine open problem is a **factor-hiding upper-bound certificate for
   ω(N) ≤ k** — the coNP / `≤`-side, which §4.3 isolates as the sole locus of difficulty. A2
   should take up exactly this: *can `ω(N) ≤ k` be certified (MA/coMA, or SZK with a
   factor-oblivious prover) without any party knowing a prime of N?* A positive answer puts
   SEMIPRIME strictly below factoring in a verifiable sense; a proof that any such certificate
   yields a factor would be the first count-to-witness lower bound.

4. **Squarefreeness note.** GMR's NISZK square-freeness proof is a concrete ZK certificate of the
   **Ω = ω** predicate — relevant to the project's squarefree/excess `E = Ω − ω` sub-target
   (round-2 D-b, `prime-counting-framing`). Again prover-knows-factors; same A2 caveat. Worth a
   pointer from any excess-E worker.

---

## Appendix: the one-line summary table

| Claim in A4 | Status after this note |
|---|---|
| `ω(N) = ω(N·s) − ω(s)` for coprime known `s` | **True** but inert: `M=N·s` is not randomized (Lemma 1) |
| ω is randomly self-reducible | **False** for the multiplicative family (Theorem 1); open via exotic embeddings |
| Ω additive ⇒ cleaner reduction | Cleaner **algebra**, same barrier (§2.1) |
| avg-case-with-planted-factoring is trivial | Category error: that's Bach/Kalai **sampling**, not computing ω of a given N (§3) |
| avg-case ω is easy, so dichotomy helps | **Avg-case ω is believed hard** (super-poly prime factors survive peeling); dichotomy routes hard→hard (§3) |
| ZK proofs place ω-recognition low | Places **promise** ω=2 & square-free in **SZK**, but **prover knows factors**; unconditional ω-counting ∈ **NP∩coNP**; factor-hiding `≤k` cert = **open (A2)** (§4) |

---

### Sources (prior-art section)

- E. Bach, *How to generate factored random numbers*, SIAM J. Comput. 17(2), 1988.
- A. Kalai, *Generating random factored numbers, easily*, J. Cryptology 16, 2003.
- J. van de Graaf & R. Peralta, *A simple and secure way to show the validity of your public key*,
  CRYPTO '87.
- R. Gennaro, D. Micciancio & T. Rabin, *An efficient non-interactive statistical zero-knowledge
  proof system for quasi-safe prime products*, ACM CCS 1998.
- J. Camenisch & M. Michels, *Proving in zero-knowledge that a number is the product of two safe
  primes*, EUROCRYPT 1999 (BRICS RS-98-29).
- R. J. Lipton, *New directions in testing* (random self-reducibility of the permanent), 1991;
  M. Ajtai, *Generating hard instances of lattice problems*, STOC 1996 (worst-case/average-case
  via group structure, for contrast).
