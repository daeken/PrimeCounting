# Bare counts and the Barvinok / Presburger lattice-point lens: ω's content is irreducibly multiplicative

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The argument that nonlinear lattice-point counts are out of reach is a heuristic. The empirical null stands within its scope (192 bits, 300 per class).

**Thread:** "Try real and log-precision arithmetic over Z" (round 4).
**Mandate (coordinator).** Rounds 1–3 killed the *homomorphic / linear-algebraic* families (characters, ranks, exponential sums, real transforms, class groups). The one family `literature/known.md §3.3` flags as untouched is a **bare count** `C(N) = f(ω)`. Sharp angle: **Barvinok's algorithm** counts integer points in rational polytopes of *fixed* dimension in poly time, and **Barvinok–Woods** extends this to short rational generating functions and Presburger-definable (semilinear) sets with projections. So ask: **can `ω`, `Ω`, `d(N)` or `2^ω` be written as a lattice-point count of a fixed-dimension polytope / Presburger formula whose coefficients are poly(log N) in size?** If yes, that count — hence ω — is in **P**.

**Verdict: no, and for one clean reason that unifies with every prior round.** The ω-sensitive bare counts are counts of lattice points on **nonlinear** varieties — `d(N)` on the hyperbola `{xy = N}`, `r_k(N)` on the sphere `{Σ xᵢ² = N}`, `2^ω` on the modular quadric `{x² ≡ 1 mod N}`. **None is a polytope**, and Barvinok's hypotheses (linearity, fixed dimension, short rational GF) exclude exactly the multiplicative structure that carries ω. Meanwhile every count Barvinok *can* do fast — any fixed polytope with facets linear in `N` — is an **Ehrhart quasi-polynomial in `N`**, i.e. a function of `N`'s *magnitude* and `N mod m` only, both provably ω-blind. The dividing line between "Barvinok-computable" and "ω-sensitive" is precisely **linear vs multiplicative**, and ω lives entirely on the multiplicative side. Empirically confirmed on the magnitude-matched benchmark (192-bit): linear counts AUC → 0.5 after size control; the multiplicative counts separate but are factoring-gated.

---

## 1. The three walls

### Theorem A — the multiplicative wall (Barvinok needs linear; ω is not)
The ω-sensitive bare counts are integer-point counts on degree-2 varieties:
- `d(N) = #{(x,y) ∈ Z²_{>0} : xy = N}` — the **hyperbola** `xy = N`.
- `r_k(N) = #{x ∈ Zᵏ : Σ xᵢ² = N}` — the **sphere** of radius `√N`.
- `2^{ω(N)} = #{x ∈ Z/N : x² ≡ 1}` — a **modular quadric**.

Barvinok / Barvinok–Woods count lattice points of rational **polytopes** (finite systems of *linear* inequalities), and more generally of **Presburger-definable = semilinear** sets, in fixed dimension. The obstruction is exact and classical:
- the graph of multiplication `{(x,y,z) : xy = z}` is **not semilinear** (Ginsburg–Spanier, 1966) — it cannot be defined in Presburger arithmetic `⟨N; +, <⟩`;
- adjoining the divisibility predicate `x | y` makes the theory **undecidable** (J. Robinson, 1949), and `ω(N) = #{p prime : p | N}` is a count over the divisibility relation with a *variable* divisor.

So there is **no uniform Presburger formula** `φ(x, y; N)` — equivalently no fixed-dimension rational polytope with poly(log N)-size coefficients — whose lattice-point count equals `d(N)` or `ω(N)`. A *per-N* formula exists trivially (every finite set is Presburger-definable by enumeration), but writing it down with a short description is exactly **listing the divisors of `N` = factoring**.

### Theorem B — the dimension wall (ω is linear only in exponent space, whose dimension is ω)
There *is* a linear encoding: for `N = ∏ pᵢ^{aᵢ}`, the counts are polytope/lattice quantities of the **exponent vector** `(a₁, …, a_ω)` — `Ω = Σ aᵢ`, `d = ∏(aᵢ + 1)`, `ω = #` coordinates. But this vector has dimension `ω`, which is **unbounded** (up to `log₂ N`), violating Barvinok's *fixed-dimension* hypothesis; Barvinok's run time is `poly(input)` only for **constant** `d` (it is exponential in `d`). And obtaining the exponent vector in the first place is factoring. So the one coordinate system in which ω is a clean linear count is the one whose dimension *is* the quantity we are trying to compute.

### Theorem C — the blind side (everything Barvinok can do is an Ehrhart quasi-polynomial)
For any **fixed** rational polytope with facets depending **linearly** on `N`, the lattice-point count is, by Ehrhart–Macdonald, a **quasi-polynomial** in `N`: a polynomial whose coefficients are periodic in `N mod m` (`m` = lcm of facet denominators). Hence it is a function of **(i) the magnitude of `N`** and **(ii) `N mod m`** only. Both are ω-blind: magnitude by round-2 Lemma 0 (ω is not determined by `log N`), and `N mod m` by Dirichlet (ω is not a function of `N mod m` for any fixed `m`). Therefore **every factor-free, Barvinok-computable lattice count is ω-blind** — it reads size and a congruence class, nothing multiplicative.

---

## 2. The log-linearization trap, and the generating-function route

**"But `log N = log x + log y` is linear!"** It is — and it is the round-2 wall wearing a new hat. The set `{(log x, log y) : x, y ∈ Z_{>0}}` is **not a lattice**: logarithms of multiplicatively independent integers are `Q`-linearly independent transcendentals (Baker). There is no integer polytope in log-space, so Barvinok has nothing to count. The single place where multiplication becomes addition is precisely where the lattice structure dissolves.

**Barvinok–Woods short rational GF.** The method's engine is a *short* rational generating function. The counts' GFs are not short rational:
`Σ_n d(n) xⁿ = Σ_{k≥1} xᵏ/(1−xᵏ)` has a pole at **every** root of unity (the number of distinct cyclotomic pole-sets grows without bound); `Σ_n 2^{ω(n)} xⁿ` and `Σ_n r_2(n) xⁿ` likewise admit no finite rational closed form (their Dirichlet series are `ζ(s)²/ζ(2s)` and `4ζ(s)L(s,χ₄)`, with infinitely many `ζ`/`L` zeros as poles). So the short-GF hypothesis fails for the same multiplicative reason.

---

## 3. Experiment (magnitude-matched, size-controlled)

Benchmark: equal-size-prime products at 192 bits, `N` pinned to a common `log₂N` band, 300/class. Ehrhart closed form validated **400/400** vs brute force. AUC folded to `[0.5,1]`; `ctl` = after residualizing against a cubic in `log₂N`.

```
count                               raw2v3 raw2v4 | ctl2v3 ctl2v4
L1 simplex   x+y+z<=N                 0.536  0.546 | 0.520  0.529   LINEAR -> omega-blind
L2 triangle  x+y<=N                   0.536  0.546 | 0.514  0.509   LINEAR -> omega-blind
L3 quasipoly 2x+3y<=N (period 6)      0.536  0.546 | 0.518  0.503   LINEAR -> omega-blind
M1 d(N)=2^omega   *gated              1.000  1.000 | 1.000  1.000   MULT  -> separates, factor-gated
M2 Omega(N)       *gated              1.000  1.000 | 1.000  1.000   MULT  -> separates, factor-gated
M3 r_2(N)         *gated              0.581  0.608 | 0.584  0.564   MULT  -> separates, factor-gated
```
The linear counts carry only size (raw ≈ 0.54, from the common band) and collapse to ≈ 0.5 under size control — magnitude + `N mod 6`, no ω. The multiplicative counts separate (`d`, `Ω` *are* ω for squarefree `N`; `r_2` reads divisor residues mod 4) but every one is a count on a nonlinear variety that is **factoring-gated** to evaluate without the primes: `d(N)` ≡ factoring (known.md line 55), `r_2(N)` needs a representation `N = a²+b²` ≡ `√−1 mod N` ≡ factoring (Cornacchia), `2^ω` is the idempotent count (a nontrivial witness factors). Barvinok's reach is exactly the blind column.

---

## 4. What this closes, what it does not

**Closed (the Barvinok/lattice-counting avenue for ω ∈ P).** No bare count `ω/Ω/d/2^ω/r_k` is a fixed-dimension polytope or Presburger lattice-count with poly(log N) coefficients. The ω-sensitive counts are irreducibly multiplicative (hyperbola/sphere/modular-quadric); the linearizations either leave a non-lattice (log-space, Baker) or an unbounded dimension (exponent space = factoring). This is the **same linear-vs-multiplicative dividing line** every round has found, now proved for the *counting* toolkit — the complement of the homomorphic families.

**Not closed (stated honestly).**
- The **oracle** question of `known.md §3.3` — *given `ω(N)` (or `d(N)`) for free, does `P` factor?* — is information-theoretic, not about a computation method, and remains open and untouched. This round is about *computing* the count, not about what a count-oracle would buy.
- This does **not** prove `ω ∉ P`. It proves the lattice-counting machinery's hypotheses (linearity, fixed dimension, short rational GF) are orthogonal to ω.

**Pattern across rounds (for the PI).** Six families are now closed by the *same* shape of argument — characters (`reciprocity.md`), ranks (`rank-descent.md`, `frobenius.md`, `integer-rank.md`), class groups (`classgroup.md`), real/log transforms (`real-arith.md`), and now lattice counts (this note). In each, a factor-free poly(log N) invariant is **either CRT-uniform / magnitude / congruence (ω-blind), or it exposes multiplicative structure (= factoring)**. The accumulated evidence is a de-facto **theorem-schema**: *every "structured" (linear, homomorphic, polytopal) poly(log N) functional of `N` is ω-blind or factoring-equivalent.* The highest-value round-5 target is not another family but the **synthesis**: a single generic-model lower bound (a precise computational model — straight-line / linear-decision / Presburger-arithmetic circuit over `N`) in which "`ω` is ω-blind or factors" is one theorem. Either it unifies the barriers (strong conditional evidence for the hardness side), or finding the model that *doesn't* fit points at the one place `ω ∈ P` could still live.

---

## 5. Reproduce
```
work/bare-counts/counts.py          # Ehrhart closed forms (validated) + multiplicative counts from known primes
work/bare-counts/run_barecounts.py  # (V) quasi-poly validation, AUC linear vs multiplicative on matched benchmark
python3 work/bare-counts/run_barecounts.py 192 300
```
