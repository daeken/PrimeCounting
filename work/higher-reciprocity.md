# Higher-power reciprocity: the rank-1 wall survives beyond the quadratic case

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **The Proposition holds only for bounded symbol families**: for poly(n) symbols the conductor D grows past N, and the symbol vector can determine N (C13). The 420-bit collision stands as an example for its 28-symbol family.

**Thread role:** worker, round 3. **Target:** `ideas/round3.md` **A1** — the only cheap
*quadratic* character of `(ℤ/N)^×` is the Jacobi symbol (all-ones functional, rank 1;
`hardness.md` Thm 1 = **W4**). But the `m`-th power residue symbol `(·/N)_m` is
`poly(log N)`-computable **without factoring `N`** via higher reciprocity (Eisenstein's
cubic law in `ℤ[ω]`, Gauss's quartic law in `ℤ[i]`, Kummer/Eisenstein for general `ℓ`).
Across `m = 2,3,4,5,7,…`, do the cheap power-residue characters jointly span rank `> 1`
that **tracks `ω`** — a breach of W4 — or do they collapse again?

**One-line verdict.** **No breach. The rank-1 wall is upgraded from "quadratic" to "all
power-residue characters of every modulus `m`."** Each `(·/N)_m` is again a single
all-ones functional — now over the `r_m(N) = Σ_{p|N} φ(m)/\mathrm{ord}_m(p)` prime
ideals of `ℤ[ζ_m]` above `N` (a *weighted* `ω`, not `ω`), so rank `1` per `m`. The
*joint* family across all `m ≤ poly(log N)` has large rank — but it is entirely
**congruence rank**: by reciprocity every cheap symbol value is a function of `N mod D`
for a fixed modulus `D`, and `ω` is not a function of `N mod D` for any fixed `D`
(Dirichlet). The PI's prior is confirmed on both counts, and the two escape routes the
PI flagged — extra prime ideals, and the primary-associate / Galois-conjugate freedom —
both provably fail. This is a new *blind* row of the `unified-barrier.md` split-or-blind
table, closing the entire higher-reciprocity route A1.

*Harness:* `work/higher_reciprocity.py` (sympy only to factor `N` / label `ω` / build
the per-ideal oracle — never inside a cheap observable; the cheap observables touch `N`
only through `N mod (small)`).

---

## 1. Why the question is not closed by W4 as stated

`hardness.md` Theorem 1 is explicit that it is proved for **quadratic** `χ`: Step 2 of
its proof uses "a factor `(f(a)|p)` is a character of `(ℤ/N)^×` only when it equals the
order-2 character `e_p`." For `m > 2` the relevant characters have order `m`, live in
`(ℤ[ζ_m]/N)^×`, and the rational prime `p | N` **no longer stays prime**: in `ℤ[ζ_m]` it
splits into `g = φ(m)/f` ideals of residue degree `f = \mathrm{ord}_m(p)`. So the
per-prime-*ideal* space the `m`-th symbol lives on has dimension `r_m(N) = Σ_{p|N} g`,
which **differs from `ω` and from `r_2(N)`** (the harness, Part R):

```
          N   ω   r_2 r_3 r_4 r_5 r_7
         105  3    3   4   4   3   3
        1155  4    4   5   5   7   5
       15015  5    5   7   7   8   8
      255255  6    6   8   9   9   9
```

The honest worry (the PI's): a theorem proved for the `ω`-dimensional quadratic space
`V(N)` says nothing a priori about these larger, `m`-dependent spaces. Maybe some `m`
reads a coordinate the quadratic symbol cannot. §§3–6 settle it.

## 2. The cheap object is a single character of `(ℤ[ζ_m]/N)^×`

Fix `m` coprime to `N`, `O_m = ℤ[ζ_m]`. For `α ∈ O_m` coprime to `N`, the `m`-th power
residue symbol
`(α/N)_m = ∏_{𝔭 | (N)} (α/𝔭)_m`, `(α/𝔭)_m = α^{(N𝔭−1)/m} \bmod 𝔭 ∈ μ_m`,
is a **character** `(O_m/N)^× → μ_m`. It is `poly(log N)`-computable **without factoring
`N`** by `m`-th power reciprocity: the Euclidean gcd-descent `(α/N)_m = (N/α)_m·R_m(α,N)`
runs exactly like the binary Jacobi algorithm in the Euclidean domains `ℤ[i]` (`m=4`),
`ℤ[ω]` (`m=3`), and by the general reciprocity law / norm-residue-symbol algorithms for
any `m` (Ireland–Rosen Ch. 9, 14; the power-residue symbol is in P — Caranay–Scheidler
and the Hilbert-symbol method). This is the exact analogue of "`(·|N)` is poly-time by
reciprocity," the one factor-sensitive primitive `hardness.md`'s model `M` already grants
in clause (iii). So `(·/N)_m` is genuinely a *cheap* character — the premise of A1 holds.

Note `(α/N)_m = ∏_{𝔭|N}(α/𝔭)_m` is the **all-ones functional** over the `r_m(N)`
coordinates `{(α/𝔭)_m}` — structurally identical to Jacobi `= ∏_{p|N}(·|p)`. The only
cheap character is the *total product*; isolating one factor `(·/𝔭)_m` names the prime
ideal `𝔭`, hence the prime `p` below it (§7). So **per `m`, rank `1`** — the direct
generalization of `rank-descent.md`. The real question is the *joint* family (§5).

## 3. The rational symbol is trivial — the cheap characters must leave `ℚ`

First, a clean sanity fact that kills the laziest hope (staying with rational arguments):

> **Fact (harness C1, machine-checked `m=3,4`).** For a *rational* integer `a` coprime
> to `N`, `(a/N)_m = 1`.

*Why.* `(a/N)_m = ∏_{p|N} ∏_{𝔭|p}(a/𝔭)_m`. For `p` **inert** or of residue degree `f`
with `m | (p^f−1)`: `(a/(p))_m = a^{(p^f−1)/m}` and `(p^f−1)/m` is a multiple of `p−1`
(e.g. `m=3`, `p≡2`: `(p²−1)/3 = (p−1)(p+1)/3`, `3|p+1`), so `= a^{(p−1)·k} ≡ 1`. For `p`
**split**, `p = 𝔭·\bar𝔭`, complex conjugation swaps the two primes and inverts roots of
unity, so `(a/𝔭)_m·(a/\bar𝔭)_m = ζ·ζ^{−1} = 1`. Every orbit contributes `1`. ∎

So the nontrivial cheap characters genuinely live over `ℤ[ζ_m]/N` and require Eisenstein/
Gaussian/cyclotomic arguments `α`. Good — the question is not vacuous. On to the joint
family.

## 4. Each `(·/N)_m` is rank 1 — but the per-ideal count `r_m(N)` ≠ `ω`

As in §2, for fixed `m` the cheap character space is `1`-dimensional (only the all-ones
product `(·/N)_m` is cheap; the `r_m(N)` individual `(·/𝔭)_m` need the ideals). This
reproduces W4 one `m` at a time. The *new* feature is that the hidden space now has
dimension `r_m(N) = Σ_{p|N} φ(m)/\mathrm{ord}_m(p)`, a **weighted prime count**. One
might hope: compute `r_m(N)` for enough `m` and linear-algebra out `ω = Σ_{p|N} 1`.

This fails twice over. (i) **`r_m(N)` is not cheaply available.** It is itself a
factor-count invariant — computing it needs `\mathrm{ord}_m(p)` for each `p|N`, i.e. the
splitting type of every prime factor, which is exactly the factoring you are trying to
avoid; a single cheap character value does **not** reveal `r_m(N)` (it reveals one root
of unity). (ii) Even granted all `r_m(N)`, recovering `ω` is the same count problem in a
different basis — no easier. So the "more prime ideals" the PI flagged is real but
**inert**: it enlarges the *hidden* space, not the *observable* one.

## 5. The decisive argument: reciprocity ⇒ congruence collapse ⇒ `ω`-blind, jointly

This is the uniform-in-`m` closure, and it is where the breach would have to appear.

> **Proposition (generalized rank bound).** **[bounded families only, audit 2026-11-30, checklist C13]** Let the observable be any `poly(log N)`-size
> family of cheap power-residue symbols `V(N) = ((α/N)_m)_{(m,α) ∈ S}`, `m ≤ poly(log N)`,
> `α` of norm `≤ poly(log N)`. Then there is a modulus `D` — determined by the
> *measurement scheme* `S`, independent of the magnitude of `N` — such that `V(N)` is a
> **function of `N mod D`**. Consequently `V` cannot compute `ω(N)` (nor `Ω`, nor
> `2^ω`), because `ω` is not a function of `N mod D` for any fixed `D`.

*Proof.* By `m`-th power reciprocity, `(α/N)_m = (N/α)_m · R_m(α,N)` where
- `(N/α)_m` depends only on `N \bmod α` — reduce the rational `N` modulo the **fixed**
  element `α ∈ O_m` (norm `≤ poly(log N)`) and evaluate a fixed finite symbol;
- the reciprocity correction `R_m(α,N)` is a root of unity determined by `α` and
  `N \bmod (1−ζ_m)^{c_m}`, a fixed power of `m` (the conductor of the law; for `m=2` this
  is the familiar `(−1)^{(a−1)(N−1)/4}`, a function of `N mod 4`).

Hence `(α/N)_m = Φ_{α,m}(N \bmod D_{α,m})` with `D_{α,m} = |\mathrm{Nm}(α)|·m^{O(1)}`.
Take `D = \mathrm{lcm}_{(m,α)∈S} D_{α,m}`; `V(N)` is a function of `N mod D`, and `D`
depends only on `S`, not on `N`'s size. For the final clause: for any fixed `D`, pick a
coprime residue `r ∈ (ℤ/D)^×`; by Dirichlet `r` contains a prime `q` (`ω=1`) and `r`
also equals `s·t·u \bmod D` for primes `s,t,u` (products of primes cover `(ℤ/D)^×`), so
there is an `N' = s t u` with `ω=3` and `N' ≡ q ≡ r (mod D)`. Then `V(N') = V(q)` while
`ω(N') ≠ ω(q)`. ∎

**Machine-checked collision (harness, Part A), magnitude-matched per `real-arith.md`:**

```
  probes:  m ∈ {2,3,4,5,7,11,13},  28 symbols over primes ℓ ≤ 199,  D has 113 bits
  N1 = 15590871102…069182237101   (420-bit PRIME)                ω = 1
  N2 = 19807183682…558895741      (420-bit = p·q·r, each ~140-bit) ω = 3
     factors ≈ {8.28e41, 1.28e42, 1.87e42}
  N1 ≡ N2 (mod D):                 True
  cheap-symbol vectors identical:  True      (all 28 symbols, all seven m)
  same bit length (magnitude-matched):  True
  ω differs:  1 vs 3
```

Two integers of the **same bit length** (so magnitude is controlled, not the signal),
same residue mod `D`, agree on **every** cheap higher-power-residue symbol across seven
moduli — yet have `ω = 1` and `ω = 3`. The joint family's rank (across the 28 symbols) is
large, but it is **congruence rank**, not `ω`-rank: all 28 coordinates are functions of
`N mod D`. The breach ("joint rank ≥ 2 that tracks `ω`") provably does not occur.

## 6. Both PI-flagged escape routes fail, for a reason

- **"More prime ideals / primary associates."** Enlarging the hidden space to `r_m(N)`
  does not enlarge the cheap space: the only cheap character is still the single all-ones
  product (§4), and `r_m(N)` is itself not cheaply computable (§4-i).
- **"Galois conjugates give new characters."** For `σ ∈ \mathrm{Gal}(ℚ(ζ_m)/ℚ)=(ℤ/m)^×`
  and rational `N`, `(σα/N)_m = σ\big((α/σ^{-1}N)_m\big) = σ\big((α/N)_m\big)`. So a
  conjugate argument gives only the `σ`-twist of the *same* functional — no new
  independent measurement, just another root-of-unity relabelling of one value. The
  primary-associate choice is a unit multiple, absorbed the same way.

Both routes are closed by the single fact that reciprocity turns `(α/N)_m` into a
function of `N mod (fixed)`.

## 7. Placement in `unified-barrier.md`: a new *blind* row

The result is the higher-reciprocity instance of the split-or-blind dichotomy. Adding to
the §0 table:

| prior note | mechanism X | its *blind* form | its *split* form |
|---|---|---|---|
| **higher-reciprocity.md** | cheap `m`-th power residue symbols `(·/N)_m`, all `m` | `(α/N)_m = (N/α)_m·R` **= a function of `N mod D`** (all-ones functional over the `r_m(N)` ideals) | isolating one `(·/𝔭)_m` = deciding `m`-th-power residuosity mod a single prime factor = **a split / factor** (the higher analogue of the quadratic-residuosity hardness behind Goldwasser–Micali) |

So higher reciprocity sits squarely in `𝒪_rep` (it uses only the reciprocity primitive
clause already granted) and is **blind** for the same reason Jacobi is: it is a
prime-symmetric aggregate (`N mod D`). It adds **no** new escape beyond the one the model
already concedes. The `m=2` row (`hardness.md` Thm 1) is now the first instance of a
family: *every* power-residue symbol is blind.

## 8. Reproduce

```
python3 work/higher_reciprocity.py
```
Parts: **[B]** validates the `m`-th power symbol against Euler's criterion (`idx=0` iff
`m`-th power) for `m=3,4,5,7`; **[C1]** confirms `(a/N)_m = 1` for rational `a`
(`m=3` Eisenstein, `m=4` Gaussian); **[R]** tabulates `r_m(N)` vs `ω`; **[A]** exhibits
the magnitude-matched `ω`-collision across 28 cheap symbols. All pass.

## 9. Idea #2 (A2, `ω` as a winding/index number): is it well-defined without primes?

The PI asked only whether the topological-index realization is *well-defined from `N`
alone*, not to settle it (that is its own thread). Short assessment, routed, not closed:

The **order-of-vanishing** realizations (A2b Iwasawa/Alexander polynomial, A2c Levinson
bound-state count) read `ω = #components of \mathrm{Spec}(ℤ/N)` — but "number of
components" **is** the prime list: writing the Iwasawa module / the link / the potential
requires the decomposition of `N` into its primes, so these are *prime-indexed by
construction* — the pincer's outer jaw (`classgroup.md` §3.3), not a new door. The
**rotation-number** realization (A2a) is the only one that might be writable from `N`
alone: a cheap `N`-family of interval maps (Gauss/continued-fraction transfer operator,
or a Farey/Stern–Brocot map seeded by `N mod` small). Here the honest obstruction is W2
in disguise: such a map's rotation number is a continuous functional of the *seed*, which
is either `log N`-magnitude (⇒ `S=F(log N)`, `real-arith.md` barrier 1) or `N mod M`
(⇒ congruence, this note's §5). For a rotation number to equal the **quantized** value
`ω` while depending only on cheap data, it must be a *discontinuous* functional of that
cheap data — and no construction is known that is simultaneously (i) writable from `N`
alone, (ii) discontinuous enough to read a quantized `ω`, and (iii) not secretly
prime-indexed. **Tentative verdict: not known to be well-defined from `N` without
prime-indexing**; A2a is the one sub-case worth a dedicated experiment (which `N`-family
of maps), and A2b/A2c are already closed by the pincer. Recommend A2a as a separate
worker; do not re-spend on A2b/A2c.

## 10. Verdict and what this closes

- **A1 is closed, negatively and cleanly.** W4 / `hardness.md` Thm 1 upgrades from
  *quadratic characters* to *all power-residue characters of every modulus `m`*: each is
  rank 1, and the joint family is a function of `N mod D` hence `ω`-blind. The entire
  higher-reciprocity / cyclotomic-character route for reading `ω` is retired.
- **The crux restated** (dedup anchor for future "try field `K`" ideas): *any* symbol
  computed by a **reciprocity** law is, by the law itself, a function of `N` modulo a
  fixed conductor — the residue-swapping engine (`reciprocity.md`'s crux) can only lower
  a second parameter, never resolve `N` into its prime count. Reciprocity buys exactly
  one functional per modulus and all of them are congruence data.
- **Still open, unchanged** (not touched here): the bare counting-oracle separation
  (`oracle-separation.md`), and whether a *non-reciprocity* primitive outside `𝒪_rep`
  exists at all (A2a's rotation number is the live candidate shape).

**Prior art:** Eisenstein (cubic reciprocity, 1844), Gauss (quartic/biquadratic),
Kummer–Hilbert (general `m`-th power/norm-residue symbols), Ireland–Rosen *A Classical
Introduction to Modern Number Theory* Ch. 9 & 14, Caranay–Scheidler (poly-time power
residue symbol), Goldwasser–Micali (quadratic-residuosity hardness). Internal:
`hardness.md` Thm 1 (W4), `rank-descent.md`, `reciprocity.md` Thm 1, `unified-barrier.md`
(split-or-blind), `classgroup.md` §3.3 (prime-indexing pincer), `real-arith.md` barrier 1.
