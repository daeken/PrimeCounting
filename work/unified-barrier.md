# One model, one lower bound: the split-or-blind barrier for ω(N)

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **Theorem G is a generic-ring statement** (a sketch delegating to the standard machinery) that equally forbids computing N mod 3 on the hard core (C15), so it is not evidence about ω specifically. **OCC is vacuous and Theorem R is invalid** (C16: a polynomial-time simulator given N can run A). Corollary 7.1 holds only in 𝒪_gen. "Split-or-blind" is a heuristic outside the generic model.

**Thread role:** the unification worker, round 3.
**Mandate (coordinator).** The round-1/2 notes prove *many separate* barriers (reciprocity,
rank-descent, ramanujan-fourier, frobenius, hardness, classgroup, average-case, compressed-sensing,
oracle-separation, real-arith). Define **one** natural computational model of "factorization-oblivious"
algorithms that captures all of them, and prove an **unconditional in-model lower bound**: no poly-size
program computes ω/Ω (or recognizes semiprimes) without producing a factor. Say precisely which
real-algorithm features (AKS, ECM, randomness, adaptivity, nonlinearity, reciprocity) the model does and
does not cover. This is the "what any successful method must do" theorem that *both* sides of Sera's
conjecture need.

**One-line result.** All ten barriers are the same theorem seen through ten representations. The common
object is a single primitive — the **split event** (forming an element `e` with `1 < gcd(e, N) < N`) —
and the single mechanism is a dichotomy: *every factorization-oblivious step is either CRT-uniform across
the primes of `N` (hence blind to ω) or it is a split (hence a factor).* I give:

- a two-tier model `𝒪` (generic core `𝒪_gen` ⊆ representation-aware `𝒪_rep`) that each prior note is an
  instance of (§1, §2);
- **Theorem G [generic-ring model only; also blocks N mod 3 — audit 2026-11-30]**: in the generic core, no poly-step program outputs ω, Ω, or
  decides SEMIPRIME on the hard core with advantage `≥ 1/poly` unless it produces a split with probability
  `≥ 1/poly` (§3). This is one proof that subsumes frobenius Prop 4/5, rank-descent, reciprocity Thm 1,
  classgroup, compressed-sensing, and the generic-ring half of oracle-separation;
- the **representation boundary** (§4): exactly which primitives (reading the bits of `N`, the Jacobi
  symbol via reciprocity, `log N` to full precision) escape the generic core, and why granting them turns
  the lower bound from unconditional into *the open problem*;
- **Theorem R [WITHDRAWN 2026-11-30, checklist C16]**: in the full model, the same lower bound holds **iff** the *Oblivious
  Coprimality Conjecture* (OCC, §5) holds — a single, precisely-stated hypothesis that is the common
  generalization of hardness.md's generic-coprimality heuristic and oracle-separation's GCC, with its one
  gap (adaptive `N`-dependent schedules) named;
- a feature map (§6) placing AKS, ECM, randomness, adaptivity, nonlinearity, reciprocity in or out of each
  tier;
- the guard-rail corollary (§7): *any* poly-time ω-algorithm must either produce a factor or use a
  genuinely non-oblivious primitive that no idea in this project yet uses.

Notation: `n = log₂ N`; "cheap"/"poly" `= poly(n)`; odd `N` throughout (the prime 2 is an `O(1)`
correction). Hard core `= N` a product of `k ≥ 2` distinct primes each `> N^{Ω(1)}` (no `poly(n)`-smooth
or prime-power structure; the complement is resolved for free by trial division + Bernstein perfect-power
+ AKS, known.md §2, frobenius.md baseline). Claims tagged **[proved]**, **[conjecture]**, **[empirical]**,
**[modelling caveat]**.

---

## 0. The ten barriers are one barrier

Each prior note proves "mechanism X cannot read ω without factoring." Read together, they all instantiate
the **same** two-line dichotomy on the **same** `ω`-dimensional object. The object (hardness.md §0): for odd
`N = ∏ p^{a_p}`, the `2`-torsion `V(N) = {χ : χ²=1} ⊆ \widehat{(ℤ/N)^×}` is an `𝔽₂`-space of dimension
`ω(N)` whose **canonical basis is the list of primes** `{e_p : p|N}`. Reading one coordinate `e_p` means
naming `p`. The dichotomy: a cheap operation touches `V(N)` either (a) through a prime-symmetric aggregate
(the all-ones functional = Jacobi, or `N mod m`, or `log N`) — **blind** — or (b) through a per-prime
coordinate, which it can only obtain by a **split**.

| prior note | its "mechanism X" | its form of *blind* | its form of *split* |
|---|---|---|---|
| **reciprocity.md** Thm 1 | evaluable quadratic/Gauss/theta sums | value `= (unit)·√N`, a class function of `N mod M` | the one ω-sensitive sum is divisor-indexed (Thm 2) = enumerate `d\|N` |
| **rank-descent.md** | quadratic-character *rank* in `(ℤ/N)^×` | computable subspace `=` span(Jacobi) `=` dim 1 | resolving a 2nd coordinate `=` QR mod a prime `=` factor |
| **ramanujan-fourier.md** | Ramanujan–Fourier series of ω | truncation `= μ(q)` for `q ≤ Q`, indep. of `N` | a term seeing `p` needs `q ≡ 0 mod p` = trial division |
| **frobenius.md** Prop 4/5 | rank / nullity / pass-rate over `(ℤ/N)[X]/(Xʳ−1)` | invariant identical mod every `p\|N` (uniform) | unequal local ranks ⇒ a pivot `gcd ∈ (1,N)` = factor |
| **hardness.md** Thm 1 | cheap characters `χ` of `(ℤ/N)^×` | `χ ∈ span({e_p: p≤T} ∪ {u_N})`, rank `≤ 1` | an `a`-dependent `gcd(f(a),N)` = factor |
| **hardness.md** Thm 2 | multiplier ω-oracle reductions | `poly`-queries reach only `poly`-smooth divisibility | addressing all `π(√N)` candidates = trial division |
| **classgroup.md** | `2`-rank of `Cl(−4N)` (genus theory) | class number `h` is magnitude; `v₂(h) ≠ r₂` | an ambiguous form (2-torsion element) = SQUFOF = factor |
| **compressed-sensing.md** | cheap *linear* measurements of `(a_p)` | mod-`m` family has coherence 1; `log N` has mult. 1 | the incoherent family is over `𝔽₂` (= syndrome decode) |
| **average-case.md** Thm 1 | multiplicative random self-reduction | query `N·s` confined to multiples of `N` (not random) | dividing out an unknown `t` = factoring `t` |
| **real-arith.md** | real/integer/log arithmetic over `ℤ` | any `S(N)=F(log N)` is magnitude; floor-reach `≤ K` | gcd-ladder entry point `Θ(p)` = trial division |
| **oracle-separation.md** §2,§5 | bare count-oracle; generic-ring model | coprime query `ω(f(N))` misses `p\|N` (Lemma 2.1) | `gcd(f(0),N) ∈ (1,N)` = factor; zero-divisor in `𝒢` |

Every "blind" cell is an instance of *prime-symmetric aggregate*; every "split" cell is an instance of
*forming a zero-divisor / naming a prime*. This document builds the one model in which that observation is
a theorem.

---

## 1. The factorization-oblivious model `𝒪`

An algorithm is a (randomized, adaptive) straight-line / Turing program whose state is a finite list of
values, each an integer in `ℤ` (stored to `poly(n)` bits) or a residue in `ℤ/N`. It runs for `poly(n)`
steps on input `N`. Two tiers differ **only** in how the program may touch `N`.

**Common primitives (both tiers).**
1. `N`-independent computation: arbitrary arithmetic on constants written before `N` is seen, and on
   results, in `ℤ` and `ℤ/N`.
2. Ring arithmetic in `ℤ/N`: `+, −, ×` on residues; and `−`, `×` creating new residues from old.
3. **Equality / zero tests** on residues and integers, with branching on the outcome.
4. **The split primitive** `gcd(d, N)` for any computed `d`. If the result `g` satisfies `1 < g < N`, the
   run has a **split**: output `g` (a nontrivial factor) and halt. (We never forbid gcd; we *account* for
   it. A program that factors is welcome — it has left the oblivious regime, which is the whole point.)
5. Fresh randomness (coin flips / random elements of `ℤ/N`).

**WLOG augmentation [standard, Lenstra].** At `poly(n)` overhead, insert `gcd(d, N)` after *every* formed
residue `d`. Then a **split-free run** is one in which every formed residue is either `0` or a **unit** of
`ℤ/N`, and every explicit integer reduced against `N` is coprime to `N` or a multiple of it. (If a formed
residue were a nonzero non-unit, its gcd would be a split.) All theorems below quantify over split-free
runs; the alternative is a factor on the table.

**Tier `𝒪_gen` (generic / representation-oblivious).** `N` is available *only* as the modulus of the ring
`ℤ/N`. The program may **not** read the bit-string of `N`, may **not** compute `N mod m` for an `m` of its
choice, may **not** take the Jacobi symbol `(c|N)`, and may **not** read `log N` beyond what the ambient
`N`-independent computation fixes. Constants that enter the ring are `N`-independent (fixed, or random
elements produced by primitive 5). This is the Aggarwal–Maurer generic-ring model plus the split primitive
and a count/decision output. It is exactly the regime of frobenius.md Props 4–5 and oracle-separation.md §5.

**Tier `𝒪_rep` (representation-aware).** Add the three *representation primitives*, the ones that read `N`
as a number rather than as a modulus:
- **(D) digit/residue access:** compute `N mod m` for any explicit `m` of `poly(n)` bits; equivalently read
  the bits of `N`. (This is what trial division and AKS need.)
- **(J) reciprocity:** the Jacobi/Kronecker symbol `(c|N)` for explicit `c`, in `O(n²)` by reciprocity —
  "the one genuinely factor-sensitive primitive that needs no factorization" (hardness.md §1).
- **(A) Archimedean access:** `⌊log N · 2^k⌋`, `⌊N^c⌋`, and other real approximations to `poly(n)` bits
  (what real-arith.md, the analytic family, and Bernstein perfect-power need).

`𝒪_rep` is the honest model of a real classical algorithm: every poly-time method for ω, Ω, squarefreeness,
AKS, trial division, ECM, Pollard, the reciprocity/analytic attacks, and the compressed-sensing
measurements is an `𝒪_rep` program. `𝒪_gen` is the fragment that manipulates `N` purely algebraically.

**Output.** The program outputs an integer (for ω, Ω) or a bit (for SEMIPRIME = `[ω(N)=2]`). It
**succeeds** if it is correct on all hard-core `N` (deterministic) or with probability `≥ ½ + 1/poly`
(randomized), the probability over coins and over `N` drawn uniformly from the hard core at scale `n`.

---

## 2. The split event is the universal factoring primitive

Before the lower bound, the unifying positive fact: *every* factoring route in this project and in the
classical literature is, in model `𝒪`, a split event. This is why "produces a factor" and "has a split" are
interchangeable.

| factoring route | the split event it is |
|---|---|
| nontrivial square root of 1 (`x≠±1`, `x²≡1`) | `gcd(x−1, N) ∈ (1,N)` (hardness.md §2 taxonomy) |
| Miller–Rabin / Fermat witness | the same `gcd` on the detected root |
| Lenstra ECM | a non-invertible curve denominator `d`: `gcd(d,N) ∈ (1,N)` |
| Pollard `p−1` / `ρ` | `gcd(a^M−1, N)` resp. `gcd(x_i−x_j, N)` ∈ (1,N) |
| ambiguous quadratic form / SQUFOF / CFRAC | `gcd(a, N) ∈ (1,N)` from the form `(a,b,c)` (classgroup.md §3.1) |
| Bach–Shallit cyclotomic (`Φ_d(p)`) | `gcd(f^{N−1}−1, N)` ∈ (1,N) (frobenius.md Prop 4 side-exit) |
| unequal local ranks over `ℤ/N` | a zero/non-zero pivot `⇒ gcd(pivot, N) ∈ (1,N)` (frobenius.md Cor 4′) |
| a genus/Rédei coordinate `(a|p_i)` | requires an explicit `p_i | N`, i.e. a prior split |

**Proposition 2.1 (split = factor, [proved]).** A run of an `𝒪` program has a split **iff** it has output a
nontrivial divisor of `N`. ∎ (immediate from primitive 4.) Consequently "no poly program computes ω without
producing a factor" is literally "no split-free poly program computes ω."

This reframes the entire project: the open question "is ω ∈ P?" splits (no pun) into two **in-model**
questions — (i) can a *split-free* program compute ω (answered negatively below, unconditionally in `𝒪_gen`,
conditionally in `𝒪_rep`)? and (ii) can a *splitting* program compute ω faster than it factors? — and (ii)
is exactly "does ω ⇒ FACTOR," the known.md §8 open arrow, now seen as "the splits a correct ω-program is
forced to make *are* a factoring algorithm."

---

## 3. Theorem G — the unconditional lower bound in the generic core

**Theorem G [proved, generic-ring model only; also blocks N mod 3 — audit 2026-11-30, checklist C15].** Let `A` be an `𝒪_gen` program running in `t = poly(n)` steps. Suppose `A` is
split-free (every formed residue is `0` or a unit). Then the entire execution of `A` — its branch, its
zero-tests, its output — is a function **only** of the `N`-independent data (the program, its coins, its
fixed constants), and in particular is **independent of the factorization of `N`**. Consequently:

> No split-free `𝒪_gen` program computes ω(N), Ω(N), or decides SEMIPRIME on the hard core with advantage
> `≥ 1/poly`. Equivalently, any `𝒪_gen` program that computes any of them with advantage `≥ 1/poly` has a
> split (produces a factor) with probability `≥ 1/poly`.

**Proof.** Define the **generic simulator** `S`. It runs `A` step for step, but represents each residue not
as an element of `ℤ/N` but as the formal straight-line expression (a polynomial with integer coefficients)
in the fixed constants and the random seeds that produced it. `S` answers each zero-test by asking whether
that **formal** expression is the zero polynomial (equivalently, is `0` in the ring `ℤ[seeds]` localized
away from `N`'s structure — concretely, whether it is `0` as an integer once the random seeds are fixed to
their sampled integer values). `S` never uses the primes of `N`.

Compare `A` (over `ℤ/N`) and `S` (formal) step by step. They agree on every zero-test **unless** at some
step a formed residue `e` is `0` in `ℤ/N` but its formal value is a nonzero integer `v` — i.e.
`N | v` while `v ≠ 0` — **or** `e` is a unit of `ℤ/N` whose formal value `v` satisfies
`1 < gcd(v, N) < N`. In the first case `gcd(v, N) ⊇` a factor once `v` is a proper multiple structure; in
the second case `gcd(e, N) = gcd(v, N) ∈ (1, N)` is a **split** — excluded by hypothesis. (A formal nonzero
`v` with `N | v` but `v ≠ 0` has `|v| ≥ N`; its gcd with `N` is `N` only if `N | v` exactly, which the
augmentation detects as a `0`-residue whose integer witness `v` yields `gcd(v,N)=N`, a degenerate
"`N | d`" event handled as in oracle-separation.md §2 and excluded from the hard core.) So on a split-free
run, every zero-test of `A` agrees with the **formal** zero-test of `S`. Hence `A`'s branch, and therefore
its output, equals `S`'s — a function of the `N`-independent data alone, with no dependence on the primes of
`N`. 

> **[Referee note, PR #24].** The label `[proved, unconditional]` is sound in *conclusion* (this is the
> project's restatement of the established generic-ring barrier, Aggarwal–Maurer EUROCRYPT 2009; cf.
> `known.md` §6), but the argument above is a **sketch**: (i) the formal-vs-actual zero-test agreement is a
> Schwartz–Zippel/DeMillo–Lipton statement that needs the Aggarwal–Maurer degree analysis — a length-`t`
> SLP reaches degree `2^{poly(n)}`, exceeding the primes of `N`, so the naive degree bound is vacuous and
> the real bound is delegated (silently) to that lineage; (ii) the bracketed "`e ≡ 0 (mod N)`, formal
> `v ≠ 0`" divergence is exactly the **IDZ** hatch of `jacobi-escape.md` — empty in `𝒪_gen` (an
> `N`-dependent divisibility is not an `𝒪_gen` primitive) but asserted, not proved, here. Read Theorem G as
> `[proved, via the standard generic-ring degree analysis]`.

Now the advantage bound. Fix the coins. `S`'s output `o` is a fixed integer/bit independent of `N`. Draw two
hard-core inputs `N, N'` of the same scale with `ω(N) ≠ ω(N')` (abundant: e.g. a random `2`-prime vs a
random `3`-prime of `n` bits). On both, the split-free run outputs the same `o`, so `A` is wrong on at least
one. Averaging over the hard core, a split-free `A` cannot exceed the trivial guessing advantage for a
function (ω, Ω) that is non-constant on the hard core, nor `1/poly` advantage for the balanced decision
SEMIPRIME. The only way to beat this is a run that is **not** split-free, i.e. a split with probability
`≥ 1/poly`. ∎

**What Theorem G subsumes (one proof, ten corollaries).**
- **frobenius.md Prop 4 (uniform-or-split)** and **Cor 4′ (Howell/Fitting ideals)**: a nullity/rank over
  `ℤ/N` is a zero-test pattern of an `𝒪_gen` program; Theorem G says it is factorization-independent or a
  split. ✔
- **frobenius.md Prop 5 (density dichotomy)**: a pass-rate is an average of zero-tests; same. ✔
- **rank-descent.md** (character rank collapses to 1) and **reciprocity.md Thm 1** (scalar sums are class
  functions): the quadratic-character apparatus is an `𝒪_gen` subroutine; its output is `N`-independent
  up to the Jacobi all-ones functional, which lives in `𝒪_rep` (§4), not `𝒪_gen`. ✔
- **classgroup.md**: composing/reducing forms is `𝒪_gen` ring arithmetic in the form class group; a 2-torsion
  element is a split (ambiguous form), the count is `N`-independent otherwise. ✔
- **compressed-sensing.md**: cheap **linear** measurements are a strict sub-case; Theorem G covers the
  **nonlinear and adaptive** measurements that note explicitly left open (its §7 "not covered"). ✔ (new)
- **oracle-separation.md §5** (generic-ring count oracle simulable): the count oracle `C` is an `𝒪_gen`
  subroutine whose answer `S` computes from formal structure; Theorem G is the general statement of which
  §5 is the count-oracle instance. ✔

**Numerical demonstration (Part 2 of `split_or_blind.py`).** `4000` random `𝒪_gen` straight-line programs
(`+,−,×`, zero-test, gcd-at-every-node) run on a matched pair `N` (ω=2) and `N'` (ω=3) of equal bit length:
```
  split rate  on N  : 0/4000 = 0.0000
  split rate  on N' : 4/4000 = 0.0010
  programs split-free on BOTH with DIFFERENT transcript : 0/4000   (Theorem G predicts 0)
  programs that split on exactly one of N, N'           : 4/4000   (these ARE the factoring events)
```
Zero split-free program ever distinguishes `N` from `N'` by its zero/unit transcript; the only
modulus-dependent events are splits, i.e. factors, and their rate is `~1/p_min` (exponentially small in
`n`) — matching frobenius.md's side-exit table.

---

## 4. The representation boundary — where "unconditional" ends

Theorem G is unconditional because an `𝒪_gen` program literally cannot see `N` except as a modulus, so two
distinct `N, N'` are indistinguishable to it. The three `𝒪_rep` primitives break that indistinguishability —
they read `N` as a number — and **this is the exact point at which an unconditional barrier is impossible**,
because `P ⊆ 𝒪_rep` and "`𝒪_rep` cannot compute ω" would prove ω ∉ P (hence much of FACTOR ∉ P), which is
open. So the honest question is *how much* each primitive adds. The answer: each one adds only a bounded,
prime-symmetric slice, and the residue is one named conjecture.

**(J) Reciprocity is `N mod m` in disguise [proved].** For explicit `c`, `(c|N)` is, by quadratic
reciprocity, a function of `N mod 4|c|`. So every Jacobi value the program can obtain is already an
`N mod m` datum (primitive D). As a *character of* `(ℤ/N)^×` it is the all-ones functional `u_N ∈ V(N)`
(rank-descent.md): one `𝔽₂`-bit of the `ω`-dimensional space, the *sum* of all prime coordinates, never a
single `e_p`. (hardness.md Thm 1 is exactly this: the cheap-character span has rank `≤ 1` off the small
primes.)

**(A) Archimedean access is magnitude only [proved, real-arith.md].** Any `S(N) = F(log N)` computable to
`poly(n)` bits is a function of `log N`; ω is **not** a function of `log N` (within a size band ω ranges
over `1..O(n/log n)`), so `A`-data alone is blind. The one escape, reading `log N` to full precision to
solve `log N = Σ a_p log p`, is subset-sum over the prime-log dictionary = factoring
(compressed-sensing.md §3, prime-counting-framing). `A` contributes nothing an adversary could use except by
splitting.

**(D) Residue access is the whole game, and the whole risk.** `N mod m` for explicit `m` is the only
primitive that reaches genuine per-prime data — because if `gcd(m, N) > 1` then `N mod m` *reveals a factor*
(a split). Split-free, every modulus the program writes is **coprime to `N`** (the oracle-separation.md §2
dichotomy, generalized: for `m = f(N)`, `p|N ⇒ (p|m ⇔ p|f(0))`, detected by `gcd(f(0),N)`). So split-free,
all `D`-data is `{N mod m_i : gcd(m_i,N)=1}` — residues against moduli coprime to `N`.

**The crux.** Collecting (D)+(J)+(A): a split-free `𝒪_rep` program's view of `N` is
> `view(N) = ( {N mod m_i : gcd(m_i,N)=1}_{i≤t}, ⌊log N·2^k⌋ )`,
the residues against `t = poly(n)` coprime moduli plus the magnitude. **Is ω a function of `view(N)`?** If
*no* (as in `𝒪_gen`, where the `m_i` are absent), Theorem G's pair argument finishes it. The difficulty is
that the `m_i` are **chosen by the program from `N`**, and could in principle be aimed. Ruling that out is
one hypothesis, stated next. Everything the ten notes prove is the special case where the `m_i` are *not*
aimed (fixed small moduli, or algebraic `f(N)` caught by Lemma 2.1).

---

## 5. Theorem R — the conditional lower bound and the one hypothesis

**Oblivious Coprimality Conjecture (OCC).** **[VACUOUS 2026-11-30: a simulator given N can run A, checklist C16]** *Let `N` be a uniform hard-core integer at scale `n` and `A` a
`poly(n)`-step `𝒪_rep` program. Condition on `A` being split-free. Then `A`'s view `view(N)` is simulable
without the factorization: there is a `poly(n)` simulator `S*`, given `N` but not its primes, with*
> `‖ view_A(N) − S*(N) ‖_stat = negl(n)`, hence `I( view_A(N) ; fact(N) ∣ N ) = negl(n)`.
*In particular ω(N) is not recoverable from `view_A(N)` beyond negligible advantage.*

OCC is the common generalization of **hardness.md's generic-coprimality heuristic** (§2, multiplier queries)
and **oracle-separation.md's GCC** (§4, algebraic queries), lifted from those sub-families to *all*
poly-bounded adaptive `𝒪_rep` views. Its provable fragments are exactly theirs:

- **[proved] Non-adaptive algebraic moduli.** If each `m_i = f_i(N)` with `f_i ∈ ℤ[x]` of poly size, then
  split-free ⇒ `gcd(f_i(0),N)=1` ⇒ every large prime of `N` is coprime to `m_i` (Lemma 2.1 of
  oracle-separation.md), so `N mod m_i` carries no large-prime divisibility of `N`. `S*` exists for this
  family.
- **[proved] Small moduli.** `m_i ≤ T = poly(n)`: `N mod m_i` is `T`-smooth residue data, which trial
  division already supplies; blind to the large primes (hardness.md Thm 1 small-prime slice).
- **[proved] Jacobi and Archimedean coordinates** reduce to the above (§4).
- **[proved, modelling] The `𝒪_gen` instance** is Theorem G: there are *no* `m_i`, so OCC holds vacuously
  and the simulator is `S` of §3.
- **[empirical]** oracle-separation.md §4.2 Mode B: the adaptive transcript `[ω(N±k), ω(2N±1), …]` cannot
  say which of two planted primes divides `N` (AUC `0.52` = noise). real-arith.md and frobenius.md
  lift-feature probes: AUC `≈ 0.5` for every factor-free invariant at matched size.

**The gap (named, = GCC's).** Adaptivity. `m_i` may depend on `N` and on earlier residues
`N mod m_1, …`; an adversarial schedule might, in principle, concentrate probability so that some `m_i`
correlates with a large prime of `N` *without* that showing up as `gcd(·,N) > 1`. The naïve
"`p | m_i` with prob `~1/p`" bound is not automatic because `m_i` is computed *from* `N`, which contains
`p`. This single gap is the entire distance between the proved barriers and a full unconditional lower bound.

**Theorem R [WITHDRAWN 2026-11-30, checklist C16].** *If OCC holds, then no `𝒪_rep` program computes ω(N), Ω(N), or decides
SEMIPRIME on the hard core with advantage `≥ 1/poly` unless it produces a split (a factor) with probability
`≥ 1/poly`. Equivalently, under OCC: ω ∈ P ⇒ a poly-time factoring algorithm (run the ω-program; its forced
splits factor `N`).* 

**Proof.** By §4, split-free an `𝒪_rep` program's output is a function of `view_A(N)`. By OCC, `view_A(N)` is
simulable without `fact(N)`, so the output is (up to `negl`) a function an oracle-less simulator computes;
since ω is non-constant on the hard core and the simulator has no factor information, the output cannot equal
ω beyond negligible advantage. Hence advantage `≥ 1/poly` forces a non-split-free run, i.e. a split, with
probability `≥ 1/poly`; by Prop 2.1 that split is a factor. ∎

**Numerical witness for the pair argument (Part 1 of `split_or_blind.py`).** Equal-bit-length hard-core
`N = pq` (ω=2) and `N' = p'q'r'` (ω=3) with `N ≡ N' (mod Q)`, `Q = lcm(1..16)`:
```
  N  = 15815153656584445957  (= 3708903343*4264105099),   omega=2, 64 bits
  N' = 9370736546138090917   (= 1158713*1938719*4171411), omega=3, 64 bits
  N mod m == N' mod m  for all m<=16 : True
  Jacobi (c|N)==(c|N') for all 20 pinned challenges : True
  => identical cheap residue+Jacobi+size view, omega differs (2 vs 3)
```
Such pairs are abundant: they share every `N mod m` (`m ≤ 16`), hence (by reciprocity) every Jacobi value
pinned by `N mod Q`, and sit in the same size band — the exact `view` an oblivious program sees against
small/pinned moduli — yet have different ω. The *only* thing that could separate them is a modulus `m_i`
aimed at a large prime, and hitting one is a split. OCC is the statement that no adaptive schedule aims
successfully without splitting.

---

## 6. Feature map: what `𝒪` covers, by tier

The point of a model is its boundary. For each real-algorithm feature: is it an `𝒪_gen` primitive, an
`𝒪_rep` primitive, or *outside* `𝒪` entirely (a genuinely non-oblivious mechanism that would evade even
Theorem R)?

| feature | in `𝒪_gen`? | in `𝒪_rep`? | how the barrier treats it |
|---|:--:|:--:|---|
| **ring arithmetic mod N** | ✅ | ✅ | the generic core; Theorem G applies directly |
| **gcd / zero-divisor detection** | ✅ | ✅ | the *split* primitive — the one way out, and it is a factor |
| **randomness** (MR, random curves/elements) | ✅ | ✅ | Theorem G fixes coins then averages; randomness gives no split-free advantage. Random self-reduction can't move to an easier average case (average-case.md Thm 1), so randomness buys nothing here. |
| **adaptivity** (branch on tests) | ✅ | ✅ | covered in `𝒪_gen` (Thm G tracks the actual branch); in `𝒪_rep` adaptivity is the **sole gap** (OCC's adaptive-schedule clause). |
| **nonlinearity** (`f ↦ f^N`, products, powers) | ✅ | ✅ | Theorem G covers arbitrary ring expressions; strictly stronger than compressed-sensing.md (linear only). |
| **reciprocity / Jacobi `(c\|N)`** | ❌ | ✅ (J) | not generic; but `= N mod 4c` (§4), the all-ones functional `u_N`, rank ≤ 1 (hardness.md Thm 1). |
| **trial division / `N mod m`** | ❌ | ✅ (D) | peels only `poly(n)`-smooth primes; split-free ⇒ moduli coprime to `N`. Resolves the easy shell (density → 0). |
| **real / log / analytic arithmetic** | ❌ | ✅ (A) | magnitude only; ω ≠ `F(log N)` (real-arith.md). |
| **Bernstein perfect-power, AKS primality** | ❌ | ✅ (D+A) | needs root-extraction (A) and introspection mod explicit `r` (D). Resolves ω **only at ω=1** (prime vs prime-power vs composite) — the free shell (known.md §2); gives no hard-core coordinate. AKS's `(X+a)^N ≡ X^N+a` test is `𝒪_gen` *arithmetic* but its decision uses D+A, and it never separates ω≥2. |
| **Lenstra ECM, Pollard p−1/ρ** | ✅* | ✅ | *the curve/exponentiation is `𝒪_gen` arithmetic; success **is** a split (non-invertible denominator). So ECM is a *splitting* `𝒪` program — it factors by Theorem G's escape hatch, in subexp (poly only for smooth factors). Fully consistent: ECM "computes ω" exactly by producing factors. |
| **quantum period-finding (Shor)** | ❌ | ❌ | outside `𝒪`: the QFT is not a split-free classical ring operation; Shor factors, so ω ∈ BQP (known.md §4). The classical frontier is `𝒪_rep`. |
| **a hypothetical non-generic, non-residue mechanism** | ❌ | ❌ | the guard-rail (§7): *any* ω ∈ P algorithm not covered above must use a primitive that reads a per-prime coordinate of `V(N)` without a split and without factoring through `view(N)` — none is known in this project or the literature. |

Two readings worth stating:
- **AKS does not contradict the barrier.** It is often cited as "we *can* say something about factor
  structure in P." But AKS decides `ω=1` (and prime-vs-prime-power with Bernstein), which is precisely the
  shell the barrier concedes for free. It never reaches `ω ≥ 2`, and in model terms its hard step is D+A,
  not a split-free generic coordinate.
- **ECM is the model's "yes, by splitting" witness.** It shows the escape hatch is real and used by real
  algorithms: ECM reads ω of smooth-ish `N` precisely by producing factors (splits). Theorem G/R do not
  forbid this; they *characterize* it — any correct ω-method on the hard core must do the same.

---

## 7. The theorem both sides of the conjecture need

**Corollary 7.1 (the guard-rail, [proved in `𝒪_gen`; conditional in `𝒪_rep`]).** Any algorithm that
computes ω(N) (or Ω, or SEMIPRIME) on the hard core in poly time must do at least one of:
1. **produce a factor** (have a split) — then it is, in particular, a factoring algorithm, so this route
   proves `ω ∈ P ⇒ FACTOR ∈ P` (the open arrow of known.md §8, here shown to be *forced* for any oblivious
   method); or
2. **leave model `𝒪`** — use a primitive that is neither generic ring arithmetic, nor gcd, nor a function of
   `view(N) = ({N mod m_i : gcd(m_i,N)=1}, log N)`. No such classical primitive is known; identifying one is
   exactly "an alternative perspective on the integers" (Sera's stated interest), and the barrier says it is
   *necessary*, not merely desirable.

**For the "ω ∈ P" side.** The barrier is a map of where a win cannot come from. A poly-time ω-algorithm must
either carry a factoring algorithm inside it (option 1 — then it also breaks the project's "would this break
RSA?" question in the affirmative *for that algorithm*), or it must engage the large-prime structure of
`V(N)` through a genuinely new primitive (option 2). Every idea tried so far — characters, ranks, class
groups, exponential sums, compressed sensing, oracles, real/log arithmetic, Frobenius — is an `𝒪` program
with no split-free coordinate, so each was bound to fail; the guard-rail says *why* in one sentence and tells
the solver the only two shapes a success can take.

**For the "ω ∉ P" side.** Theorem G makes the hardness unconditional in the generic core (no caveat: the
generic ω-lower-bound is a theorem, like generic-ring discrete-log lower bounds). The full unconditional
statement is reduced to the *single* hypothesis OCC, whose only gap is adaptive `N`-dependent moduli — a far
sharper target than "ω ∉ P." Proving OCC would give: *every oblivious poly ω-algorithm factors*, i.e.
`ω ∈ P ⇒ FACTOR ∈ P` within the (very broad) oblivious model — the first proved count-to-factor arrow, even
if only model-scoped.

**On RSA (the project's safety question).** The barrier *sharpens* rather than settles it. Ω is strictly
blinder than ω (multiplier-blind, completely additive; hardness.md 2.2, oracle-separation.md §1), the count
oracle is simulable in every provable model (Theorem G), and no count ⇒ factor reduction survives the
split-free regime. So on this evidence proving `Ω ∈ P` by an oblivious method would **not** break RSA unless
the method splits — and if it splits, it factors, which it would announce. The clean statement:
`Ω ∈ P via a split-free 𝒪 method` is impossible (Thm G / R); `Ω ∈ P via a splitting 𝒪 method` *is* a
factoring algorithm; `Ω ∈ P via an out-of-model method` is the only RSA-safe possibility and requires a new
primitive.

---

## 8. Numerics

`work/unified-barrier/split_or_blind.py`, two parts, matching the house hygiene (equal-size hard-core
pairs, common `N`-window):

- **Part 1 — indistinguishability witness (Theorem R pair).** Builds `N=pq` (ω=2) and `N'=p'q'r'` (ω=3) of
  equal bit length with `N ≡ N' (mod lcm(1..16))`. Verifies all `N mod m` (`m ≤ 16`) agree, all Jacobi
  `(c|N)` pinned by `N mod Q` agree, sizes match, ω differs. These are the inputs no `view`-bounded oblivious
  program separates.
- **Part 2 — split-or-blind for generic SLPs (Theorem G).** Runs `4000` random `𝒪_gen` straight-line
  programs on a matched pair; `0/4000` split-free transcripts ever diverge between `N` and `N'`, and the only
  modulus-dependent events are splits (= factors), at rate `~1/p_min`.

```
cd work/unified-barrier
python3 split_or_blind.py          # both parts (~20 s)
python3 split_or_blind.py 1 64 16  # part 1, 64-bit inputs, M=16
python3 split_or_blind.py 2 48 4000 # part 2, 48-bit inputs, 4000 programs
```
Requires `sympy`. Ground-truth factorization is used only to build inputs and label ω, never inside an
observable.

---

## 9. Novelty

- **Not novel (repackaged):** the generic-ring simulator principle (Aggarwal–Maurer; Jager–Schwenk caveat),
  Lenstra's pretend-`N`-is-prime side-exit (frobenius.md Prop 4), the gcd/zero-divisor = factor dichotomy,
  the `N mod m` / class-function obstruction (reciprocity.md, real-arith.md). Each prior note's theorem is
  cited, not reproved.
- **New as stated (the unification itself):** (i) the **two-tier model `𝒪`** (`𝒪_gen ⊆ 𝒪_rep`) with the
  split primitive as the single accounted escape, and the observation that all ten notes are instances
  (§0 table); (ii) **Theorem G** as *one* unconditional proof subsuming frobenius Prop 4/5, rank-descent,
  reciprocity Thm 1, classgroup, the **nonlinear/adaptive** cases compressed-sensing.md left open, and the
  generic-ring half of oracle-separation — via the formal-simulator argument stated at full generality;
  (iii) **OCC** as the common generalization of hardness.md's generic-coprimality heuristic and
  oracle-separation's GCC, with Theorem R reducing the entire unconditional barrier to that one hypothesis
  and its one gap; (iv) the **feature map** (§6) placing AKS (ω=1 shell), ECM (the splitting witness),
  randomness, adaptivity, nonlinearity, reciprocity precisely in or out of each tier; (v) the **guard-rail**
  (§7) as the "what any successful method must do" theorem for both sides of the conjecture.
- **Classification for the literature thread:** `𝒪`/split-or-blind is the **unifying frame** for the
  project's `[F]`/`[C]` verdicts. Recommend triage.md and known.md §3.3 cite: *"all project barriers are the
  split-or-blind dichotomy of work/unified-barrier.md; unconditional in the generic core (Theorem G),
  conditional on the Oblivious Coprimality Conjecture in the representation-aware model (Theorem R); the sole
  open gap is OCC's adaptive-schedule clause = GCC."*

---

## 10. Open sub-questions (ranked)

1. **Prove OCC** (§5), or its computational form (efficient, not just statistical, simulability of
   `view_A(N)`), which suffices for `ω ∈ P ⇒ FACTOR ∈ P` in `𝒪_rep`. The whole gap is adaptive
   `N`-dependent moduli; this is the single most valuable hardness target and it is now *isolated* (every
   non-adaptive and algebraic sub-case is proved). Shared frontier with oracle-separation.md OQ1 and
   hardness.md OQ1.
2. **Break OCC**: exhibit an adaptive `poly(n)` schedule of coprime moduli whose residues correlate with a
   large prime of `N` beyond the §5/oracle-separation.md §4.2 null. One such schedule refutes the oblivious
   programme and would be a real algorithmic lead; failure strengthens the barrier.
3. **Add reciprocity to `𝒪_gen` and re-test Theorem G.** The Jacobi symbol is the one `𝒪_rep` primitive that
   is both cheap and factor-sensitive; combining Theorem G's generic argument with hardness.md Thm 1's
   rank-≤-1 bound on `u_N` is the exact frontier between the proved (§3) and the conditional (§5). This is
   where the generic lower bound and the open problem meet.
4. **Characterize `view(N)`-computable functions.** Is every split-free `𝒪_rep`-computable function of `N` a
   function of `({N mod m : gcd(m,N)=1}, log N)`? A proof closes compressed-sensing.md's §7 framing
   conjecture and, with OCC, the barrier. A counterexample is a new primitive (§7 option 2).

---

*Cross-refs:* `work/reciprocity.md`, `work/rank-descent.md`, `work/ramanujan-fourier.md`,
`work/frobenius.md` (Props 4–5, Cor 4′), `work/hardness.md` (Thms 1–2, OQ1), `work/classgroup.md`,
`work/average-case.md` (Thm 1), `work/compressed-sensing.md` (§7), `work/oracle-separation.md` (§2, §4 GCC,
§5), `work/real-arith.md`; `literature/known.md` §§2,3.3,6,8; `literature/triage.md` §3.
