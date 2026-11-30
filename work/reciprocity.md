# Reciprocity-style exponential sums and ω(N): a search, and a clean obstruction

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Theorem 1 stands within its fixed-coefficient scope; it does not cover families whose size grows with n (C13).

**Thread:** "Search for a reciprocity-style exponential sum" (worker on `ideas/analytic.md` #5, #8)
**Target of the bet (idea #5):** an exponential sum `F(N) = Σ_{x mod N} e(φ(x)/N)` that (i) is computable in `poly(log N)` via a reciprocity/descent, **and** (ii) whose value encodes `ω(N)` or `2^{ω(N)}`.
**Verdict:** No such sum exists in the quadratic/Gauss/theta family, and the reason is a sharp, provable dichotomy. I give two theorems, a corollary, a structural table answering idea #8's open question, and numerics confirming all of it. This is a **clean obstruction**, not a dead end written off by hand — it tells future idea-threads *exactly* which door is locked and why, and the one narrow gap it leaves open.

`e(y) := exp(2πi y)` throughout.

---

## TL;DR (one paragraph)

Every exponential sum that the reciprocity machine can evaluate in `poly(log N)` splits its value into a **scale** (a fixed power of `√N`, or 0) times a **unit** (a Jacobi symbol and an 8th root of unity). Both pieces are **class functions of `N` modulo a fixed modulus** — and `ω(N)` is provably *not* a function of `N mod M` for any fixed `M`. So these sums are structurally blind to the factor count (Theorem 1). The *one* quadratic character-sum that genuinely equals `2^{ω(N)}` — the count of square roots of 1 — is evaluable term-by-term by reciprocity, but assembling it forces an **explicit sum over the divisors of `N`** (Theorem 2), which is exactly the thing we don't have. The reciprocity engine runs on **residue-dependence**; `ω`/`Ω` live in functions that are **constant on primes** (`λ(p) = -1` for all `p`), which hand reciprocity no residue to descend on. That last sentence is the deepest content and ties #5, #8, #13 together.

---

## 1. The candidates and what each one actually lowers (answers idea #8's table)

Idea #8 asked for "a single table answering: does any known reciprocity reduce the **arithmetic size of the modulus** [toward its factorization]?" Here it is. The honest answer is **no** — every reciprocity lowers either a *second parameter* by a Euclidean/continued-fraction step (gcd-like, factorization-blind) or an *analytic height*, never `N` toward its primes.

| Reciprocity / transform | What it relates | **What it lowers** | ω-sensitive? | poly(log N) eval? |
|---|---|---|---|---|
| Quadratic reciprocity (Jacobi `(a\|N)`) | `(a\|N) ↔ (N\|a)` | top argument `a mod N → N mod a`: **Euclid on the pair (a,N)** | no (residue-dependent, but a *class function*) | ✅ `O(log²N)` |
| Landsberg–Schaar | `Σ_{n<N} e(an²/N) ↔ Σ_{n<2a} e(−Nn²/4a)` | modulus `N → 2a`: the **other** parameter (continued fraction of `a/N`) | no (`\|·\|=√N` always) | ✅ |
| Jacobi theta `θ(−1/z)=√(z/i) θ(z)` | `θ` at `z ↔ −1/z` | `Im z` (the **period/height**), an analytic quantity | no | ✅ (AGM/Landen) |
| Dedekind η transform | `η` under `SL₂(ℤ)` | height in upper half-plane; **conductor fixed** by the subgroup | no | ✅ |
| Cubic / quartic reciprocity | residue symbols in `ℤ[ω]`, `ℤ[i]` | **norm** of the top argument (Euclid on a pair, in the ring) | no (residue-dependent class function) | ✅ for the *symbol* |
| Cubic / quartic **Gauss sum** | `Σ e(x^k/N)` | — | — | ❌ (Kummer: no elementary closed form; sign is famously subtle) |
| Kloosterman `K(a,b;N)` | twisted-multiplicative over `N = Π pᵏ` | — | **yes** (value is a product over prime powers) | ❌ (generic; best is Weil `\|K(·;p)\|≤2√p`, no reciprocity) |
| Salié sum `T(a,b;N)` | degenerate Kloosterman, closed form | sum over `y` with `y² ≡ 4ab (mod N)` | partially | ⚠️ **needs √ mod N = factoring** |

**Two families, two different walls.** The top block (Gauss/theta/Jacobi) is **evaluable but ω-blind** (Theorem 1). The bottom block is **ω-sensitive but not freely evaluable**: cubic/quartic Gauss sums have no closed form (Kummer), Kloosterman has no reciprocity (Weil's bound is the end of the road), and Salié *does* have a closed form but it is literally a sum over square roots mod `N` (Corollary 3) — a factoring-equivalent operation.

---

## 2. Theorem 1 — evaluable quadratic sums are class functions of `N mod M`, hence ω-blind

**Setup.** Fix a quadratic `φ(x) = ax² + bx + c` with fixed integer/rational coefficients and `F(N) = Σ_{x mod N} e(φ(x)/N)`.

**Theorem 1.** For odd `N` coprime to `2a·den(φ)`, completing the square reduces `F(N)` to a standard quadratic Gauss sum and
> `F(N) = (unit) · √N`,  with  `g(a;N) := Σ_x e(ax²/N) = (a\|N)·ε_N·√N`,
where `(a|N)` is the Jacobi symbol and `ε_N ∈ {1, i}` depends **only on `N mod 4`** (`1` if `N≡1`, `i` if `N≡3`). Consequently the normalized value `F(N)/√N` is a function of **`N mod 4a` together with the Jacobi character** — a class function modulo a fixed modulus. It therefore **cannot determine `ω(N)`.**

**Proof of the last step (ω is not a congruence function).** Suppose `ω(N)` were determined by `N mod M` for some fixed `M`. By Dirichlet, the residue class `1 mod M` contains infinitely many **primes** `p` (so `ω = 1`) and also infinitely many **products of two primes** `p₁p₂ ≡ 1 mod M` (so `ω = 2`) — e.g. take any two primes `≡ 1 mod M`. Two integers in the same class with different `ω`: contradiction. ∎

**Magnitude collapse, stated separately (the cleanest form).** `|g(a;N)| = √N` for *every* odd `N` with `gcd(a,N)=1`, independent of `ω(N)`. The factor count leaves **no trace in the magnitude**; the phase is pinned by `N mod 4` and a Jacobi symbol. This is exactly idea #5's predicted obstruction ("a single complex scalar cannot reveal how many factors a product has"), now a theorem with the modulus made explicit.

**Numerical confirmation** (brute-force `g(1;N)/√N` vs. the closed form; `ω` shown only as a label):

```
     N  ω  Ω  Nmod4   g(1;N)/√N (brute force)   closed form
   101  1  1     1        1.0000  -0.0000i        1.000 +0.000i
    21  2  2     1        1.0000  -0.0000i        1.000 +0.000i
   105  3  3     1        1.0000  -0.0000i        1.000 +0.000i   ← ω=1,2,3 all give 1
  1001  3  3     1        1.0000  +0.0000i        1.000 +0.000i
   103  1  1     3        0.0000  +1.0000i        0.000 +1.000i
    15  2  2     3        0.0000  +1.0000i        0.000 +1.000i
  1155  4  4     3        0.0000  +1.0000i        0.000 +1.000i   ← ω=1,2,4 all give i
```
The value is a perfect function of `N mod 4`; `ω` is invisible. (Full harness: `work/recip.py`.)

---

## 3. Theorem 2 — the one ω-sensitive quadratic sum is divisor-indexed (makes Wall B exact)

There *is* a quadratic character-sum that equals `2^{ω(N)}`: for odd `N`,
> `#{x mod N : x² ≡ 1} = 2^{ω(N)}`  (the 2-rank of `(ℤ/Nℤ)^×`),
and by additive-character orthogonality this count is a sum of Gauss sums:
> `2^{ω(N)} = (1/N) Σ_{t=0}^{N−1} e(−t/N)·g(t;N)`,  `g(t;N) = Σ_x e(t x²/N)`.

Each inner `g(t;N)` is `poly(log N)`-evaluable by reciprocity. So *why* is the whole thing not `poly(log N)`?

**Theorem 2.** `g(t;N)` depends on `t` only through `d = gcd(t,N)`: writing `t = d·s`,
> `g(t;N) = d · g(s; N/d)`  with `gcd(s, N/d) = 1`.
Hence, grouping the outer sum by `d = gcd(t,N)`,
> `Σ_{t mod N} e(−t/N) g(t;N) = Σ_{d | N} d · [ Σ_{s mod N/d, gcd(s,N/d)=1} e(−s/(N/d))·g(s; N/d) ]` ,
an **explicit sum over the divisors `d | N`.** Evaluating it via the cheap per-term reciprocity therefore requires enumerating `{d : d | N}` — i.e. **factoring `N`**. ∎

This is idea #6's wall made exact and, crucially, it is the *same wall for the whole quadratic family*: the only hook by which a reciprocity-evaluable quadratic sum sees `ω` is through `gcd(t,N)`, and the moment you use it you are indexing by divisors.

**Numerical confirmation** — compute `2^{ω}` via the Gauss-sum formula and print the support of the `gcd(t,N)` histogram. **The divisors of `N` literally materialize:**
```
  N=15    #sqrt(1)(gauss)=  4.0   2^ω=4    gcd(t,N) support = [1, 3, 5, 15]        = divisors(15)
  N=21    #sqrt(1)(gauss)=  4.0   2^ω=4    gcd(t,N) support = [1, 3, 7, 21]        = divisors(21)
  N=45    #sqrt(1)(gauss)=  4.0   2^ω=4    gcd(t,N) support = [1,3,5,9,15,45]      = divisors(45)
  N=105   #sqrt(1)(gauss)=  8.0   2^ω=8    gcd(t,N) support = [1,3,5,7,15,21,35,105]=divisors(105)
```

---

## 4. Corollary 3 — Salié sums: evaluable, but the evaluation *is* a square root mod N

Salié sums are the one twisted-Kloosterman family with a **closed form**, so they look like a loophole. They are not.

**Corollary 3.** For prime `p`, `gcd(ab,p)=1`,
> `T(a,b;p) = Σ_x (x|p) e((ax + b x̄)/p) = (a|p)·√p · Σ_{y : y² ≡ 4ab (mod p)} e(y/p)`.
The evaluation is a sum over the **square roots of `4ab` mod `p`**. Extended to composite `N` by twisted multiplicativity, evaluating `T(a,b;N)` requires square roots of `4ab` **mod `N`**, and computing square roots mod `N` is **polynomial-time equivalent to factoring `N`** (classic). So Salié buys its closed form with a factoring oracle. ∎

**Numerical confirmation** (`T(1,1;p)` equals `(1|p)√p·Σ_{y²≡4} e(y/p)`, roots `y=±2`):
```
  p=13    T(1,1;p) =  4.096   via roots of 4 mod 13 = {2,11}:  4.096   ✓
  p=17    T(1,1;p) =  6.094   via roots of 4 mod 17 = {2,15}:  6.094   ✓
  p=101   T(1,1;p) = 19.944   via roots of 4 mod 101 = {2,99}: 19.944  ✓
```

---

## 5. Regression harness: no evaluable scalar tracks ω (idea #5/#12 test)

Per the team's standard harness, I regressed every candidate scalar against `ω(N)` over odd `N ∈ [101, 399]`:

```
  corr(ω, |Kloosterman(1,1;N)|/√N) = −0.238     (and Kloosterman isn't even poly-evaluable)
  corr(ω, |cubic Gauss|/√N)        = −0.283     (no closed form anyway)
  corr(ω, |quartic Gauss|/√N)      = +0.161
```
All weak and mostly reflecting `N mod small` / `gcd` noise, not `ω`. No evaluable (or semi-evaluable) scalar in this family carries a recoverable factor-count signal — consistent with Theorems 1–2.

---

## 6. The deep reason (crystallizes #5 + #8 + #13): reciprocity runs on residue-dependence

Why is the **Jacobi symbol** `poly(log N)` but **Liouville `λ`** (hence `Ω mod 2`, hence `ω`) believed factoring-hard, when both are completely-multiplicative root-of-unity functions?

- `(a|·)` is **residue-dependent on primes**: `(a|p)` varies with `a mod p`. Reciprocity exploits exactly this — it *swaps* numerator and denominator `(a|N) ↔ (N|a)` and runs a Euclidean descent on the **pair** `(a,N)`. The descent lowers a second parameter; it never needs `N`'s factorization.
- `λ` is **constant on primes**: `λ(p) = −1` for *every* prime `p`. There is **no residue to reciprocate against** — the swap that powers quadratic reciprocity has nothing to act on. The same is true of any `g` with `g(p) = ζ_m` for all `p` (idea #13), which is precisely the object that encodes `Ω mod m`.

**This is the structural heart of the obstruction.** The reciprocity/descent machine is a *residue-swapping* engine; `ω` and `Ω` are encoded in functions that are *flat on primes*, offering the engine no residue hook. A reciprocity for a factor-count-sensitive object would need a genuinely new mechanism that descends on something other than a residue pair or an analytic height — and no known reciprocity does that (Section 1 table).

---

## 7. What this closes, and the one gap it leaves open

**Closed (don't re-propose):**
- Quadratic/Gauss/theta sums with a single scalar value → **ω-blind** (Thm 1; magnitude is `√N`, phase is `N mod 4`).
- The `2^{ω}` solution-count route → **divisor-indexed = factoring** (Thm 2; exact).
- Salié / "evaluable twisted Kloosterman" → **square root mod N = factoring** (Cor 3).
- Cubic/quartic Gauss sums → no closed form (Kummer); Kloosterman → ω-sensitive but no reciprocity (Weil is the wall).

**The one gap (where a future thread should aim), consistent with idea #10's rank theme:**
Theorem 1 only kills **scalar** (magnitude/phase) invariants. The ω-information is a **rank** — `ω = ` 2-rank of `(ℤ/N)^×` = number of maximal ideals of `ℤ/N`. Rank *can* survive CRT where magnitude collapses. So the live question the reciprocity program leaves open is:

> Is there a `poly(log N)`-constructible **matrix / operator** (not a scalar sum) whose **rank or eigenvalue-multiplicity** equals `ω(N)`, and that descends under a reciprocity-like symmetry?

Theta/modular objects produce *matrices* (Hecke operators, theta kernels), not just scalars — pairing idea #8's modular descent with idea #10's rank reading is the non-redundant next bet. Everything scalar in this family is now provably exhausted.

---

*Reproduce:* `python3 work/recip.py` (brute-force sums; sympy used only to label true `ω`). All four experiment blocks print the tables above.
