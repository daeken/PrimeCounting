# Conditional hardness of counting prime factors

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Theorem 1 is a restricted-model statement. **Theorem 2 holds only for query-only reductions that never see N** (C16); "information-theoretically undetermined" is false for a reduction that holds N. §3 stands as an empirical result within its scope.

**Thread role:** the "NOT in P" / hardness worker.
**Targets fed in:** fourier.md #10 (Boolean–Walsh spectrum of ω) and #13 (cheap‑character
subgroup meta‑lemma, supporting #5/#6); algebraic.md C2 (semiprime wedge), C3/D1 (the
ω ⇒ factor arrow), A2 (does a `#{x²≡1}`‑oracle factor?).
**One‑line result.** Three independent "factorisation‑oblivious" handles on ω(N) — character /
Fourier, an ω‑oracle under multiplication, and the Boolean–Walsh spectrum — all fail for the *same*
structural reason, and that reason can be stated as theorems. Together they give a method‑scoped
conditional‑hardness statement: **any of these cheap mechanisms computing ω would compute the
factorisation.** This is evidence for, not a proof of, ω ∉ P.

Everything below is for odd N; the prime 2 is an O(1) correction handled separately. All claims
marked **[proved]**, **[empirical]**, or **[modelling assumption]**.

---

## 0. The common skeleton

Write `G = (Z/N)^*`. For odd `N = ∏_{p|N} p^{a_p}`, CRT gives `G ≅ ∏_p (Z/p^{a_p})^*`, each factor
cyclic of **even** order, so the 2‑torsion

> `V(N) := { χ ∈ Ĝ : χ² = 1 }`  is an `F₂`‑vector space of dimension **ω(N)**,

with a canonical **prime basis** `{e_p : p | N}`, where `e_p` is the unique order‑2 character
supported on the p‑component (the Legendre symbol `(·|p)` lifted through CRT). Equivalently
`#{x : x² ≡ 1 mod N} = 2^{ω(N)} = |V(N)|` (the anchor every fourier.md idea orbits).

The whole difficulty is that **the basis of `V(N)` *is* the list of primes.** Reading any single
coordinate `e_p` means naming `p`. Every cheap operation below turns out to touch only an
`O(1)`‑dimensional (or small‑prime) slice of this `ω`‑dimensional space. Sections 1–3 make that
precise for the three mechanisms; §4 assembles the conditional.

---

## 1. The cheap‑character meta‑lemma  [proved, one modelling assumption]

**The factorisation‑oblivious model `M`.** An algorithm may access `N` only through:
(i) ring arithmetic in `Z/N`; (ii) `gcd(c, N)` for an explicitly written integer `c`;
(iii) the Jacobi symbol `(c | N)` for explicit `c` (poly‑time by reciprocity — the one genuinely
factor‑sensitive primitive that needs no factorisation); (iv) `(c | q)` for explicit `c` and an
explicit modulus `q` the algorithm writes down; plus arbitrary `N`‑independent computation. This is
the standard "number‑theoretic black box": precisely the primitives that provably do **not** expose a
factor. "Explicit" = `poly(log N)` bits on the tape, so every modulus `q` in (iv) is `≤ T` for some
`T = poly(log N)`.

**Theorem 1 (cheap quadratic characters span an `O(1)`‑dim, small‑prime slice).**
Let `χ` be a quadratic character of `G` that some `poly(log N)`‑time algorithm in model `M` evaluates
correctly on every unit input. Then, as a vector in `V(N)`,

> `χ ∈ span( {e_p : p | N, p ≤ T} ∪ {u_N} )`,  where `u_N := Σ_{p|N} (a_p mod 2)·e_p` is the class of
> the Jacobi symbol `(·|N)`.

Hence the `F₂`‑span `H_N` of **all** `M`‑evaluable quadratic characters obeys
`rank(H_N) ≤ #{p | N : p ≤ T} + 1`. After peeling the `T`‑smooth part of `N` (free: trial
division / ECM in `poly(log N)`), `rank(H_N) ≤ 1`, while `dim V(N) = ω(N)`.

**Proof.**
*Step 1 (the evaluated function is a product of symbols).* `χ` is a fixed homomorphism `G → {±1}`, so
the algorithm's output is multiplicative in the input `a`. The only primitives whose value depends on
`a` and is read out as a sign are `(f(a) | N)` and `(f(a) | q)`, with `f` a ring expression in `a`.
Constants (`gcd(c,N)`, symbols of `a`‑independent arguments) contribute an `a`‑independent sign.
Therefore, up to that sign,
`χ(a) = ∏_i ( f_i(a) | m_i )`, each `m_i ∈ {N} ∪ {q ≤ T}`.
*Step 2 (each symbol decomposes on the prime basis).* `(f(a)|N) = ∏_{p|N} (f(a)|p)^{a_p}` by CRT.
A factor `(f(a)|p)` is a character of `G` in the variable `a` only when it factors through the
p‑component as a power of the order‑2 character there, i.e. equals `e_p` (or is trivial). So
`(·|N) = u_N ∈ span{e_p}` and more generally every `(f_i(a)|N) ∈ span{e_p : p|N}`. A symbol
`(f_i(a)|q)`, `q ≤ T`, has conductor dividing `q`; to be a character of `G` its conductor must divide
`N`, hence is supported on primes `p | N` with `p ≤ T`, so it lies in `span{e_p : p|N, p≤T}`.
*Step 3 (assemble).* In `V(N)` a product of symbols is a *sum* of their classes, so
`χ ∈ span({e_p:p|N,p≤T} ∪ {u_N})`. Ranging over all such `χ` gives the rank bound. ∎

**[modelling assumption], stated honestly.** Step 1 silently assumed no `a`‑dependent `gcd(f(a),N)`
returns a nontrivial divisor. If one does, on a `1/poly` fraction of `a`, the algorithm has *found a
factor* — it has left model `M` and is a (partial) factoring algorithm, which is exactly the thing we
are separating `ω` from. On the `1−o(1)` fraction of inputs with only trivial gcds the proof holds,
and a character agreeing with `χ` there equals `χ`. So Theorem 1 is unconditional *within* the
oblivious model and the escape hatch is itself "…unless you factor." This is the one soft spot and it
is the standard generic‑model caveat, not a gap in the algebra.

**What it says in words.** The only `ω`‑information a factorisation‑oblivious character computation can
extract is (a) the atoms `e_p` for **small** primes — which trial division already hands you for
free — and (b) the **single** global bit `u_N` (the Jacobi symbol). It never reaches the large‑prime
part of `V(N)` where ω's difficulty lives. This is the rigorous form of the `[F]`/`[C]` verdicts that
fourier.md stamps on ideas #1, #5, #6, #9 and known.md §5.2/§7, and it is the promised negative lemma
for #13.

**[empirical] confirmation** (`work/spectra.py`, part B; odd `N` with 1–6 prime factors, ~2^34–2^63):

```
                     N  omega  rank(all atoms)  rank(cheap)  small p|N
             592426033      3                3            1          0
       116859816003641      5                5            1          0
   9606140890431008179      6                6            1          0
             ...            ...              ...          1         ...
  rank(cheap) <= (small primes of N) + 1 : True   on every trial
  max( omega - rank(cheap) ) over trials = 5   ← exactly "what factoring buys"
```

`rank(cheap) = 1` on every small‑prime‑free `N` regardless of ω; the full atom set has rank ω. The
gap `ω − 1` is the dimension the oblivious methods are blind to.

---

## 2. The bare‑count‑oracle ⇒ factoring question (open) + a conservation‑law barrier  [proved]

Target: algebraic.md C3/D1, A2, and the literature scout's flag (known.md §3.3) —
***does a bare count oracle for ω (or Ω, d, or `#{x²≡1}=2^ω`) imply poly‑time factoring?***
**This is open, and it is the top‑priority question for the hardness side.** The scout's point is
decisive: *every* oracle known to yield poly‑time factoring reveals **multiplicative group structure**
— φ(N), σ(N), Carmichael λ(N), a multiplicative order, an elliptic curve's point count (known.md
§3.2–§3.3). A bare count returns a single integer with no such structure, and **no reduction from any
bare count to factoring is known.** So I do *not* claim to resolve it; §2 (a) pins down the right
taxonomy and (b) proves a barrier ruling out the most natural reduction family — genuine partial
progress, not a resolution.

**Oracle taxonomy (the distinction the scout asked for — get this right or everything blurs).**

| Oracle, on query input | Returns | Factors `N`? |
|---|---|---|
| **bare count** ω(M), Ω(M), d(M) | one integer | **OPEN** — no known reduction (this §) |
| **bare `#{x²≡1 mod M}` = 2^{ω(M)}** | one integer | **OPEN** — ≡ bare ω, see **2.3** |
| **per‑`a` root‑*count*** `#{x : x²≡a mod N}` | `0` or `2^ω` | **not known** — equals (QR‑indicator of `a`) × 2^ω, i.e. a *quadratic‑residuosity* oracle plus bare ω; QR is itself believed hard (Goldwasser–Micali) and **not known to factor** |
| **per‑`a` root‑*finder*** returns an `x` with `x²≡a` | a witness | **YES, trivially** — `gcd(x−1,N)` for a nontrivial root of 1 (classical) |

The cliff is **count vs. witness**, not which number is counted. A *finder* factors; a *counter* — even
the richer per‑`a` one — is not known to. Only the bare‑count row is the project's open question; the
root‑finder row is the well‑known easy direction and must not be conflated with it.

**Observation 2.1 (multiplier identity, [proved]; verified exactly in `spectra.py` part C).**
For squarefree `m`,
> `ω(mN) − ω(N) = #{ p | m : p ∤ N }`.
So choosing `m = ∏_{p∈S} p` for a set `S` of primes, **one ω‑query returns `#{p∈S : p | N}`** — a
*counting / group‑testing* query on the hidden set `P(N) = {primes dividing N}` restricted to `S`.

**Observation 2.2 (Ω is multiplier‑blind, [proved]).** Ω is completely additive, so
`Ω(mN) = Ω(m)+Ω(N)` and `Ω(N^k)=kΩ(N)` identically — the multiplier/power tricks leak **nothing**.
The ω‑oracle is strictly the leakier of the two; any product‑based reduction attaches to ω, not Ω.
(This is a clean reason the `Ω∈P` conjecture is, if anything, *safer* than `ω∈P` against this attack.)

**Observation 2.3 (a count‑oracle = an ω‑oracle, resolving half of A2, [proved]).**
`#{x : x²≡1 mod M} = 2^{ω(M)}` is multiplicative, so an oracle returning the **count** `2^{ω(M)}` is
polynomially equivalent to an ω‑oracle (take `log₂`), and inherits everything in this section. The
only version of A2 that factors `N` is the **witness** oracle: a nontrivial square root `x≠±1` of 1
gives `gcd(x−1,N)` a factor. *Counting without a witness* buys nothing new — which is the whole point.

**Theorem 2 (conservation law for multiplier‑based ω‑reductions).** **[RESTRICTED 2026-11-30 to query-only reductions, checklist C16]**
Any reduction that factors `N` using ω‑queries whose multipliers are built (by multiplication/powers)
from a pool of candidate primes must satisfy
> `(number of queries) × (largest multiplier’s prime‑count) ≥ π(√N) = N^{1/2+o(1)}`.
Hence it is **exponential in at least one of query‑count or query‑length**; no `poly × poly`
multiplier‑based reduction exists.

**Proof.** The nontrivial prime factors of `N` lie among the `M = π(√N)` primes `≤ √N` (at most one
larger prime, recovered by dividing the rest out). By 2.1 a query only yields information about a
candidate prime `p` if `p` is physically multiplied into that query's multiplier. Identifying which of
the `M` candidates divide `N` therefore requires the queries to *collectively address* all `M`
candidates (any unaddressed candidate is information‑theoretically undetermined). The total number of
prime‑slots across all queries is thus `≥ M`; distributing it over `Q` queries forces some query to
contain `≥ M/Q` primes, giving the stated product bound. Both extremes are realised: single‑prime
multipliers `m=p` (length `≤ ½log N`, i.e. `poly`) need `Q = M = exp` queries — this is literally
**trial division**; a balanced split needs `Q = poly(log N)` group‑testing queries but each multiplier
is a product of `Θ(M)` primes of `log m = Θ(√N)` bits — **exponential length**. ∎

**Interpretation (the input‑size barrier).** This is the oracle‑side mirror of Theorem 1. The cheap
character handle sees only small primes + one global bit; the cheap oracle handle, held to
`poly(log N)` resources, likewise sees only `poly(log N)`‑smooth divisibility — again *trial division*.
**Scope, stated honestly:** this bars the natural *multiplier‑based* family, which is where every
concrete attempt (A2, C3, the sqrt‑of‑1 count) lands. It is **not** a proof that *no* reduction
ω ⇒ FACTOR exists — that remains the open problem of known.md §3.2/§8. What it does is explain *why*
none has been found by these means and give the hardness branch a precise target: any reduction must
be **non‑multiplier‑based** (and, by Theorem 1, non‑character‑based) — i.e. genuinely new.

**Why even non‑multiplier queries look stuck (generic‑coprimality heuristic, [conjectural]).**
Theorem 2 only covers queries `Q` built as products of candidate primes. A bare‑count oracle may be
queried on *any* integer — `Q = N+k`, `N²−1`, `aᵗ−1`, etc. But a query answer `ω(Q)` carries
information about a prime `p | N` only if `p | Q`. The ways a `poly(log N)`‑size `Q` can share a
**large** prime `p` with `N` are strikingly limited:
`gcd(N+k, N) | k`, so `N+k` shares only primes `≤ |k| = poly`; `gcd(N^t−1, N)=1` and `gcd(a^t−1,N)`
is a *gcd* (cheap, factor‑finding when nontrivial — the witness route, not a count), not something a
count query controls. Heuristically, a `poly(log N)`‑size integer produced from `N` without already
isolating a factor is **coprime to every large prime of `N`** except with probability `poly/p`. If
this "generic coprimality of cheap queries to the large primes of `N`" can be made rigorous (it is the
oracle analogue of Theorem 1's small‑prime slice), it would upgrade Theorem 2 from *multiplier‑based*
to *all* poly‑bounded‑query reductions — i.e. a genuine "bare ω‑oracle ⇏ FACTOR in the generic
query model" theorem. **This is the single most valuable next target on the hardness side** and is
posed as Open Question 1 below. I flag it as heuristic, not proved: the gap is that `Q` is computed
*from* `N` (which contains `p`), so the `1/p` probability bound is not automatic and an adversarial
query schedule must be ruled out.

---

## 3. The Boolean–Walsh spectrum of ω is white noise  [empirical, matches a proved AC⁰ bound]

Target: fourier.md #10. View a predicate as `f : {0,1}^n → {±1}` of the `n = log₂N` bits of `N` and
measure its Walsh–Fourier spectrum. Low Fourier degree ⇔ junta/`AC⁰`‑like ⇔ easy; spread spectrum +
high noise sensitivity ⇔ hardness evidence. `work/spectra.py` part A, full cubes `[0,2^n)`:

```
n = 18 (262144 points)
target                                E[f]    wt<=1    wt<=2    wt<=3   NS.05   NS.10   NS.25
omega mod2 (mu-sign)                -0.005    0.000    0.001    0.004   0.301   0.425   0.497
Omega mod2 (Liouville)              -0.001    0.000    0.001    0.004   0.301   0.425   0.497
semiprime indicator                  0.554    0.383    0.392    0.394   0.192   0.271   0.325
[N mod 3 ==0] (easy control)         0.333    0.111    0.111    0.111   0.335   0.421   0.444
random control                      -0.003    0.000    0.001    0.004   0.301   0.425   0.497
```
(`wt<=d` = fraction of Fourier weight on levels `≤ d`; `NS.δ` = noise sensitivity under a `δ`‑bit flip.
`\hat f(∅)² = E[f]²`, so subtract that to read non‑trivial low‑degree mass.)

**Findings.**
- **ω mod 2 and Ω mod 2 (= μ‑sign, Liouville λ) are statistically identical to the random control** on
  every metric: mean ≈ 0, essentially *no* low‑degree weight above the constant
  (`wt≤3 → 0.004`, shrinking as `n` grows: 0.011 at `n=16` → 0.004 at `n=18`), and noise sensitivity
  converging to the random profile `0.30/0.43/0.50`. These parity bits look like **white noise** to any
  bounded‑degree / bounded‑depth test. This is the *measured* shadow of Green's **proved** `AC⁰`
  lower bound for μ/λ (known.md §6) and the Sarnak/Chowla randomness heuristic (§5.3): a low‑degree or
  small‑circuit computation of `ω mod 2` would have to show up as concentrated Fourier weight, and it
  is simply absent.
- **The easy control `[N≡0 mod 3]` is sharply low‑degree/concentrated** (`wt≤1 = wt≤2 = wt≤3 = 0.111`,
  all its non‑constant mass in one place) — the opposite signature, confirming the diagnostic separates
  easy from hard.
- **Semiprimality** (RSA‑modulus detector, algebraic.md C2) has a density bias (`E[f]≈0.55`) but once
  the constant is removed only `≈0.097` of its unit variance sits at degree ≤3 — ~87% is high‑degree.
  So distinguishing `ω=2` is *also* essentially a high‑degree predicate, consistent with
  semiprime‑recognition being open/believed hard (known.md §8). It is less noise‑sensitive than the
  parity bits purely because it is biased, not because it is structured.

**Caveat (honest):** this is empirical over dyadic windows up to `2^18`; it is *evidence*, in the
same spirit as, and consistent with, the proven `AC⁰` bound — not itself a lower bound. The value is
that ω/Ω‑parity and semiprimality fall on the *hard* side of a diagnostic that cleanly flags the easy
side.

---

## 4. What this assembles into

The three mechanisms fail identically because of §0: **ω lives in an ω‑dimensional space whose basis
is the hidden primes, and every factorisation‑oblivious operation only ever touches an `O(1)`‑ or
small‑prime‑dimensional slice of it.**

- **Character / Fourier methods** (Thm 1): reach `rank ≤ 1` of the `ω`‑dim 2‑torsion.
- **ω‑oracle under multiplication** (Thm 2): `poly`‑bounded queries reach only `poly`‑smooth
  divisibility; full reach costs an exponential budget. Ω is even blinder (2.2); count‑oracles ≡
  ω‑oracles (2.3); only *witnesses* factor.
- **Boolean–Walsh** (§3): the parity bit of ω carries no low‑degree/low‑depth signal at all.

**The method‑scoped conditional (the honest headline).**
> If `ω ∈ P` via a factorisation‑oblivious character computation, then — by Theorem 1 — that
> computation must exhibit `ω` independent cheap quadratic characters, i.e. name `ω` independent atoms
> `e_p`, i.e. **name the primes of `N`**. So *"ω ∈ P by character methods ⇒ FACTOR ∈ P."*
> Likewise *"ω ∈ P by a `poly`‑bounded multiplier‑oracle reduction"* collapses to trial division.

This does **not** settle the open arrow `ω ⇒ FACTOR` of known.md §8 (which remains open in general).
It converts the project's informal `[F]` verdicts into theorems *for the two dominant method families*
and tells the "in P" side where a win cannot come from: any poly‑time `ω` algorithm must be
**neither character‑based nor multiplier‑oracle‑based** — it has to engage the large‑prime structure
of `V(N)` by some mechanism none of the current ideas use. That is a concrete, falsifiable guard‑rail.

**Open sub‑questions this raises (ranked; #1 is the top‑priority hardness target):**
1. **Prove "bare ω‑oracle ⇏ FACTOR in the generic‑query model."** Make the §2 generic‑coprimality
   heuristic rigorous: show that any `poly`‑many `poly(log N)`‑size count queries derived from `N`
   (without an intervening factor‑finding gcd) are, w.h.p., jointly coprime to the large primes of `N`,
   so their answers are simulable without the factorisation. This would convert the scout's "open" into
   a real conditional barrier and is the direct analogue of Theorem 1 on the oracle side. Gap to close:
   queries depend on `N`, so the `1/p` divisibility bound must survive an adversarial schedule.
2. Is there a *non*‑multiplier ω‑oracle reduction that **beats** the §2 barrier (e.g. exploiting
   `ω(N+k)` correlations across many `k`, or `d(N)`'s divisor‑count structure)? A concrete such reduction
   would refute OQ1's premise; failure to find one is evidence for it.
3. Does `rank(H_N) ≤ 1` extend from quadratic to all cheap characters of prime order `ℓ`? The 2‑torsion
   is the `ω`‑dim one; higher `ℓ`‑torsion has dimension `#{p|N : ℓ | p−1}` < ω, a different (and possibly
   leakier for special `N`) target — the one crack in Theorem 1 worth probing.
4. Can the Walsh flatness of `ω mod 2` be upgraded from empirical to a `poly(log)`‑degree lower bound by
   piggy‑backing on Green/Bourgain for a *fixed* dyadic window (not just the asymptotic average)?

---

*Reproduce:* `python3 work/spectra.py 18` (parts A/B/C). Needs `sympy`. Runtime ≈ 1–2 min.
*Cross‑refs:* literature/known.md §§3,5,6,8; ideas/fourier.md #5,#6,#10,#13; ideas/algebraic.md A2,C2,C3,D1.
