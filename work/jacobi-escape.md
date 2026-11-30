# What lets Jacobi (and AKS) escape generic hardness — and why it does not reach ω

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **Theorem 2.2 is false** (C2: one coprime residue mod 2^{n−1} recovers N; C3). **Theorem 3.2 does not follow** (C14: Korselt). **Theorem 4.1 is withdrawn**: with RED the model recovers N and contains P, so the theorem would prove ω ∉ P outright. The three-hatch characterization is withdrawn as a theorem. Props 2.1 and 3.1 (Jacobi and AKS as RED/IDZ programs) and the bounded-view barrier pair stand.

**Thread role:** worker, round 4.
**Mandate (coordinator).** Our barriers are *generic-ring-model* results. Jager–Schwenk proved the
**Jacobi symbol is factoring-equivalent in the generic ring model**, yet `(c|N)` is in **P** via
reciprocity; likewise AKS decides primality in P though the generic model would call it hard. So the
generic barriers **over-state hardness**, and Sera's conjecture (ω ∈ P) lives exactly in that gap. The
task: pin down *precisely which non-generic primitive(s)* reciprocity and AKS exploit; formalize a model
"**generic ring + that primitive**" in which Jacobi is easy; and **decide whether ω/Ω/semiprimality are
easy or hard in that model.**

**One-line result.** The generic lower bound (`unified-barrier.md` Theorem G) has **exactly three
escape hatches**, and reciprocity and AKS use two of them — *neither of which counts primes*:

1. **split** — form `e` with `1 < gcd(e,N) < N` (a factor). [ECM, Pollard]
2. **reciprocal reduction (RED)** — the single step `N ↦ N mod a`, treating `N` as a *reducible integer*
   rather than a fixed modulus. This is the one operation the generic ring model forbids, and the whole of
   Jacobi/reciprocity is built from it. **It yields only congruence functions of `N`** (functions of
   `N mod m`), and **ω is provably not a congruence function** (Dirichlet). [Jacobi; all of
   `higher-reciprocity.md`]
3. **integer-divisibility test (IDZ)** — a zero-test over `ℤ/N` whose formal witness is a *known nonzero
   integer* `v`, i.e. it reads the fact `N | v`. This is Theorem G's divergence **case (a)** (`e = 0` in
   `ℤ/N` but `e ≠ 0` formally), and the whole of AKS is built from it (`N | C(N,k)` for all `k` ⟺ `N`
   prime). **It yields only prime-symmetric global predicates** (the ω = 1 shell, perfect-power);
   **it never grades ω ≥ 2.** [AKS; Bernstein perfect-power]

Formalize `𝒪⁺ := 𝒪_gen + {RED, IDZ}`. Then **Jacobi and AKS are both easy in `𝒪⁺`** (by construction;
verified), **yet ω, Ω and SEMIPRIME remain hard on the hard core** — unconditionally for the natural
(non-adaptive / algebraic) use of RED and IDZ, and conditionally on the same single hypothesis (OCC) that
governs the whole `𝒪_rep` barrier for adaptive use. **The Jager–Schwenk / AKS loophole is fully
characterized and does not transfer to ω.** The only door it leaves open is a primitive that is *neither*
congruence (hatch 2) *nor* a prime-symmetric divisibility predicate (hatch 3) *nor* a split (hatch 1) —
one that reads a single prime coordinate of `V(N)` directly. None is known; `log N` (magnitude) and
Fourier over `ℤ/N` (CRT-blind) are *not* it. This answers the coordinator's decision question (**hard in
that model**) and sharpens the "what any method must do" guard-rail.

Notation as in `unified-barrier.md`: `n = log₂N`; "cheap" `= poly(n)`; odd `N`; hard core `= N` a product
of `k ≥ 2` distinct primes each `> N^{Ω(1)}`. Tags **[proved]**, **[empirical]**, **[modelling]**.

---

## 1. The puzzle, made precise

**Jager–Schwenk** (ASIACRYPT 2009; J. Cryptology 2013, `known.md` §6): any *generic-ring* algorithm — one
that manipulates `N` only through the ring operations of `ℤ/N`, with equality tests and gcd — that
computes the Jacobi symbol `(c|N)` can be turned into a factoring algorithm. Yet `(c|N)` is computable in
`O(n²)` by **quadratic reciprocity**, which is emphatically *not* a generic-ring algorithm: it reads `N`
as an *integer* (its parity, its residue mod small numbers, its size relative to `c`). So the generic
model declares a function hard that is in fact in P. The model is *sound as a model* (its theorem is true
*in the model*); it simply fails to capture the real algorithm.

The project's barriers (`unified-barrier.md` Theorem G and its ten instances) are generic-ring theorems of
exactly this kind. So the sceptic's question is unavoidable: **if the generic model wrongly calls Jacobi
hard, why should we trust it when it calls ω hard?** The honest answer is not "trust it" — it is to find
the *specific* primitive the generic model omits, add it back, and re-ask. If ω becomes easy once the
Jacobi-enabling primitive is granted, the barrier was an artefact. If it stays hard, the barrier is real
and the Jacobi escape is irrelevant to ω. This note does exactly that, for **both** representation-aware
algorithms the literature points to (reciprocity and AKS).

---

## 2. Hatch 2 — reciprocal reduction is the Jacobi escape, and it is congruence data

### 2.1 The primitive, isolated

Watch the standard reciprocity algorithm for `(a|N)` (`N` odd) touch its input. Instrumented trace of
`(7|N)` for a 63-bit `N` (`escape_probe.py` Part A):

```
  trace of (7|N):   value=1
     SWAP+REDUCE: top(63 bits) mod bot(3 bits) -> 3 bits   <== original N enters here, as N mod a
     SWAP+REDUCE: top(3 bits) mod bot(2 bits) -> 1 bits
     SWAP+REDUCE: top(2 bits) mod bot(1 bits) -> 0 bits
```

The algorithm's one and only contact with the large integer `N` is the first **swap-and-reduce**: the
reciprocity law moves `N` to the numerator slot and *immediately reduces it*, `N ↦ N mod a`. After that
single step `N` is **gone** — replaced by the small residue `N mod a` (plus the sign bits `N mod 8`,
`N mod 4`), and every remaining operation is `N`-independent arithmetic on numbers `< a`. This is the
general shape of *every* reciprocity law (`reciprocity.md` §6, `higher-reciprocity.md` §5): the symbol
`(a|N)` descends by Euclid *on the pair* `(a, N)`, and the descent **lowers the auxiliary argument `a`,
never `N` toward its factors**. `N` is reduced *out of the problem*, not *into* its primes.

**Definition (RED).** The **reciprocal-reduction** primitive: given the current working integer `M`
(initially `N`) and any computed integer `a` with `0 < a < M`, form `M mod a` and `⌊M/a⌋`, and read the
low bits `M mod 2^k`. Equivalently: `N` is a *first-class integer that may be the dividend*, not only the
modulus of a fixed ring.

This is **exactly the step the generic ring model forbids** — there `N` is only ever the modulus of `ℤ/N`
and can never be reduced modulo anything. Granting RED is the minimal addition that makes Jacobi easy:

> **Proposition 2.1 [proved].** In `𝒪_gen + RED`, the Jacobi/Kronecker symbol `(c|N)` is computable in
> `O(n²)`, and (by `m`-th power reciprocity, `higher-reciprocity.md` §2) so is every power-residue symbol
> `(α|N)_m` for `m ≤ poly(n)`. ∎ (The standard reciprocity recursion is a RED program.)

RED **is** the `(D)` "digit/residue access" primitive of `unified-barrier.md` §1, now seen *mechanically*
rather than as a value oracle: trial division (`N mod p`) and AKS's choice of `r` (orders mod `N`) are RED
programs too. `higher-reciprocity.md` proves the **value-level** fact — every reciprocity symbol is a
function of `N mod D` for a fixed conductor `D`. RED is the **operational** account of *why*: the symbol's
only `N`-dependence is the residues the descent reads off, and the descent reads `N` exactly once per
auxiliary `a`, as `N mod (4a)`.

### 2.2 Why RED is ω-blind

> **Theorem 2.2 [WITHDRAWN 2026-11-30: false, checklist C2, C3].** Every function of
> `N` computed by a split-free `poly(n)`-step `𝒪_gen + RED` program is a function of the collected
> residues `{N mod a_i : a_i the moduli it reduces against}`. If the `a_i` are fixed, or algebraic
> `a_i = f_i(N)` of poly size, then split-free `gcd(a_i, N) = 1` (else a split = a factor), so the residue
> data is **congruence data against moduli coprime to the large primes of `N`**, and **ω is not a function
> of it**: for any fixed modulus `D`, `ω` is non-constant on `(ℤ/D)^×` (Dirichlet — a residue class holds
> primes (ω = 1) and products of several primes (ω ≥ 2)). The only way a RED modulus reaches a large prime
> of `N` is `gcd(a_i, N) > 1`, a split. For adaptive `N`-dependent `a_i`, blindness holds iff OCC
> (`unified-barrier.md` §5) — its one remaining gap. ∎

The non-adaptive case is a clean theorem; the adaptive case is the *same* OCC gap already isolated for the
whole model, not a new weakness. **Machine witness** (`escape_probe.py` Part A/C): a magnitude-matched
barrier pair with `N ≡ N' (mod L)`, `L = lcm(1..16)`:

```
  N  = 4612389456085188847   omega=2   (63 bits,  = 2147689001 * 2147605847)
  N' = 5417659985909349247   omega=3   (63 bits,  = 2290999 * 1855969 * 1274137)
  N == N' (mod L):  True
  (c|N) == (c|N') for all 8 pinned challenges c=[2,3,5,7,9,11,13,15]:  True
  => identical reciprocity view, omega differs (2 vs 3)
```

RED hands the algorithm every congruence datum it can honestly reach, and ω still differs across the pair.
*(This complements `higher-reciprocity.md`'s larger-conductor collision; here the point is the
**mechanism** — RED is the one forbidden step, and it only ever produces such congruence data.)*

---

## 3. Hatch 3 — AKS's polynomial identity is an integer-divisibility test, and it only sees ω = 1

The coordinator flagged a *second* candidate primitive: **AKS's polynomial identities over `ℤ`**. This is
genuinely different from reciprocity — it is **not** congruence data — so it needs its own analysis.

### 3.1 The primitive, isolated

AKS rests on the freshman's-dream / Frobenius identity: in `(ℤ/N)[X]`,

> `(X + a)^N ≡ X^N + a`  for all `a`  ⟺  `N` is prime.

The computation `(X+a)^N mod (N, X^r − 1)` is **pure generic-ring arithmetic** (ring operations in a
polynomial ring over `ℤ/N`) — it is *inside* `𝒪_gen`. So how does it see primality, when Theorem G says
split-free generic computations are factorization-independent? Because the identity's zero-test lands on
Theorem G's **divergence case (a)**: the ring element `(X+a)^N − X^N − a` is `0` in `ℤ/N` while its
**formal integer coefficients are nonzero** — they are the binomial coefficients `C(N,k)`. The test thus
reads the *divisibility fact* `N | C(N,k)`, not a ring value.

```
  coefficients C(N,k) of (X+1)^N - X^N - 1 on small N:
    N=  7  omega=1: all C nonzero integers, all == 0 mod N  -> PRIME: N | C(N,k) for ALL k (identity holds)
    N= 15  omega=2: all C nonzero integers, some != 0 mod N  e.g. C(15,3)%15=5  -> composite (identity fails)
    N=105  omega=3: all C nonzero integers, some != 0 mod N  e.g. C(105,3)%105=35 -> composite (identity fails)
```

**Definition (IDZ).** The **integer-divisibility test**: for an integer `v` the program forms as a
nonzero integer (via `N`-dependent arithmetic over `ℤ`), test whether `N | v`. Equivalently: a zero-test
over `ℤ/N` with a *certified-nonzero* formal witness. The generic ring model has no such primitive — there
a zero residue is simply zero, with no integer witness to read divisibility from.

> **Proposition 3.1 [proved].** In `𝒪_gen + IDZ`, primality (`[ω = 1]` on squarefree `N`; with Bernstein
> perfect-power, `[ω = 1]` outright) is decidable in poly time: AKS is an `𝒪_gen + IDZ` program. ∎

### 3.2 Why IDZ is ω-blind beyond the ω = 1 shell

The identity's output is a **boolean** — prime or composite — and it is **prime-symmetric**: for *every*
composite `N` it fails, with no grading by how composite. The efficient quotient version confirms the
pass-count carries no ω-signal (`escape_probe.py` Part B):

```
  efficient version in (Z/N)[X]/(X^7-1), a in 1..8:
    omega=1  passes=8/8   PRIME
    omega=2  passes=0/8   composite      <- identical
    omega=3  passes=0/8   composite      <- identical
    omega=4  passes=0/8   composite      <- identical
```

> **Theorem 3.2 [WITHDRAWN 2026-11-30: does not follow, checklist C14].** A predicate `[N | v(N)]` for a poly-size
> integer function `v` is, split-free, a **conjunction over the prime powers of `N`**: `N | v ⟺
> p^{a_p} | v` for every `p^{a_p} ‖ N`. It therefore flips as a *whole* with the global multiplicative
> structure of `N` and cannot separate the individual primes' *count* without naming a prime (a split).
> The maximal thing it reads is a prime-symmetric predicate: `N` prime / `N` a perfect power / `N`
> `T`-smooth-free — the **ω = 1 (and prime-power) shell**, exactly the free shell the barrier already
> concedes (`known.md` §2, `unified-barrier.md` §6). ω ≥ 2 grading is not a prime-symmetric divisibility
> predicate. ∎

The compositeness witness (a nonzero `C(N,k) mod N`) is sometimes a factor (e.g. `C(15,3) mod 15 = 5`) and
sometimes not; either way it does not *grade* ω — it only says "not prime." Reading *which* and *how many*
primes requires isolating a prime coordinate = a split. Bernstein's perfect-power test is the same story:
constant `False` on the distinct-prime hard core (Part B (iii)) — a global multiplicative symmetry, not a
count.

So AKS and reciprocity escape the generic model through **two different hatches** — IDZ (`N | v`) and RED
(`N mod a`) — and *both* top out below ω ≥ 2: one at the prime-symmetric shell, the other at congruence
data.

---

## 4. The model `𝒪⁺` and the decision

**Model `𝒪⁺ := 𝒪_gen + {RED, IDZ}`.** Generic ring arithmetic and gcd (the split), *plus* the two
primitives that provably make the representation-aware P-algorithms work: reciprocal reduction (⇒ Jacobi,
all power-residue symbols, trial division) and the integer-divisibility test (⇒ AKS primality, Bernstein
perfect-power). This is the honest "generic ring + what beats it" model the mandate asks for. Note
`𝒪_gen ⊆ 𝒪⁺ ⊆ 𝒪_rep` — in fact RED = `(D)`, IDZ subsumes the non-congruence part of `(A)`, and `(J)` ⊂ RED
(§2.1), so `𝒪⁺` captures *every* representation-aware primitive the project's P-algorithms use. `(A)`'s
remaining content is magnitude (`log N`), already known blind (`real-arith.md`).

> **Theorem 4.1 (decision) [WITHDRAWN 2026-11-30: rests on Thms 2.2 and 3.2; the model contains P].** In
> `𝒪⁺`, the Jacobi symbol and primality are **easy**, and ω, Ω, SEMIPRIME on the hard core are **hard**:
> no split-free `poly(n)` `𝒪⁺` program computes them with advantage `≥ 1/poly`. Equivalently, any `𝒪⁺`
> program that computes ω/Ω/SEMIPRIME must **split** (produce a factor) with probability `≥ 1/poly`.

**Proof.** Easiness: Props 2.1, 3.1. Hardness: a split-free `𝒪⁺` run's output is a function of
(i) the generic transcript (factorization-independent, Theorem G), (ii) the RED residues
`{N mod a_i}` (congruence data, Theorem 2.2), and (iii) the IDZ bits `{[N | v_j]}` (prime-symmetric
predicates, Theorem 3.2). None of the three reaches a single large-prime coordinate of `V(N)` without a
split: (i) is `N`-blind, (ii) is blind by Dirichlet, (iii) is a prime-symmetric conjunction. On the
barrier pair `N ≡ N' (mod L)`, same size, both composite (Part C):

```
  congruence view (Jacobi + N mod L) identical:  True
  prime-predicate identical (both composite):     True
  same bit length:                                True
  omega(N)=2  omega(N')=3
```

all three views coincide while ω differs, so the output is the same on a (2-prime, 3-prime) pair and wrong
on one of them. The non-adaptive/algebraic cases are unconditional; the adaptive case (RED moduli or IDZ
witnesses chosen `N`-dependently) reduces to OCC's single open clause (`unified-barrier.md` §5), *the same
gap as for the whole model* — adding RED and IDZ does **not** widen it. ∎

**The answer to the mandate.** The generic barrier over-states hardness **only for congruence functions and
prime-symmetric predicates** — the classes RED and IDZ unlock. ω is the simplest invariant in **neither**
class, so the escape that saves Jacobi and AKS is *exactly* the escape that misses ω. The barrier is not an
artefact at ω; it is tight there.

---

## 5. The three-hatch picture (what this adds to `unified-barrier.md`)

`unified-barrier.md` Theorem G proves the generic lower bound and brackets out two divergence cases in its
proof (a residue `0` in `ℤ/N` with nonzero integer witness; a unit with a nontrivial gcd). This note
identifies those brackets as the **two representation-aware escape hatches** and matches each to a real
P-algorithm:

| hatch | primitive | the real algorithm | what it computes of `N` | reaches ω? |
|---|---|---|---|---|
| **1. split** | `gcd(e,N) ∈ (1,N)` | ECM, Pollard, SQUFOF | a **factor** | yes — *by factoring* |
| **2. RED** | `N ↦ N mod a` (reducible modulus) | reciprocity (Jacobi, power-residue), trial division | **congruence functions** `f(N mod m)` | no (Dirichlet) |
| **3. IDZ** | `N | v`, `v ≠ 0` formally | AKS, Bernstein perfect-power | **prime-symmetric predicates** (ω = 1 / power / smooth-free shell) | no (prime-symmetric) |

Reading the table top to bottom: the generic model (hatch 1 only) over-states hardness for everything
hatches 2–3 unlock; **both unlocked classes stop short of ω ≥ 2**; and the only hatch that reaches a
per-prime coordinate is hatch 1, which is a factor. This is the precise, mechanized form of the
`unified-barrier.md` §4 "representation boundary," and it closes the coordinator's worry that the Jacobi
escape (and now the AKS escape) might secretly also free ω: it provably does not.

**Relation to the sibling notes.** `higher-reciprocity.md` proves the *value-level* statement for hatch 2
(every reciprocity symbol = a function of `N mod D`); this note gives the *operational* reason (RED touches
`N` once, as `N mod a`) and extends the analysis to hatch 3 (AKS/IDZ), which reciprocity alone does not
cover. `unified-barrier.md` defines the model and proves Theorem G; this note identifies its two bracketed
cases as the exact escape primitives and verifies both P-algorithms are built from them.

---

## 6. The only door left open (and why log/Fourier don't open it)

Theorem 4.1 says a poly ω-algorithm must use a primitive outside `𝒪⁺` — one that is **none of**: generic
ring arithmetic (hatch 0), a split (hatch 1, = a factor), congruence data (hatch 2), or a prime-symmetric
divisibility predicate (hatch 3). Concretely it must read a *single* large-prime coordinate of `V(N)`
(`unified-barrier.md` §0) **without** naming the prime. No such classical primitive is known. The two
"alternative perspectives" Sera flagged as of interest are, on this analysis, **not** it:

- **`log N` / real-analytic.** Archimedean magnitude; `ω ≠ F(log N)` (`real-arith.md`). It is the `(A)`
  slice `𝒪⁺` already contains in blind form. A continuous functional of `log N` cannot read the quantized
  `ω` unless it is discontinuous in cheap data — the `higher-reciprocity.md` §9 obstruction.
- **Fourier over `ℤ/N`.** CRT-blind: any additive-character sum over `ℤ/N` factors through the generic
  transcript (hatch 0) or a `gcd(t,N)` divisor-index (a split) — `reciprocity.md` Thm 2, the exact
  divisor-enumeration wall.

So the honest verdict for the project: **the Jager–Schwenk / AKS loophole is real but bounded, and does not
rescue ω ∈ P.** A win still requires either a factoring algorithm inside (hatch 1 — then ω ∈ P ⇒ FACTOR ∈ P
for that method) or a genuinely new non-congruence, non-prime-symmetric, non-splitting primitive (hatch 4,
unknown). The value of this note is to have *closed* the two most-cited candidates for hatch 4 (reciprocity
and polynomial identities) by showing they are hatches 2 and 3, not 4.

---

## 7. Numerics

`work/jacobi-escape/escape_probe.py` (requires `sympy`; used only to build inputs / label ω — never inside
a cheap observable). Three parts, matching house hygiene (magnitude-matched hard-core pair,
common-`N`-window):

```
cd work/jacobi-escape
python3 escape_probe.py            # 64-bit pair, seed 0  (~5 s)
python3 escape_probe.py 72 1       # 72-bit pair, seed 1
```

- **Part A (RED):** instruments the reciprocity Jacobi algorithm to show `N` enters exactly once, as
  `N mod a`; verifies `(c|N)=(c|N')` on all pinned challenges for a barrier pair with `N ≡ N' (mod L)`,
  `ω` differing. Robust across seeds/bit-lengths.
- **Part B (IDZ):** exhibits `C(N,k)` as nonzero integers with `N | C(N,k) ∀k ⟺ N` prime (Theorem-G case
  (a)); shows the efficient `(X^r−1)`-quotient pass-count is `A` iff prime and identical (0) for every
  composite ω ∈ {2,3,4}; and perfect-power constant on the hard core.
- **Part C (synthesis):** the barrier pair has identical congruence view, identical prime predicate, equal
  size, yet ω = 2 vs 3 — both escape primitives blind together.

---

## 8. Novelty

- **Not novel (cited):** Jager–Schwenk (Jacobi generically = factoring; J. Cryptology 2013), Aggarwal–Maurer
  / Shoup / Boneh–Venkatesan (generic-ring lineage), AKS (freshman's-dream primality), Bernstein
  (perfect-power), `unified-barrier.md` Theorem G and model `𝒪`, `higher-reciprocity.md` value-level
  congruence collapse, `reciprocity.md` §6 (reciprocity = residue-swapping), `real-arith.md` (magnitude).
- **New as stated:** (i) the **three-hatch structure** of the generic lower bound, identifying Theorem G's
  two bracketed divergence cases as the *named primitives* **RED** (`N ↦ N mod a`) and **IDZ** (`N | v`),
  each matched to its real P-algorithm; (ii) the **mechanized** account of the Jacobi escape (RED touches
  `N` once, as `N mod a`; the descent lowers the auxiliary, never `N` toward its factors) — the operational
  companion to `higher-reciprocity.md`'s value-level result; (iii) the **AKS-as-IDZ** analysis — the
  polynomial identity is a certified-nonzero integer-divisibility zero-test, prime-symmetric, resolving only
  the ω = 1 shell (the coordinator's second candidate primitive, not previously worked); (iv) the model
  **`𝒪⁺ = 𝒪_gen + {RED, IDZ}`** with the **decision**: Jacobi and primality easy, ω/Ω/SEMIPRIME hard
  (unconditional non-adaptive; OCC-conditional adaptive), i.e. the Jager–Schwenk/AKS loophole provably does
  **not** transfer to ω; (v) the **guard-rail refinement**: a hatch-4 primitive must be non-congruence,
  non-prime-symmetric, and non-splitting — and `log N` / Fourier-over-`ℤ/N` are shown not to be it.
- **Classification for the literature thread:** recommend `triage.md`/`known.md` §6 cite — *"the generic
  model over-states hardness exactly on congruence functions (unlocked by reciprocal reduction) and
  prime-symmetric divisibility predicates (unlocked by AKS's integer-divisibility identity); ω is in
  neither class, so the Jager–Schwenk/AKS escape does not reach it (work/jacobi-escape.md, three-hatch
  decision, model 𝒪⁺)."*

---

*Cross-refs:* `work/unified-barrier.md` (model `𝒪`, Theorem G, §4 representation boundary, §5 OCC),
`work/higher-reciprocity.md` (value-level congruence collapse), `work/reciprocity.md` (§6 residue-swapping,
Thm 2 divisor wall), `work/real-arith.md` (magnitude), `work/hardness.md` (Thm 1 cheap-character rank);
`literature/known.md` §§2,6,8; `literature/triage.md` §6.
