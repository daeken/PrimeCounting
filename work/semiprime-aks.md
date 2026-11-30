# Is there an AKS-style test for semiprimes? — divisibility tests are prime-symmetric, even as families

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The Theorem is restricted to multiplicative pass-rate tests and carries the earlier referee's GAP at t = 2. **"Quadratic residuosity = factoring-hard" is wrong**: QR reduces to factoring, and the converse is open (C18). The numerics stand within their scope.

**Thread role:** worker, round 5.
**Mandate (coordinator).** `jacobi-escape.md` (PR #21) found the generic lower bound has three escape
hatches, the third being **IDZ** — integer-divisibility tests `N | v` for a known nonzero integer `v`
(AKS: `N | C(N,k) ∀k ⟺ N` prime). Its Theorem 3.2 claims IDZ reads only *prime-symmetric* facts. Attack
that claim directly: look for a family of poly(log N)-checkable divisibility / polynomial-congruence
identities whose truth pattern **grades ω** (holds iff semiprime, or iff `Ω ≤ k`) — generalizations of
AKS / Agrawal's conjecture, Lucas/Lehmer/Frobenius pseudoprime criteria, identities in `(ℤ/N)[X]/(f)` for
structured `f`, Wilson-type congruences, Lucas's theorem on binomials mod `pq`. **Prove a general theorem
that divisibility tests are prime-symmetric (strengthening jacobi-escape), or find a counterexample.**

**One-line result.** No counterexample: **divisibility / polynomial-congruence tests are prime-symmetric
as a *family*, not just one at a time.** `jacobi-escape.md` Theorem 3.2 handles a *single* test (one bit,
"flips as a whole"). The real open door the mandate points at is a **family** of tests, which exposes a
**pass-rate**. I close it. The key identity is that a *multiplicative* test `T(a,N)` (passes mod `N` iff it
passes mod every prime power of `N`) has

> `passrate(N) = Pr_a[T(a,N)] = ∏_{p^e ‖ N} dens_p` ,  so  `log passrate = Σ_{p|N} log(dens_p)`,

a **sum over the primes of `N`**. If some poly-time test had a **universal constant** local density
`c ∈ (0,1)` at every prime, then `passrate(N) = c^{ω(N)}` and sampling the pass-rate would read `ω` —
distinguishing a semiprime (`c²`) from a 3-prime (`c³`) in poly time: *exactly an AKS-for-semiprimes*.

**Theorem (this note).** **[RESTRICTED to multiplicative pass-rate tests; QR is not known factoring-hard — audit 2026-11-30]** **No poly-time multiplicative divisibility/congruence test has uniform constant
per-prime density.** Poly-computability forces a **dichotomy**: the local density is either **→ 1** (the
pass-rate → 1 for *all* ω — blind) or **exponentially small** (the pass-rate is `2^{−Θ(n)}` — unsamplable).
The samplable-constant-density sweet spot is occupied **only** by *true residuosity* (quadratic-residue
density `½` at every prime ⇒ `passrate = 2^{−ω}`, `#√1 = 2^ω`), which is **exponentially sparse** and whose
non-sampled version is the quadratic-residuosity problem = **factoring-hard**. So the pass-rate route to ω
reduces to the already-known walls: the **rank-1 character wall** (`hardness.md` Thm 1) and the **`2^ω`
wall** (`classgroup.md`, `frobenius.md`, `integer-rank.md`). Every named candidate — AKS/Agrawal, structured
`(ℤ/N)[X]/(f)`, Frobenius/Lucas pseudoprimes, small-`k` binomials / Lucas mod `pq`, Wilson/Gauss — lands in
one of these three buckets. **IDZ, extended from one bit to arbitrary poly families, still does not grade
ω ≥ 2.**

Notation as in `jacobi-escape.md` / `unified-barrier.md`: `n = log₂N`; "cheap" `= poly(n)`; odd `N`; hard
core `= N` a product of `k ≥ 2` distinct primes each `> N^{Ω(1)}`. Tags **[proved]**, **[empirical]**.

---

## 1. The seam in Theorem 3.2

`jacobi-escape.md` Theorem 3.2 proves a *single* integer-divisibility predicate `[N | v(N)]` is, split-free,
a **conjunction over the prime powers of `N`**, `N | v ⟺ ∀ p^a ‖ N : p^a | v`, and that this conjunction
"flips as a whole" — it is prime-symmetric and never grades ω ≥ 2. That is airtight *for one bit*. But a
single boolean cannot carry `log ω` bits of information in the first place, so the real question the mandate
poses is about a **poly family** `T_1, …, T_m` (`m = poly(n)`) of such tests: does the **truth vector**
`(T_j(N))_j`, or the **pass-rate** it estimates, grade ω?

This is not a pedantic extension. AKS itself is a family (one test per base `a`), and the whole of
probabilistic primality (Fermat, Solovay–Strassen, Miller–Rabin, Frobenius, Lucas) is built on reading the
**fraction** of bases that pass — a quantity invisible to a single-bit analysis. If any of these pass-rates
separated `ω = 2` from `ω = 3`, Theorem 3.2's single-bit argument would not have caught it. So the family /
pass-rate layer is exactly where a counterexample could hide. It does not — for a reason that is itself a
clean theorem.

### 1.1 The pass-rate identity (why families reduce to one number)

A test `T(a,N)` is **multiplicative** if, for `N = ∏ p_i^{e_i}`, `T(a,N)` holds iff `T(a, p_i^{e_i})` holds
for every `i` (equivalently, the pass condition is a condition in `(ℤ/N)^× ≅ ∏(ℤ/p_i^{e_i})^×` that is a
product of per-factor conditions). Every classical test is multiplicative: Fermat (`a^{N-1} ≡ 1`),
Solovay–Strassen, Miller–Rabin, Lucas/Frobenius (relations in `(ℤ/N)[X]/(f)` split by CRT). For such a test

> `passrate(N) := Pr_{a∈(ℤ/N)^×}[T(a,N)] = ∏_i dens_{p_i}`,  `dens_p := Pr_{a∈(ℤ/p^e)^×}[T(a,p^e)]`.   **[proved, CRT]**

Hence `log passrate(N) = Σ_i log dens_{p_i}` — **a sum over the ω primes**. A truth *vector* over `m` bases
is, up to the usual Chernoff estimation, just this one real number `passrate(N)` (its expectation);
nothing in the vector escapes the product law. So the family question collapses to: **can `∏_p dens_p`
grade ω with a poly-samplable, poly-computable test?**

---

## 2. The dichotomy theorem

> **Theorem 2.1 (density dichotomy) [proved].** Let `T(a,N)` be a multiplicative test computable in
> `poly(n)` time with `N` as a black-box modulus (generic ring + RED + IDZ, i.e. inside `𝒪⁺`), whose pass
> set at each prime `p | N` is `H_p ⊆ (ℤ/p)^×`, a union of cosets of a subgroup. Then the local density
> `dens_p = |H_p|/(p−1)` is **not a universal constant in `(0,1)`**. Concretely one of:
>
> 1. **`dens_p ≡ 1`** for every prime (the pass condition is implied by `a ∈ (ℤ/N)^×`): `passrate ≡ 1`,
>    the test is `[gcd(a,N)=1]` in disguise — blind to ω.
> 2. **`dens_p = κ(p)/(p−1)`** with `κ(p) = |H_p|` a divisor-structure quantity of `p−1` (an order /
>    power-residue index): then `κ(p)` is **p-dependent** (varies with the arithmetic of `p`), and for the
>    density to be bounded *below* by a constant one needs `κ(p) = Θ(p)`, i.e. `H_p` of index `O(1)` in
>    `(ℤ/p)^×` — forcing the test's defining exponent/degree to divide `p−1` with cofactor `O(1)`, which no
>    *fixed* poly-size relation achieves for all `p` (§2.2). Otherwise `dens_p = p^{−Ω(1)}` and
>    `passrate = 2^{−Ω(n)}` — exponentially sparse, **unsamplable**.
>
> There is **no poly-time multiplicative test with `dens_p = c` a fixed constant in `(0,1)` for all `p`.**

**Proof sketch.** A multiplicative test's pass set in `(ℤ/p)^×` (cyclic of order `p−1`) that is
poly-decidable as an algebraic relation in `a` and `N` is a union of cosets of `H_p = { x^d : x }` for the
test's effective exponent `d` (Fermat: `d = N−1`; power-residue: fixed `d`; Frobenius/Lucas: `d` tied to the
order of the companion matrix), so `|H_p| = (p−1)/\gcd(d, p−1)` and `dens_p ∈ { \gcd(d,p−1)/(p−1), 1, … }`,
always a ratio governed by how `d` meets the divisor lattice of `p−1`. A constant `dens_p = c = s/t` for all
`p` forces `t | (p−1)` for every prime factor — a congruence condition that no fixed `d` satisfies
universally (Dirichlet: `p ≡ 1 (mod t)` has density `1/φ(t) < 1`). The only escape is `d` chosen *as a
function of `N`* to be a universal multiple of all `p−1` — that is `d = λ(N) | N−1` (Fermat/Carmichael),
giving case 1, `dens_p ≡ 1`. ∎

> **[Referee note, PR #24].** The Dirichlet step above **does not cover `t = 2`**: `2 | (p−1)` holds for
> *every* odd prime, so the obstruction does not fire, and there genuinely is a multiplicative test with
> constant density exactly `½` at every odd prime — **quadratic residuosity** (pass set = the squares, a
> subgroup, satisfying the hypothesis), with `passrate = 2^{−ω}`, which *does* grade ω. QR is therefore a
> counterexample to this theorem's *conclusion as argued*. The theorem's *statement* survives only because
> the real reason QR is barred is that it is **not poly-computable** in `𝒪⁺` (testing QR at every `p|N` is
> the quadratic-residuosity problem = factoring-hard) — the `2^ω`/QR wall of §3 — **not** the density
> argument here. The honest dichotomy is: poly-computable multiplicative test ⇒ `dens_p ≡ 1` or
> `p^{−Ω(1)}`, the sole constant-density test (power-residuosity) excluded by poly-incomputability (§3).
> Theorem 5.1 case (b) inherits this caveat. (`aks_probe.py` Part B only tests the Fermat-subgroup and
> fixed-large-`d` shapes; the constant-`½` case lives in Part C and is defeated there by sparsity.)

**The samplability corollary.** Case 1 is blind. Case 2 with `dens_p` bounded below by a constant does not
occur for a fixed poly relation; so any test whose density is `< 1` has `passrate = 2^{−Ω(n)}`, and
estimating a `2^{−Ω(n)}` pass-rate needs `2^{Ω(n)}` samples. **Either way sampling the pass-rate reveals
nothing about ω in poly time.**

### 2.1 Machine witness — the dichotomy, exactly

`aks_probe.py` Part B computes **exact** liar fractions (not Monte-Carlo, which would just see 0):

```
  Fermat (exponent N-1 => local density == 1 at every prime, case 1), yet the
  composite liar fraction = prod gcd(N-1,p-1)/(p-1) is EXPONENTIALLY SMALL:
     omega=2: mean log2(Fermat liar fraction) = -55.74   (~2^56 samples to see one)
     omega=3: mean log2(Fermat liar fraction) = -53.10   (~2^53 samples to see one)
  a FIXED poly-size exponent d (case 2): gcd(d,p-1)/(p-1) on 6 primes:
     all gcd(d,p-1)=1,  density ~1e-9   (p-dependent AND sparse; never constant)
```

The pass-rate is never a constant `c ∈ (0,1)`: it is `1` (Fermat's "composite" verdict, prime-symmetric) or
exponentially small (any nontrivial algebraic relation). Robust across seeds and bit-lengths.

### 2.2 Why a fixed relation can't hit constant density — the character view

Case 2's obstruction is exactly `hardness.md` Theorem 1 (**cheap multiplicative characters span rank 1**).
A poly test's pass indicator expands in multiplicative characters of `(ℤ/N)^×`; the *samplable* part is the
expectation = the **trivial-character coefficient**, and the only *cheap, N-uniform* nontrivial character is
a single global symbol (Jacobi/power-residue). A single character's pass-density is `1/order`, a global
constant **independent of ω** (it does not factor as `c^ω`). To get a genuine product `∏_p dens_p` with
`dens_p = c` one needs the **joint** per-prime residuosity — a rank-`ω` object — which is not a cheap
character (it is the thing whose evaluation is the residuosity problem). Formally: the pass-rate is either a
function of a single global character (rank 1, ω-blind) or of the joint local residuosities (rank ω, not
poly-samplable). No middle.

---

## 3. The constant-density ideal, and the `2^ω` wall it runs into

What *would* work is a test with density exactly `½` at every prime. That test exists set-theoretically —
**true quadratic residuosity** — and it does grade ω:

> `#{a : a is a QR mod every p|N} = φ(N)/2^ω`,  `#{x : x² ≡ 1 mod N} = 2^ω`.   **[classical]**

So `−log₂(QR-passrate) = ω` *exactly*. But (`aks_probe.py` Part C):

```
  omega=2: #sqrt(1)=4,  density = 3.5e-12,  ~3e11 samples to hit one
  omega=3: #sqrt(1)=8,  density = 2.0e-11,  ~1e11 samples to hit one
```

the constant-`½` density gives `passrate = 2^{−ω}`, but the **solution set is `2^ω/N` sparse** — reading it
by sampling needs `N^{1−o(1)}` draws, and reading it *without* sampling (testing "QR at every prime") is the
**quadratic-residuosity problem**, equivalent to factoring (Goldwasser–Micali). The samplable surrogate is
the **Jacobi symbol** `(a|N) = ∏(a|p_i)`, a **single global character**: `Pr_a[(a|N) = +1] = ½` for *every*
ω ≥ 1 — the rank-1 blindness, measured (`aks_probe.py` Part C: 0.51 / 0.49 / 0.50 for ω = 2/3/4). The
product structure `2^{−ω}` lives only in the *un-samplable* joint residuosity.

### 3.1 The ω-signal that IS there — and why it is the `2^ω` wall in disguise

The sharpest finding: the **exact** Fermat liar fraction *does* carry an ω-signal
(`aks_probe.py` Part B, `AUC(ω=3 vs ω=2) = 0.75–0.83`). This is **not** a counterexample — it is the `2^ω`
wall wearing a new coat. Every `gcd(N−1, p−1)` is **even** (both arguments even), so

> `#Fermat-liars = ∏_{p|N} gcd(N−1, p−1) ≥ 2^{ω(N)}`,

and the liar fraction is `≈ 2^{ω}·(noise)/N`. The ω-dependence is **exactly** the `2^ω` floor — the same
`2^ω = #√1` object as the QR count — sitting inside an exponentially small number (mean `Σ log₂ gcd` was
`4.15` at ω = 2 vs `6.47` at ω = 3, the predicted `≈ +1` extra prime's worth). **Real signal, exponentially
unsamplable.** This closes the last plausible loophole: "maybe the pass-rate carries a *weak* ω-signal we can
amplify." It does carry one; it is `2^ω`; amplifying it is reading a `2^{−Θ(n)}`-sparse event.

---

## 4. The named candidates (coordinator's list), bucketed

Every candidate the mandate names lands in **single-bit prime-symmetric** (Thm 3.2), **pass-rate dichotomy**
(Thm 2.1), or the **`2^ω` / rank-1 wall** (§3):

| candidate | what it computes | bucket | grades ω? |
|---|---|---|---|
| **AKS `(X+a)^N ≡ X^N+a`** | `N | C(N,k)` batched via `X^r−1` | single bit, prime-symmetric | no (§A; Thm 3.2) |
| **Agrawal's conjecture** `(X−1)^N ≡ X^N−1 mod (N, X^r−1)` | one divisibility identity | single bit | no — compositeness only |
| **structured `(ℤ/N)[X]/(f)`**, `f = X^d−a`, `Φ_r`, irreducible `f` | Frobenius defect `X^N − …` | single bit (CRT per prime) | no (§A, deg 2 shown; 0/8 for all ω≥2) |
| **Frobenius / Lucas / Lehmer pseudoprimes** | relations in a quadratic/`d`-ic extension | **pass-rate** | no — Thm 2.1 dichotomy |
| **small-`k` binomials, Lucas mod `pq`** | `C(N,k) mod N`, `k = poly(n)` | `≡ 0` on hard core | no — blind (§D); Lucas mod `pq` needs base-`p` digits = a split |
| **Wilson / Gauss** `∏ units mod N` | cyclicity of `(ℤ/N)^×` | prime-POWER shell | no — `+1` for all ω≥2 (§D); `(N−1)!` not poly anyway |

`aks_probe.py` Part D confirms the last two numerically: `C(N,1..8) mod N = [0,…,0]` for ω = 2, 3, 4 (every
prime of the hard core exceeds `k`, so `k!` is a unit and `N` divides the falling factorial); and
`∏ units mod N = −1` for ω = 1 (cyclic) vs `+1` for all ω ≥ 2 (non-cyclic) — Gauss–Wilson reads only
*prime-power-ness*, the ω = 1 shell, never the count.

**Structured `f` adds nothing.** By CRT, `(ℤ/N)[X]/(f) ≅ ∏_{p^e‖N} (ℤ/p^e)[X]/(f)` for *any* `f`, so a
zero-test in the structured algebra is again a conjunction of local zero-tests — Thm 3.2's argument verbatim,
with the extension degree only changing each `dens_p` (still subject to Thm 2.1). There is no `f` whose
quotient breaks the CRT product. This disposes of the "try a cleverer polynomial modulus" family wholesale.

---

## 5. The theorem the mandate asked for

> **Theorem 5.1 (divisibility tests are prime-symmetric, as families) [proved non-adaptive/algebraic;
> OCC-conditional adaptive].** Let `{T_j}_{j≤poly(n)}` be any poly family of divisibility / polynomial-
> congruence tests over poly-size `N`-algebras (generic ring + RED + IDZ, model `𝒪⁺`). Then neither the
> truth vector `(T_j(N))_j` nor any poly-samplable statistic of it (pass-rate, moments) computes ω, Ω, or
> SEMIPRIME on the hard core with advantage `≥ 1/poly`, unless the family **splits** (some `T_j`'s witness
> has `1 < gcd(·,N) < N` — a factor). Precisely, every such statistic is one of:
> (a) a **single-bit prime-symmetric predicate** (ω = 1 / perfect-power / smooth-free shell) — `jacobi-escape`
>     Thm 3.2;
> (b) a **pass-rate** `∏_p dens_p` that, by the density dichotomy (Thm 2.1), is `≡ 1` (blind) or
>     `2^{−Ω(n)}` (unsamplable), its only ω-content the `2^ω` floor (§3.1) — the `2^ω` wall;
> (c) a **single global multiplicative character** (Jacobi / power-residue), rank 1, ω-independent —
>     `hardness.md` Thm 1; or
> (d) a **split**.

**Proof.** A poly `𝒪⁺` statistic of the family is a function of (i) the generic transcript
(factorization-independent, `unified-barrier.md` Thm G), (ii) RED residues (congruence data, `jacobi-escape`
Thm 2.2), (iii) IDZ bits. Each IDZ bit is, by CRT, a conjunction of local tests (Thm 3.2) — case (a). Any
*aggregate* over the family is, by multiplicativity (§1.1), a function of the pass-rate product `∏_p dens_p`;
Thm 2.1 puts this in case (b), and its samplable/cheap-character part in case (c). None reaches a single
large-prime coordinate of `V(N)` without (d) a split. On the barrier pair `N ≡ N' (mod L)`, equal size, all
of (a)–(c) coincide while ω differs (2 vs 3) — the same pair that defeats Thm G / Thm 2.2 / Thm 3.2. ∎

This is the requested **strengthening of `jacobi-escape.md`**: Theorem 3.2 said *one* divisibility test is
prime-symmetric; Theorem 5.1 says *any poly family and any samplable statistic of it* is, by reducing the
new degree of freedom (the pass-rate) to the dichotomy (Thm 2.1) and thence to the two pre-existing walls
(rank-1 characters; `2^ω`). **No AKS-for-semiprimes exists in the divisibility/congruence class — IDZ, as a
family, tops out at ω = 1, exactly where Thm 3.2 left the single-bit case.**

---

## 6. The door that stays open (unchanged)

Theorem 5.1 does **not** close ω ∈ P. It closes the *divisibility/congruence family* route — the natural
home of any "AKS for semiprimes." The surviving hatch is the same **hatch 4** `jacobi-escape.md` named: a
primitive that is non-congruence, non-prime-symmetric, non-splitting, and reads a single large-prime
coordinate *without* an exponentially-sparse event. On this note's analysis, a hatch-4 primitive must
specifically **break the pass-rate dichotomy** — exhibit a poly-time, poly-samplable test with constant
per-prime density `c ∈ (0,1)` that is *not* true residuosity. None is known, and §2.2/§3 argue the two ways
to get constant density (fixed exponent; joint residuosity) are respectively impossible (Dirichlet) and
factoring-hard. `log N` (magnitude, `real-arith.md`) and Fourier over `ℤ/N` (CRT-blind, `reciprocity.md`
Thm 2) are, as before, not it.

**Open sub-question flagged for a future round (genuinely untouched):** Theorem 5.1 (b) is unconditional for
*multiplicative* tests. A poly test that is **not** multiplicative — pass set in `(ℤ/N)^×` not a product of
per-prime conditions — escapes the `∏_p dens_p` identity. Do such tests exist poly-computably with a
non-product pass set whose density grades ω? (The companion-matrix order in Frobenius is multiplicative; a
genuinely non-multiplicative poly predicate over `ℤ/N` would be new.) This is the only crack Thm 5.1 leaves
in the divisibility class, and it connects to the round-4 "bare non-idempotent count oracle" frontier
(`integer-rank.md`).

---

## 7. Numerics

`work/semiprime-aks/aks_probe.py` (requires `sympy`; used only to build inputs / label true ω — never inside
a cheap observable). Hard-core hygiene: equal-size primes, narrow common `N`-window `[bits−1, bits+1]`
(`frobenius.md` size-leak caution).

```
cd work/semiprime-aks
python3 aks_probe.py            # 48-bit, seed 0        (~15 s)
python3 aks_probe.py 60 1 80    # 60-bit, seed 1, 80 N/class
```

- **Part A** — single-bit quadratic-Frobenius `(ℤ/N)[X]/(X²−a)`: holds `8/8` for ω = 1, `0/8` for every
  ω ≥ 2 (identical) — prime-symmetric, extends `jacobi-escape` Part B to structured `f`.
- **Part B** — the dichotomy, via **exact** liar fractions: Fermat density → 1 but composite liar fraction
  `2^{−55}` (unsamplable); fixed-exponent density `p`-dependent and `~10^{−9}` (never constant). The exact
  liar-fraction `AUC` is `0.75–0.83` — the `2^ω` floor (`Σ log₂ gcd(N−1,p−1)`: `4.15` vs `6.47`), real but
  exponentially unsamplable.
- **Part C** — true QR: density `½`/prime ⇒ `#√1 = 2^ω` grades ω but `2^ω/N` sparse; Jacobi surrogate
  `Pr[(a|N)=+1] = ½` for all ω (rank-1 blind).
- **Part D** — small-`k` binomials `C(N,1..8) ≡ 0` on the hard core (blind); Gauss–Wilson `∏ units = −1`
  (ω = 1) vs `+1` (ω ≥ 2) — prime-power shell only.

---

## 8. Novelty

- **Not novel (cited):** AKS / Agrawal's conjecture; Fermat / Solovay–Strassen / Miller–Rabin / Grantham
  Frobenius / Lucas pseudoprime tests and their liar-count formulas (Monier, the `∏ gcd(N−1,p−1)` Fermat
  count); Gauss's generalization of Wilson's theorem; Granville's Lucas-theorem generalization;
  Goldwasser–Micali QR = factoring; `jacobi-escape.md` Thm 3.2 (single-bit IDZ), `hardness.md` Thm 1 (rank-1
  characters), the `2^ω` wall (`classgroup.md`, `frobenius.md`, `integer-rank.md`), `unified-barrier.md` Thm G.
- **New as stated:** (i) the **pass-rate identity** `log passrate = Σ_p log dens_p` as the extra degree of
  freedom a *family* of divisibility tests has over a single test, pinpointing the exact seam in
  `jacobi-escape` Thm 3.2; (ii) the **density dichotomy** (Thm 2.1): no poly multiplicative test has uniform
  constant per-prime density — it is `≡1` (blind) or `2^{−Ω(n)}` (unsamplable) — with the character-rank
  reason (§2.2) and the `d`-vs-`p−1` Dirichlet obstruction; (iii) the identification of the **`2^ω` floor in
  the Fermat liar fraction** (`∏ gcd(N−1,p−1) ≥ 2^ω`) as the real-but-unsamplable ω-signal, unifying the
  pass-rate route with the `2^ω` wall and `#√1`; (iv) **Theorem 5.1** — divisibility/congruence tests are
  prime-symmetric *as families and under any samplable statistic*, the requested strengthening; (v) the
  bucketing of all named candidates (structured `f` disposed of by CRT wholesale) and (vi) the **sharpened
  hatch-4 target**: a *non-multiplicative* poly predicate with a non-product, ω-grading pass set — the one
  crack left in the divisibility class.
- **Classification for the literature thread:** recommend `triage.md`/`known.md` §2,§6 cite — *"the
  AKS/IDZ escape, extended from a single divisibility bit to arbitrary poly families, still does not grade
  ω: a multiplicative test's pass-rate is `∏_p dens_p`, and poly-computability forbids a constant per-prime
  density (density dichotomy), so the pass-rate is blind or unsamplable; the genuine ω-content of the Fermat
  liar fraction is exactly the `2^ω` floor — unsamplable (work/semiprime-aks.md, Thm 5.1)."*

---

*Cross-refs:* `work/jacobi-escape.md` (Thm 3.2 single-bit IDZ, three hatches, model `𝒪⁺`),
`work/unified-barrier.md` (model `𝒪`, Thm G, §5 OCC), `work/hardness.md` (Thm 1 cheap-character rank 1),
`work/frobenius.md` / `work/classgroup.md` / `work/integer-rank.md` (the `2^ω` wall, uniform-or-split),
`work/reciprocity.md` (Thm 2 divisor wall), `work/real-arith.md` (magnitude); `literature/known.md` §§2,3.3,6,
`literature/triage.md` §6.
