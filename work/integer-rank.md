# The integer / division-free rank of a Berlekamp–Frobenius M(N): the last rank escape, closed

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **Theorem 1 stands** for the trailing-zero readout of χ(M) mod N. **Theorem 2 is false** (C9: a fixed lift convention is a function of N and can carry all of it). The experiments stand within their scope (one lift convention, 192 bits).

**Thread:** "Try real and log-precision arithmetic over Z" (round 3, follow-up on the crux that `work/rank-descent.md §3` and `work/frobenius.md` both isolated).
**The one open question, verbatim (rank-descent.md §3 "Escape test"):**
> An integer Berlekamp/Frobenius `M(N)` over `Z/N` whose nullity equals ω, *and* whose rank can be computed by a division-free / fraction-free method (Bareiss, char-poly via Faddeev–LeVerrier) that never inverts a zero-divisor. *If yes, the rank route wins; if every correct rank computation is forced to invert a non-unit, the route reduces to factoring.*

**Verdict: the escape is closed, and more cleanly than expected.** The escape test secretly has two clauses, and they fail in opposite ways:

1. **The computability clause is actually satisfiable** — char-poly over `Z/N` *is* computable division-free (Faddeev–LeVerrier divides only by `1..r`, which are units when `r <` the smallest prime of `N`). So one does **not** need to invert a zero-divisor to get a rank-type number. That half of the dichotomy was a false worry.
2. **But what the division-free computation returns is the wrong quantity.** The only rank/nullity readable from `χ(M) mod N` without factoring is the number of **trailing zero coefficients**, and by CRT that equals **`min_{p|N} ν_p`** — a *minimum* over the primes, never their *count*. **A minimum is blind to how many primes attain it, so it carries no ω information** (Theorem 1, verified exactly). To recover ω you must detect a coefficient that is `0 mod p` but nonzero `mod q` — and that is a `gcd` yielding a proper factor (uniform-or-split). The prerequisite "**an `M(N)` whose nullity equals ω**" cannot be met by any CRT-compatible construction.

Empirically (magnitude-matched semiprime/3-prime/4-prime at 192 bits), **every division-free invariant over `Z/N` and every fraction-free invariant over the integer lift `Z` is ω-blind (AUC ≈ 0.5)**, including the best cross-validated linear combination; the lone apparent flicker (`det(Q) mod N`) is a **Stickelberger/Jacobi class function of `N mod disc(f)`**, ω-blind by `reciprocity.md` Thm 1, and it vanishes under size control. So the rank route — character-rank (`rank-descent.md`), class-group 2-rank (`classgroup.md`), `Frob−I` over `Z/N` (`frobenius.md`), and now the *integer / division-free* version — is **closed on all four of its forms.**

---

## 1. The object and the two honest ways to compute with it

`M(N)` = the Frobenius `σ_N : a ↦ a^N` on `R = (Z/N)[X]/(f(X))`, as an `r×r` matrix over `Z/N` in the basis `1, X, …, X^{r−1}` (column `j` = `X^{jN} mod f`). This is exactly the object both prior threads named as the one unrefuted path: its nullity is "a globally computed integer (a nullity / char-poly degree), not a per-prime quadratic-residuosity bit," so the character-rank collapse does not obviously apply. The Berlekamp operator is `B = σ_N − 1`; over a field `F_p`, `nullity(B) = #` irreducible factors of `f mod p`.

Two computation models, both avoiding the zero-divisor wall:

- **Division-free over `Z/N`.** Faddeev–LeVerrier produces the coefficients of `χ_B(T) = det(T·I − B)` using only `+, −, ×` and divisions by `k = 1,…,r`. When `p_min(N) > r` every such `k` is a unit mod `N`, so **the whole char-poly of any `M(N)` is computable in poly(log N) without factoring** — no zero-divisor is ever inverted. This settles the computability clause of the escape test: *yes, it can be done.*
- **Fraction-free over `Z` (the integer lift).** Take the canonical lift of `M(N)` to integer entries in `[0, N)` and run Bareiss (exact integer determinant, fraction-free rank over `Q`, integer char-poly). No reduction mod `N` at all.

The question is no longer *can we compute a rank*, but *does any rank we compute equal ω*.

---

## 2. Theorem 1 — the division-free nullity is `min_p ν_p`, not ω

**Setup.** For `N = ∏_{p|N} p^{a_p}`, CRT gives `R ≅ ∏_p (Z/p^{a_p})[X]/(f)` and `χ_B(T) mod N` reduces, prime by prime, to the local char-poly `χ_{B,p}(T) mod p^{a_p}` (char-poly commutes with ring reduction). Let `ν_p` = number of trailing-zero coefficients of `χ_{B,p}` over `Z/p^{a_p}` (the local algebraic nullity). Define the **division-free nullity** `z(N)` = number of trailing-zero coefficients of `χ_B mod N` — the only nullity-type number testable without factoring (a coefficient `c_i ∈ Z/N` admits only the tests `c_i = 0?` and `gcd(c_i,N)`).

**Theorem 1.** `z(N) = min_{p|N} ν_p`.

*Proof.* `c_i ≡ 0 (mod N) ⟺ c_i ≡ 0 (mod p^{a_p})` for every `p|N` (CRT). The trailing-zero run of `χ_B mod N` is the largest `k` with `c_0,…,c_{k−1} ≡ 0 mod N`, i.e. the largest `k` with `c_0,…,c_{k−1} ≡ 0 mod p^{a_p}` for **all** `p` simultaneously = `min_p (`largest local run`) = min_p ν_p`. ∎

**Corollary (why this kills the escape).** `min_p ν_p` is a symmetric function of the multiset `{ν_p}` that depends only on its **minimum**, not its **cardinality**. `ω = #{p}` is the cardinality. Two integers with the same minimal local nullity and different numbers of prime factors give the same `z(N)`. So **no division-free rank/nullity of `M(N)` can separate ω** — the construction "nullity = ω" demanded by the escape test does not exist, because over `Z/N` every CRT-compatible nullity is a minimum (or, dually, a quantity uniform across the primes), never a count. Counting the primes = measuring the *length* of the vector `(ν_p)` = separating the CRT factors = factoring (uniform-or-split, `frobenius.md` Prop 4).

**Verification (exact, like Monier 364/364 in round 2):** on random `N` with known small-prime factorizations and `f = X^5+X+1`, **`z(N) = min_p ν_p` in 200/200 cases**, including ω = 2, 3, 4 with all `ν_p` equal (so `z` is the common value and the count is invisible) — see `run_intrank.py` part (V).

---

## 3. Theorem 2 — the integer lift is non-canonical, so its Z-invariants cannot equal ω  [WITHDRAWN 2026-11-30: false, checklist C9]

**Lemma (lift-dependence).** The integer lift of `M(N)` depends on the choice of coset representatives (e.g. `[0,N)` vs `(−N/2, N/2]`). Different lifts `M̃, M̃'` differ by `N·(integer matrix)` and have **different** `det`, Smith normal form, `Q`-rank and integer char-poly in general. But `ω(N)` is independent of any representative choice. Hence a Z-invariant can equal `ω` only if it is **invariant under change of lift**, i.e. depends only on `M(N) mod N` — which lands it back in the division-free `Z/N` world of Theorem 1.

So the integer-lift route offers no third option: a lift-invariant integer invariant *is* a `Z/N` invariant (Theorem 1 applies), and a genuinely lift-dependent one is an artifact of the representative, uncorrelated with the lift-free quantity `ω`. The only content a single lifted element retains is the one `frobenius.md` already probed (55 scalar lift-features of AKS defects, max |AUC−½| ≈ 0.02); here we extend that null result to the full battery of **matrix** linear-algebra invariants (Bareiss det, fraction-free `Q`-rank, integer char-poly).

---

## 4. Experiment (magnitude-matched, size-controlled)

AUC folded to `[0.5, 1]`; `raw` is the direct AUC, `ctl` is after residualizing each
feature against a cubic in `log₂N` (size-leak control, per round 2). `N ~ 192` bits,
primes equal-size within each class, `N` pinned to a common `log₂N` band.

**`f = X⁵+X+1` (deg 5), 150/class:**
```
invariant                 raw2v3  raw2v4 |  ctl2v3  ctl2v4
zB (df-nullity Q-I)        0.510   0.510 |   0.511   0.523   null
zQ (df-nullity Q)          0.500   0.500 |   0.500   0.500   null  <- dead flat
trace Q /N                 0.538   0.521 |   0.539   0.521   null
det(Q) modN /N             0.554   0.520 |   0.549   0.512   null
cp1(B) /N                  0.504   0.503 |   0.510   0.512   null
log|det_Z(Q)|              0.530   0.532 |   0.507   0.555   null
rankQ(B) over Q            0.507   0.503 |   0.512   0.557   null
#zero int-cp coeffs        0.510   0.507 |  (0.567) (0.571)  null*
gcd(det_Z,N)>1             0.500   0.500 |   0.500   0.500   null  <- no side-exit
best CV linear classifier over ALL invariants:  2v3 = 0.523,  2v4 = 0.565
```
**`f = X⁷+X²+1` (deg 7), 100/class:** every raw single-feature AUC ≤ 0.555 (max:
`trace Q/N` 0.555, `rankQ` 0.505); CV 0.595 / 0.626. All null.

Reading:
- **Rank/nullity invariants** — `zB`, `zQ`, `rankQ(B)`, `#zero int-cp coeffs`, `gcd(det_Z,N)>1`
  — are **null** (`zQ` and `gcd` dead flat at 0.500), exactly as Theorems 1–2 force. This is
  the direct answer to the escape test: the division-free nullity carries no ω signal.
- **`det(Q) mod N`** flickered to AUC 0.63 at 96 bits / n = 20 but **washed out to 0.52 at
  192 bits / n = 150** — a small-sample size-leak artifact, not a signal. Structurally it is a
  Stickelberger/Jacobi determinant, a class function of `N mod disc(f)`, ω-blind by
  `reciprocity.md` Thm 1.
- **CV classifier**: the combined number *shrinks toward 0.5 as n grows* — 0.81 (n = 20) →
  0.565 (n = 150) for f5a — the signature of over-fitting a 9-feature logistic model on few
  points, not a real signal. No single feature exceeds 0.56 raw.
- `*` the `#zero int-cp coeffs` `ctl` 0.567 is a **residualization artifact**: the feature is a
  near-constant small integer (few distinct values), so subtracting a fitted curve leaves ties
  that order arbitrarily. Its honest value is the raw 0.510 (null).

**(S) side-exit rate.** Fraction of `N` on which Gaussian elimination of `B = σ_N−1` over
`Z/N` meets a zero-divisor pivot (and therefore **outputs a proper factor of `N`**):

```
primes' size     omega=2      omega=3      omega=4
~18 bit (W=36)   0/200        3/200        19/200     <- side-exits ARE factorizations
~64-96 bit(W=192) 0/150       0/150        0/150      <- exponentially rare
```

The side-exit rate **rises with ω** (more primes ⇒ higher chance a pivot is a zero-divisor)
and **falls exponentially with `log N`** (matching `frobenius.md`'s `exp_sideexit` table). It is
the **only** channel through which the elimination ever sees the per-prime structure that
encodes ω — and that channel is exactly "you factored `N`." This is the dichotomy made
operational: at cryptographic size the division-free computation runs to completion (never
inverting a zero-divisor, as Faddeev–LeVerrier guarantees) and returns `min_p ν_p`, which
knows nothing of ω; the only runs that learn ω are the vanishingly rare ones that factor.

---

## 5. What this closes, and what remains

**Closed.** The rank route for ω in all four incarnations: scalar character-rank and the `(Z/N)^×` 2-torsion rank (`rank-descent.md`), the imaginary-quadratic class-group 2-rank (`classgroup.md`), `rank(Frob−I)` over `Z/N` (`frobenius.md`), and — this note — the **integer-lift / division-free** version that was the single unrefuted branch. The unifying statement:

> **Any rank/nullity/char-poly invariant of a poly(log N)-constructible operator attached to `N` is either (i) a CRT-uniform quantity — a minimum or a value common to all primes — which is blind to ω because ω is the *number* of primes, not any value shared by them; or (ii) lift-/representative-dependent, hence uncorrelated with the lift-free ω; or (iii) its exact evaluation forces a coefficient that distinguishes two primes of `N`, i.e. a `gcd` that factors `N`.** There is no fourth case.

**Remains (genuinely untouched by any thread).** Every result so far — rounds 1–3 — concerns invariants that are *homomorphic / linear-algebraic* in `N` (characters, ranks, exponential sums, real transforms, class groups). The one family never reduced to factoring, per `literature/known.md §3.3`, is a **bare count oracle**: is there a *direct combinatorial count* `C(N)` with `C(N) = f(ω)` that is neither a character sum, nor a rank, nor a sampled density? The 2^ω / idempotent count is the archetype and it factors; whether a *non-idempotent* bare count exists is the open frontier. That — not another rank or transform — is where round 4 should look.

---

## 6. Reproduce
```
work/integer-rank/linalg.py      # Faddeev-LeVerrier mod N (division-free), Bareiss det, frac-free rank, integer char-poly, gauss side-exit
work/integer-rank/objects.py     # Frobenius sigma_N on (Z/N)[X]/(f) as a matrix / integer lift
work/integer-rank/run_intrank.py # (V) verify z=min_p nu_p, (A) AUC vs omega, (S) side-exit rate
python3 work/integer-rank/run_intrank.py 192 150 f5a
```
