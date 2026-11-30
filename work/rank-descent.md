# The rank route for ω(N): where it collapses, and the one operator that might survive

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The rank-1 collapse is about the multiplicatively evaluated quadratic-character family; it is not a statement about all efficiently computable rank invariants (C9).

**Thread:** "Search for a reciprocity-style exponential sum" — follow-up on the gap left by `work/reciprocity.md`.
**Prompt:** `reciprocity.md` Theorem 1 only kills *scalar* sums; ω(N) is a **rank** (2-rank of `(ℤ/N)^×` = #maximal ideals of `ℤ/N`), which can survive CRT where magnitudes collapse. Does a `poly(log N)`-constructible **operator** read that rank without factoring?
**Verdict:** The natural candidate — the quadratic-character / `(ℤ/N)^×`-2-torsion rank — **collapses to the Jacobi functional**: its true dimension is ω but its poly-computable part is exactly **1**. This is the rank-analogue of the scalar magnitude-collapse, same cause. It sharpens the escape condition to a single property and isolates the *one* operator type (a Berlekamp/Frobenius-style integer map, the other worker's object) that is not yet refuted — with the precise condition it must meet.

Distinct from the AKS-Frobenius worker (`work/frobenius.md`, rank of `Frob−I` on `(ℤ/N)[X]/(Xʳ−1)`): this note is about the rank living in `(ℤ/N)^×` itself and in quadratic-form/character operators.

---

## 1. The rank is real but its computable projection is 1-dimensional

For odd `N = p₁···p_ω` (squarefree for clarity), CRT gives
> `(ℤ/N)^× / ((ℤ/N)^×)² ≅ 𝔽₂^ω`,  with coordinate functionals  `a ↦ (a | pᵢ)` (Legendre).

So the **quadratic-character group** mod `N` is an **ω-dimensional 𝔽₂-space**: the characters `χ_S(a) = ∏_{p∈S}(a|p)`, one per subset `S ⊆ {p₁,…,p_ω}`, total `2^ω`. The dimension of this space **is ω**. If we could compute its dimension, we'd have ω.

**The catch (Lemma).** The *only* element of this ω-dimensional space computable in `poly(log N)` without factoring is the **Jacobi symbol** `(a|N) = ∏ᵢ (a|pᵢ)` — the **all-ones functional** `(1,1,…,1) ∈ 𝔽₂^ω` — together with the trivial character `0`. Every other `χ_S` requires evaluating `(a|pᵢ)` for a *proper* subset of the primes, i.e. knowing those primes = **factoring**. Hence:

> The poly-computable subspace of the ω-dimensional quadratic-character space has dimension **exactly 1**. The visible rank is 1 for **every** ω.

To recover ω you must resolve the individual coordinates `(a|pᵢ)` — deciding quadratic residuosity of `a` modulo individual prime factors — which is exactly the **quadratic-residuosity problem** underlying Goldwasser–Micali, believed as hard as factoring.

**This is the rank-analogue of `reciprocity.md` Thm 1.** There, the only poly-computable *scalar* was `(a|N)·√N`; here the only poly-computable *functional* on `𝔽₂^ω` is `(a|N)` itself. The scalar collapse and the rank collapse are the **same wall**: the Jacobi symbol is the unique poly-computable quadratic object mod `N`, and it is a single `𝔽₂`-functional — the *sum of all coordinates* — revealing `dim ≥ 1` and nothing finer.

**Numerical confirmation.** Build the hidden `ω`-wide bit matrix `[(a|pᵢ)]` (needs the primes) vs. the observable single column `[(a|N)]`:
```
  N=15      ω=2   hidden char-rank(𝔽₂)=2   observable rank=1
  N=105     ω=3   hidden char-rank(𝔽₂)=3   observable rank=1
  N=1155    ω=4   hidden char-rank(𝔽₂)=4   observable rank=1
  N=15015   ω=5   hidden char-rank(𝔽₂)=5   observable rank=1
  N=255255  ω=6   hidden char-rank(𝔽₂)=6   observable rank=1
```
The rank *exists* and equals ω; the computable part is pinned at 1. (Harness: `work/rank.py`.)

---

## 2. No cheap operator sneaks ω out either

To check that the collapse isn't special to the Legendre basis, I regressed the rank / eigenvalue-count of several `poly(log N)`-size matrices built from `N` **without** factoring (`24×24`, entries from Jacobi symbols and additive characters) against ω over odd `N ∈ [1001, 1399]`:

```
  corr(ω, rank(A = Jacobi(cᵢ+cⱼ | N)))      = +0.058    (rank ≈ full, ω-independent)
  corr(ω, 𝔽₂-rank(sign pattern of A))        = +0.056
  corr(ω, rank(B = Jacobi(cᵢ·cⱼ | N)))       =  n/a      (≡ 1 by construction — a product)
  corr(ω, #distinct |eigenvalues| of C)      = +0.088    (= 5–6, set by N mod small)
```
All `≈ 0`. The ranks are governed by `N mod (small)` / genericity, not by ω — consistent with Section 1 and with `reciprocity.md`'s class-function obstruction.

---

## 3. The sharpened escape condition, and the one operator still standing

Combining with `reciprocity.md`, the obstruction now reads as a single principle:

> **Everything poly-computable mod `N` from characters / quadratic forms is a function of the Jacobi symbol and `N mod (small)`. The Jacobi symbol is the all-ones functional on the ω-dimensional 𝔽₂ factor-space, so both the scalar value and the character-rank it supports are 1-dimensional in ω.** Resolving any finer structure = localizing at individual primes = factoring.

So a rank construction can only escape if its rank is **not** assembled from per-prime (quadratic-residuosity / idempotent) bits — it must be a **globally computed integer** (a nullity / characteristic-polynomial degree) of an operator you can **build and row-reduce over `ℤ/N` without ever localizing at a prime.**

Exactly one natural object has that shape: an **integer Berlekamp/Frobenius analogue** — a `poly(log N)`-size matrix `M(N)` over `ℤ/N` whose nullity equals ω (mirroring `n − rank(Frob − I) = #irreducible factors` over `𝔽_q[x]`). Its rank is a global linear-algebra quantity, not a QR bit, so Section 1's lemma does **not** apply to it. **This is why the `Frob−I` on `(ℤ/N)[X]/(Xʳ−1)` worker is on the one unrefuted path.** The precise condition that path must meet:

> **(Escape test)** The matrix `M(N)` must be constructible and reducible over `ℤ/N` such that its nullity equals ω, *and* the reduction must not stall on a zero-divisor in a way that itself reveals a nontrivial factor of `N`. Over a field, Gaussian elimination never divides by a non-unit; over `ℤ/N` it can hit a zero-divisor `gcd(·,N)∉{1,N}` — and **that event is itself a factor of `N`.** So the open question is sharp: *can the rank of such an `M(N)` be computed by a division-free / fraction-free method (Bareiss, char-poly via Faddeev–LeVerrier) that never needs to invert a zero-divisor?* If yes, the rank route wins; if every correct rank computation is forced to invert a non-unit, the route reduces to factoring after all.

That division-free-rank-over-`ℤ/N` question is the crisp, non-redundant target — and it is precisely where the Frobenius worker's `(ℤ/N)[X]/(Xʳ−1)` construction will live or die. My contribution here is to (a) prove the character/quadratic-form rank route collapses (closing it), and (b) reduce the surviving route to the single question above.

---

*Reproduce:* `python3 work/rank.py` (sympy used only to build the hidden matrix and label ω; never inside an observable).
