# The class-group / genus-theory route for ω(N): a faithful avatar of the 2^ω wall

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The 2-rank identity is classical genus theory and stands. Its use as the "outside ℤ/N half of the rank pincer" is withdrawn with the rank-program claim (audit §3).

**Thread:** "Read omega from class group 2-ranks" (round 2).
**Prompt (coordinator).** Round 1's lesson: anything computed inside `ℤ/N`
sees ω only via CRT, so it is blind or it factors. Go *outside* `ℤ/N`. Genus
theory gives the 2-rank of `Cl(ℚ(√−N))` (equivalently of forms of discriminant
`−4N`) as `t−1`, with `t` = number of primes dividing the discriminant — a clean,
exact handle on ω. Can that 2-rank (or `v₂(h)`, or the number of genera) be
computed in `poly(log N)` **without** producing ambiguous forms (which factor `N`)?

**Verdict: PARTIAL — same wall, new avatar.** The imaginary quadratic class group
is a genuine escape from `ℤ/N`, and genus theory does pin ω exactly:

> **Theorem (verified, 0 mismatches on `N ∈ [2, 8000)`).**
> The 2-rank of the form class group of discriminant `−4N` is
> `r₂(N) = ω(N) − 1 + [N mod 8 ∈ {0,1,5}]`.
> Since `N mod 8` is free, **`r₂` and `ω(N)` are poly-time inter-reducible.**

But the class group turns out to be a *second instance of the exact same
count-vs-find gap* that `work/rank-descent.md` found inside `(ℤ/N)^×` — now with
the 2-torsion of `Cl(−4N)` in place of the 2-torsion of `(ℤ/N)^×`. All three ways
to realize the rank collapse the same way:

1. **Find a 2-torsion element (ambiguous form) ⟹ factor `N`** (Gauss; this *is*
   SQUFOF/CFRAC). Demonstrated below.
2. **Compute `h(−4N)` analytically ⟹ `O(|D|)=O(N)` work** (exponential in
   `log N`); a `poly(log N)` evaluation would break the subexponential
   class-group barrier that is itself entangled with factoring. *And* `v₂(h) ≠ r₂`
   (they differ by the 4-rank), so even exact `h` does **not** give ω.
3. **Read the rank from genus characters / the Rédei matrix ⟹ you must index the
   construction by the prime divisors `pᵢ`** — i.e. you must already have factored.

So this route does not reduce ω to anything easier, nor prove it factoring-hard;
it re-expresses ω as a class-group 2-rank and inherits the open
**counting-oracle vs factoring** separation (`triage.md §3.4`). Its lasting value
is (a) the exact equivalence above, (b) a clean statement of *why* the "go outside
`ℤ/N`" move doesn't by itself help, and (c) the observation that the **rank
program is now closed on both sides by complementary barriers**: over `ℤ/N` by the
uniform-or-split dichotomy (`work/frobenius.md`, Prop. 4 — any nullity invariant is
ω-blind or a factoring event), and *outside* `ℤ/N` by the Rédei rank being
**indexed by the primes** (you cannot construct it without factoring). The
class-group route supplies the second half of that pincer, and `frobenius.md`
anticipated it: an ω-tracking nullity "would have to live over a ring that does not
decompose along the primes of `N` ... and then how `N` enters its entries is the
lift question again" — the Rédei matrix is exactly such an object, and its entries
are exactly that per-prime lift data.

Reproduce everything here with `python3 work/classgroup.py`.

---

## 1. The hope, stated precisely

Let `H(−4N)` be Gauss's group of `SL₂(ℤ)`-classes of primitive positive-definite
binary quadratic forms `(a,b,c)` of discriminant `b²−4ac = −4N`. This is the class
group of the quadratic order `ℤ[√−N]`; for squarefree `N ≡ 1,2 (mod 4)` it is the
ideal class group of `ℚ(√−N)`. It is an honest object **outside `ℤ/N`**: its
elements are lattices/forms, not residues.

**Genus theory (Gauss).** The principal genus is `H²`, and
`H/H² ≅ (ℤ/2)^{t−1}`, where `t` is the number of *prime discriminants* dividing
`−4N`. The number of **genera** is `2^{t−1} = |H[2]|`, the order of the
2-torsion. Because `t` counts the primes dividing the discriminant, `t−1` is — up
to a `2`-adic correction — exactly `ω(N)`. If we could compute that rank in
`poly(log N)`, we would have ω.

The appeal over the `(ℤ/N)^×` story (`rank-descent.md`) is real: there, the only
`poly(log N)`-computable quadratic functional is the Jacobi symbol — the all-ones
vector — so the observable rank is pinned at `1`. The class group has *more*
structure (an `L`-function, a composition law, ambiguous forms, Rédei theory), so
a priori it might expose the rank where `(ℤ/N)^×` cannot. The rest of this note
checks whether it does. It does not — but the reasons are specific and worth
recording.

## 2. The exact 2-rank law (experiment A)

Enumerating reduced ambiguous forms (`b=0`, `a=b`, or `a=c` — the 2-torsion) and
taking `log₂` of the count:

```
r₂(N) := 2-rank of H(−4N) = ω(N) − 1 + [N mod 8 ∈ {0,1,5}]     (0 mismatches, N∈[2,8000))
```

The bracket is the classical 2-adic genus correction (whether the prime `2`
contributes a prime discriminant to `−4N`). Two consequences:

- **`r₂` reads ω, not Ω.** It counts *distinct* primes; `r₂(9)=r₂(25)=1` like a
  single prime, because `H(−4N)` sees the conductor, not the multiplicity. Good:
  ω is the project's target.
- **Inter-reducibility.** `ω(N) = r₂(N) + 1 − [N mod 8 ∈ {0,1,5}]`. So "compute
  the class-group 2-rank" and "compute ω" are the *same problem* in `poly(log N)`.
  The class group has not made ω easier or harder — only restated it.

This already tells us the class-group route cannot *prove* ω is factoring-hard
(the rank is just ω) and cannot *trivially* make it easy (computing the rank is
just ω). Everything now hinges on whether the rank is computable.

## 3. Why the rank is not cheaply computable — three realizations, three collapses

### 3.1 Ambiguous forms are factorizations (experiment B) — finding a generator factors `N`

Each nontrivial 2-torsion class contains an ambiguous form, and an ambiguous form
of discriminant `−4N` encodes a splitting of `N` (for `b=0`: `N = a·c`; generally
`gcd(a, N)` is a nontrivial divisor). Empirically the ambiguous forms hand you the
**entire prime set**:

```
N=  105:  8 ambiguous forms -> divisors {3,5,7}        (= full factorization)
N= 1155:  8 ambiguous forms -> divisors {3,5,7,11,...}
N= 2310: 16 ambiguous forms -> divisors {2,3,5,7,11,...}
```

This is not a coincidence; it is Gauss's ambiguous-form ⇄ factorization
correspondence, and it is the engine of real factoring algorithms — Shanks's
**SQUFOF** and the **CFRAC** method hunt for exactly these ambiguous forms/cycles.
So the *elements* of `H[2]` are precisely what a factorizer wants:

> **Finding any nontrivial element of `H[2]` ⟹ factoring `N`.**

This is the class-group twin of the classical fact that a square root of `1` other
than `±1` factors `N`. The 2-torsion of `H(−4N)` plays the role of the 2-torsion
of `(ℤ/N)^×`; the ambiguous forms play the role of the nontrivial square roots of
unity.

### 3.2 The analytic route: `O(N)` cost, and `v₂(h) ≠ r₂` anyway (experiments C, D)

> **Note 2026-11-30** ([`ideas/rerun-fourier.md`](../ideas/rerun-fourier.md) F4; [`ideas/rerun-merged.md`](../ideas/rerun-merged.md) §3.2). "v₂(h) ≠ r₂" holds for one discriminant, but a family of multipliers recovers ω: ω(N) = 1 + min_m [v₂(h(−Nm)) − ω(m)] held in 150/150 tests with ω = 2 and 145/148 with ω = 3 (empirical). This is moot for algorithms, since exact h factors N, but it moves the open question to h modulo a small power of 2.

The class group *does* have a tool `(ℤ/N)^×` lacks — the analytic class number
formula `h(D) = (w√|D| / 2π)·L(1,χ_D)`, with a finite closed form
`h = (w/2|D|)·|Σ_{a<|D|} (D|a)·a|`. The Kronecker symbol `(D|a)` is `poly(log N)`
per term (reciprocity, no factoring). But:

- **Cost.** The sum has `|D|−1 = 4N−1` terms (experiment D confirms it reproduces
  `h` exactly for fundamental `−4N`). That is `Θ(N)` — exponential in `log N`.
  Smoothed/functional-equation evaluation of `L(1,χ)` still costs `N^{1/2}` or
  `N^{1/4}`, not `poly(log N)`. A genuine `poly(log N)` class-number algorithm
  would smash the Hafner–McCurley `L[1/2]` subexponential barrier and, through the
  same relation lattices, would essentially factor.

- **Even free, it's the wrong 2-adic quantity.** The valuation `v₂(h)` is **not**
  the 2-rank; the general identity is `v₂(h) = r₂ + r₄ + r₈ + …` (ranks of
  `H[2], H[4]/H[2], …`). When a 4-rank is present they diverge — observed:

  ```
       N   ω    h  v₂(h)  2-rank r₂   4-rank
    2310   5   32    5        4          1
   15015   5   96    5        4          1
    5460   5   32    5        4          1
  ```

  So `ω = r₂ ≠ v₂(h)` exactly when the class group has higher 2-power structure.
  You cannot back out ω from `h`'s 2-adic valuation; you need the **rank**, which
  the magnitude of `h` (all the analytic formula ever gives) does not determine.
  This is the class-group echo of the recurring theme: *magnitudes collapse,
  ranks are what carry ω* (`reciprocity.md`, `rank-descent.md`).

### 3.3 The genus-character / Rédei route: a reciprocity-governed rank — indexed by the primes

The cleanest "read the rank directly" idea is the genus characters. The map
`H(−4N) → {±1}^{t−1}` assigning each form its genus has kernel `H²`, so its image
dimension *is* `r₂`. But each genus character `χ_{D₁,D₂}` is attached to a
**factorization** `−4N = D₁·D₂` into two discriminants, and evaluates via Kronecker
symbols `(D₁|·)`. To write down even one nontrivial genus character you must split
the discriminant — i.e. factor. The assignment-of-characters that would reveal the
rank requires the Legendre symbols `(a|pᵢ)` at the *individual* primes — the
quadratic-residuosity bits that `rank-descent.md §1` already identified as the
`poly`-uncomputable coordinates.

The same obstruction reappears one level up, at the **4-rank** (Rédei–Reichardt).
The 4-rank equals `(t−1) − rank_{𝔽₂}(R)`, where the **Rédei matrix** `R` has
entries the Legendre symbols `(pᵢ | pⱼ)`. This is tantalizing for the project: it
is a **rank invariant governed by reciprocity** — exactly the shape
`triage.md §3.1` flagged as the one place novelty could live. Experiment (C's last
column) confirms `R`'s corank tracks the real 4-rank (`2310, 15015, 5460, 7735`
all show 4-rank `1`; the lone off-case `N=5005` is the 2-adic row of `−4N` that the
odd-only model omits). **But `R` is indexed by the `ω` prime divisors.** You cannot
build a single row of it without naming a prime of `N`.

> **The contrast with Frobenius — and why both are now closed.** Both `R` (Rédei)
> and `Frob−I` on `(ℤ/N)[X]/(Xʳ−1)` (`work/frobenius.md`) are `𝔽₂`/ring **rank**
> invariants whose corank encodes factor-count data. They die for *complementary*
> reasons:
> - `Frob−I` is `r × r`, indexed by the **exponents `mod r`**, and buildable from
>   `N` with no prime named — so it *passes* the constructibility test. But it
>   lives **over `ℤ/N`**, and `frobenius.md`'s **uniform-or-split dichotomy**
>   (Prop. 4) then kills it: any nullity invariant over `ℤ/N` is either identical
>   modulo every prime of `N` (ω-blind) or its very computation hits a zero-divisor
>   and outputs a factor. The "division-free rank over `ℤ/N`" escape that
>   `rank-descent.md §3` left open is thereby **resolved negatively**.
> - `R` is `ω × ω`, lives over `𝔽₂` (a ring that does *not* decompose along the
>   primes of `N`, so Prop. 4 does not apply to it) — but it is indexed by the
>   **primes** `p₁,…,p_ω`, so you cannot write a single row without factoring.
>
> This is the exact fork `frobenius.md` predicted: *"an operator whose nullity is a
> function of ω would have to live over a ring that does not decompose along the
> primes of `N` ... and then how `N` enters its entries is the lift question
> again."* The Rédei matrix is precisely that operator, and "how `N` enters its
> entries" is the Legendre symbols `(pᵢ|pⱼ)` — the per-prime lift data. So the two
> barriers close the rank program as a pincer: **over `ℤ/N`, uniform-or-split;
> outside `ℤ/N`, prime-indexing.** No rank door is left open.

## 4. The unifying picture

| | `(ℤ/N)^×` route | `H(−4N)` class-group route |
|---|---|---|
| ambient object outside anything cheaper | the unit group mod `N` | binary quadratic forms / ideal lattices |
| exp-large group we **can compute in** | multiply mod `N` | compose+reduce forms (`poly(log N)` each) |
| 2-torsion size | `2^{ω}` (`#√1`) | `2^{r₂}`, `r₂ = ω−1+[N mod 8∈{0,1,5}]` |
| a 2-torsion **element** gives | a factor (`√1 ≠ ±1`) | a factor (ambiguous form = SQUFOF/CFRAC) |
| the **count** gives | ω | ω |
| cheap observable projection of the rank | `1` (Jacobi, all-ones) | `1` (only the full genus map is global; individual genus chars need primes) |
| cost to get the count honestly | find `√1` = factor | enumerate/`h` = `≥N^{1/4}`, or ambiguous form = factor |

Both are the **same phenomenon**: a group we can compute *in* but not *enumerate*,
whose 2-torsion simultaneously (i) has size `2^{≈ω}` and (ii) consists of
factorizations. Counting it = ω; exhibiting one element = factoring. "Go outside
`ℤ/N`" relocates the wall faithfully; it does not breach it.

This is precisely the open **counting-oracle vs factoring** gap (`triage.md §3.4`,
`known.md §3.3`): a *bare count* `2^{r₂}` names no factor and is
information-theoretically far weaker than the ambiguous forms themselves. Nothing
here closes that gap in either direction — but the class group gives it a second,
independent concrete realization, which strengthens the case that the gap is
structural rather than an artifact of the `(ℤ/N)^×` picture.

## 5. What would actually have to happen for this route to win

A `poly(log N)` ω-algorithm via this route would require **computing `r₂ = dim_{𝔽₂} H[2]` without producing an element of `H[2]`** — a pure "count the 2-torsion of a computable, exponentially-large abelian group, given only black-box composition, no group order" procedure. Concretely, one of:

1. a `poly(log N)` evaluation of `h(−4N)` **and** its full 2-adic structure
   (`r₂`, not just `v₂`) — which subsumes beating the subexponential class-number
   barrier; or
2. a rank/corank invariant that is `poly(log N)`-**constructible from `N`** *and*
   escapes the uniform-or-split dichotomy — but §3.3 shows the only two shapes on
   offer each fail one of these: the Rédei matrix is constructible-blocked
   (indexed by primes), and any `ℤ/N` rank (Frobenius) is dichotomy-blocked
   (`frobenius.md` Prop. 4). The rank door is **closed**, not open; or
3. a direct resolution of the counting-oracle separation showing a bare
   `r₂`-count is extractable below factoring.

None is known; (1) and (3) are open project-wide. (2), which `rank-descent.md`
had left as the live Frobenius question, is now **settled negatively** by
`work/frobenius.md`. The class-group route's honest contribution is to **close its
own door cleanly** (the 2-rank = ω identity plus the three collapses) and to supply
the *outside-`ℤ/N`* half of the rank-program pincer, confirming that no rank
invariant — on either side of `ℤ/N` — reads ω without factoring. The only
project-wide doors still ajar are the analytic/subexponential one (1) and the
counting-oracle separation (3), neither specific to this route.

## 6. Prior art

- **Gauss**, *Disquisitiones Arithmeticae* (1801) — genus theory, ambiguous forms,
  the number of genera `2^{t−1}`, ambiguous ⇄ factorization.
- **Shanks** (1971) — class number ⟹ factoring; infrastructure, baby-step/giant-step
  for `h`; **SQUFOF** (ambiguous forms of `√N`). (Already in `known.md §3.2`.)
- **Rédei–Reichardt** (1934) — the 4-rank via the `𝔽₂`-rank of the Legendre-symbol
  matrix; **8-rank** refinements (Rédei). The reciprocity-governed rank invariant.
- **Hafner–McCurley** (1989) — subexponential `L[1/2]` class-group computation under
  GRH; **Buchmann** — regulator/class group same order; **Schoof**, *Quadratic
  fields and factorization* (1982) — class groups and factoring in practice;
  **Lagarias** — worst-case hardness of class-group problems.
- **Cohen–Lenstra** (1984) — heuristics: the *odd* part of `H` is random, but the
  2-part is governed *deterministically* by genus theory (`t`) — i.e. the 2-rank is
  exactly ω-information, nothing averaged away. Confirms §2.
- **McCurley**; **Adleman–McCurley**, *Open Problems in Number Theoretic Complexity
  II* (1994) — places "compute `h`", "class-group structure" among the recognized
  open problems tied to factoring.

## 7. Verdict

**PARTIAL / known-barrier, new avatar.** The class-group 2-rank equals ω exactly
(§2, experiment A) and is a true object outside `ℤ/N`, but it reproduces the 2^ω
count-vs-find wall rather than escaping it: its 2-torsion elements are
factorizations (§3.1), its class number is exponential to compute and 2-adically
the wrong invariant anyway (§3.2), and its direct rank readouts (genus characters,
Rédei) are indexed by the primes (§3.3). The one thing it adds to the project is to
**close the rank program as a pincer**: over `ℤ/N`, Frobenius-type nullities die by
`work/frobenius.md`'s uniform-or-split dichotomy (Prop. 4); *outside* `ℤ/N`, the
Rédei-type rank dies by being indexed by the primes. These are complementary — the
only way to dodge Prop. 4 is to leave `ℤ/N`, and leaving `ℤ/N` lands you on an
operator whose entries are the per-prime lift data — so together they leave **no
rank door open**. For the novelty map: route = **the 2^ω count-oracle wall
(`triage.md §3.4`)**, not an opening; file alongside `rank-descent.md` and
`frobenius.md` as the class-group-side closure of the rank program. The doors still
ajar project-wide (poly-log class number / subexponential barrier; the
counting-oracle separation) are not specific to this route.

---

*Reproduce:* `python3 work/classgroup.py` (ground-truth `factor()` used only to
label ω and to build the hidden Rédei matrix; never inside a class-group
observable).
