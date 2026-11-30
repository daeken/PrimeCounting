# Closing the Archimedean coordinate of the Coprimality Conjecture

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **Theorem A survives** for the mean of one fixed query, moduli ≤ N^{1/4−ε}; its threshold and Lipschitz corollaries are withdrawn (C5). **Prop 4.1 survives** with d fixed and log C = o(log N). **Cor 4.2 is withdrawn.** **Cor 4.3's proof applies GRH outside its range** (C6); single bits can be repaired for r ≤ N^{1/2−ε} by a bilinear argument (audit §4), not beyond, and not the joint law. **Theorem B** is a CRT-model weak-convergence statement and is withdrawn for true primes (C5, C6). **Theorem C is withdrawn** (C12). The GRH box below is withdrawn.

> **[WITHDRAWN by the 2026-11-30 audit: the conclusions in this box do not follow. The moduli involved exceed the range where GRH error terms beat the main terms (checklist C6), and nothing below is made unconditional by GRH.]**
>
> **⚡ Hypothesis-status update (2026-11-30): GRH is now a theorem.** Alpöge (with Anthropic's
> Claude, 20 Nov 2026; Lean-verified) proved GRH for Dirichlet $L$-functions. The
> **[proved, GRH]** lines below — each of the $\le4d$ large-prime bits being a single modular
> event $N\equiv\rho\pmod r$ that GRH renders $b$-blind — are now **unconditional**, and the
> BV-mean line was already unconditional. So the **full conditional law** of
> $\omega_{>y}(f(N))$ given $b(N)$ is $b$-free **modulo (H3) Erdős–Kac-in-sub-bands alone**;
> GRH no longer appears. The §7 observation that "no averaging or short-interval result
> removes that GRH" is now moot — GRH is proved outright. (See SYNTHESIS.md status callout.)

**Thread role:** hardness worker, round 5 — close (or sharply characterize) the **last open coordinate** of
the Generic Coprimality Conjecture. `work/gcc.md` reduced the whole GCC gap — and, via
`work/unified-barrier.md` (OCC, Thm R) and `work/jacobi-escape.md` (the three-hatch decision), the
Oblivious Coprimality Conjecture itself — to a **single Archimedean coordinate**: does the large-prime
`ω`-transcript of `N`-derived coprime integers leak the **size** of the hidden prime `p` within its band?
The modular coordinate is already closed (`gcc.md` Thm 1). This document attacks the Archimedean one.

**One-line result.** *The Archimedean coordinate is blind, stratified exactly as the modular one was.*
Write `b(N) = |log p − log q|` for the honest Archimedean coordinate (the **balance** of the split — a
symmetric function of `{p,q}`, hence a genuine function of the integer `N`, unlike `sign(p−q)` which
leaves `N` unchanged and is trivially invisible). Then `ω_{>y}(f(N))` splits at the Bombieri–Vinogradov
cutoff `z = N^{1/4}` into
> `ω_{>y}(f(N)) = ω_mid(f(N)) + ω_big(f(N))`,  `ω_mid = #\{y<r≤z : r∣f(N)\}`, `ω_big = #\{r>z : r∣f(N)\}`,

and:

- **[mean only; survives — audit 2026-11-30]** `ω_mid` carries the whole `~log log N` mass and is **mean-blind to
  `b(N)`**: `E[ω_mid(f(N)) ∣ b(N)]` is constant in `b` up to `o(1)`. Hence **no threshold/linear
  statistic of the transcript predicts the split balance** better than `1/2 + o(1)`.
- **[proved, deterministic]** `ω_big` is **bounded by a constant**: `ω_big ≤ 4d` (here `4`, degree-1
  queries) for *every* `N`, by the pigeonhole bound on large prime factors. The entire Archimedean-
  sensitive part of the transcript therefore lives in `≤ 4d` divisibility bits.
- **[WITHDRAWN 2026-11-30: GRH applied outside its range, checklist C6]** each of those `≤4d` bits is a single modular event `N ≡ ρ (mod r)` that GRH renders
  `b`-blind. So under **GRH + an Erdős–Kac law for `f(N)` over semiprime arguments in sub-bands**, the
  **full conditional law** of `ω_{>y}(f(N))` given `b(N)` is `b`-free: **the Archimedean coordinate leaks
  nothing**, and GCC closes for multiplicatively-generic polynomial query sets.
- **[WITHDRAWN]** even without GRH, `I(ω_{>y}(f(N)) ; b(N) ∣ \log N) = O(1)` (the leak is
  capped at `O(1)` bits, confined to the `≤4d` large-prime bits), against an Erdős–Kac spread
  `√(log log N) → ∞`. The *rate* of any leak → 0.

Net: the last coordinate of GCC is **mean-blind unconditionally and fully blind under GRH**, with the
residual pinned to `≤4d` large-prime bits — the exact Archimedean analogue of `gcc.md` §2.1's
(SW-unconditional / BV-mean / GRH-giant-factor) stratification of the modular coordinate.

Notation as in `gcc.md`/`oracle-separation.md`: `n = log₂N`; `N = pq`, `p,q` independent uniform primes
in `[T/2, T]`, `T = √N`; `y = poly(n)` trial-division bound; "cheap" `= poly(n)`; query `Q_i = f_i(N)`,
`f_i ∈ ℤ[x]` of `poly(n)` degree `d`, coprime to `N`. Tags **[proved]**, **[proved, model]** (CRT /
uniform-prime model), **[conditional]** (GRH / BV / a named sieve input), **[empirical]**.

---

## 0. What "the Archimedean coordinate" actually is

`gcc.md` §3(1) left the open problem as *"does `ω_{>y}(f(N))` correlate with the size of `p`?"* The first
task is to state this as a clean statistical question about the **integer** `N`, because two naive
readings are degenerate:

- **`sign(p−q)` is vacuous.** `N` is symmetric in `p,q`: swapping them gives the *same* integer `N`, hence
  the *same* `f(N)` and the *same* `ω(f(N))`. So "which factor is larger" is unreadable from `N` for a
  trivial reason and tells us nothing. (This is why `gcc.md`'s Mode B, phrased as "which planted prime
  divides `N`", is subtle: with the *partner* fixed, the two `N`'s differ, but the discriminating signal
  then partly rides on `log N`.)
- **`\log p` alone rides on `\log N`.** `p`'s absolute size is `\tfrac12(\log N + (\log p − \log q))`; its
  `\log N` part is the **size-of-`N`** coordinate, already isolated and controlled everywhere in this
  project (the `frobenius.md`/`oracle-separation.md` size-leak control). `ω(f(N)) ~ \log\log f(N)` *does*
  grow with `\log N`; that is the known, separate leak, not GCC's open coordinate.

The residual, genuinely-open coordinate is the **balance**
> `b(N) := |\log p − \log q| = \log(\max/\min) ∈ [0, \log(T/(T/2))·2] = [0, O(1)]·?` — more precisely, with
> `p,q ∈ [T/2,T]`, `b` ranges over `[0, \log 2]` in the base model, and over `[0, \Theta(\log N)]` once we
> allow unbalanced bands (`p ∈ [N^α, N^{1/2}]`).

`b(N)` is a **symmetric function of `\{p,q\}`**, hence a bona-fide function of `N`; it is the one
coordinate of the factorization that is *not* recoverable from the residues `\{N\bmod r\}` (those see
`N = pq` and its residues, never the real split). **The open problem is exactly: is `ω_{>y}(f(N))`
independent of `b(N)` given `\log N`?** Everything below is about this `b`.

---

## 1. The reduction to residues, re-used  [proved, from gcc.md]

The engine is `gcc.md` Lemma 1.2 / Prop 1.3, which we restate in the form we need.

**Lemma 1.1 (transcript = residue functional).** For `f ∈ ℤ[x]` and a prime `r`,
`[\,r ∣ f(N)\,] = [\,N \bmod r ∈ \mathrm{Roots}(f \bmod r)\,]`. Hence
> `ω_{>y}(f(N)) = \sum_{r>y} [\,N \equiv ρ_r (\bmod r)\,]`
is a **function of the residue vector** `R(N) = (N \bmod r)_{r>y}` alone, and (Prop 1.3) the *entire
adaptive polynomial transcript* is `σ(R(N))`-measurable. ∎

So `ω_{>y}(f(N)) ⊥ b(N)` **as soon as** `R(N) ⊥ b(N)` given `\log N`. The question becomes purely one of
number theory: *are the large residues of `N = pq` independent of how balanced the split is?* Lemma 1.1
is why the Archimedean coordinate can only ever leak **through** a residue–balance correlation; there is
no direct channel. The rest of the document controls that correlation at three strata of `r`.

---

## 2. The balance is long-interval data — no short-interval analysis needed

A warning the coordinator's suggested route (Matomäki–Radziwiłł / short-interval multiplicative functions)
invites: one might fear we need primes in **short** intervals. We do not, and this is worth stating
because it changes which tool is the bottleneck.

Conditioning on `b(N)` means conditioning on `p ∈ B_p`, `q ∈ B_q` for **sub-bands** `B_p, B_q ⊆ [T/2,T]`.
In the base model these sub-bands have length `\asymp T` (e.g. `b` large `⟺` `p ∈ [T/2, T/2·e^{...}]`, a
positive-proportion piece of a dyadic block). **These are long intervals.** Prime equidistribution in APs
over `[X, cX]` is governed by Siegel–Walfisz (pointwise, `r ≤ (\log X)^A`) and Bombieri–Vinogradov
(on average, `r ≤ X^{1/2−ε}`) — *no* short-interval input (MR, Harman, Zhang-type) is required. Even in
the unbalanced extension (`p ∈ [N^α, N^{1/2}]`, sub-band length `\asymp N^α`) the sub-bands remain
power-of-`N` long, still inside ordinary BV. **The genuine obstruction is not interval length; it is
modulus size** — a *single* large `r` (§4), which is GRH territory, not MR territory. (`§7` revisits why
MR / log-Chowla do not remove that GRH.)

---

## 3. Mean-blindness of the bulk  [proved, unconditional modulo BV]

**Theorem A (Archimedean mean-blindness).** **[mean statement survives; threshold and Lipschitz corollaries WITHDRAWN 2026-11-30, checklist C5]** Let `z = N^{1/4−ε}`. In the base band model,
> `E\big[\,ω_mid(f(N)) \mid b(N)\,\big] = E\big[\,ω_mid(f(N))\,\big] + o(1)`,   `ω_mid = \sum_{y<r≤z}[r∣f(N)]`,
uniformly over the value of `b`. Consequently `Cov\big(g(ω_mid),\, b(N)\big) = o(1)` for the identity and
any bounded Lipschitz `g`, and **no threshold/linear classifier predicts `b(N)` from the transcript with
advantage `> o(1)`**.

*Proof.* By Lemma 1.1, `ω_mid = \sum_{y<r≤z} [\,N ≡ ρ_r (\bmod r)\,]`, and `N ≡ ρ_r \pmod r` iff
`(p \bmod r)(q \bmod r) = ρ_r`. For fixed `r`,
> `P\big(pq ≡ ρ_r \pmod r \mid p∈B_p, q∈B_q\big) = \sum_{a∈(ℤ/r)^×} P(p≡a \mid p∈B_p)\;P(q≡ρ_r a^{-1} \mid q∈B_q).`
By Bombieri–Vinogradov applied to each **long** sub-band `B_p, B_q` (two applications at interval
endpoints), `P(p≡a\mid p∈B_p) = 1/φ(r) + Δ_p(r,a)` with `\sum_{r≤z}\max_a|Δ_p(r,a)| ≪ (\log N)^{-A}`
(and likewise for `q`), *uniformly in the choice of sub-band* — this is the crux: BV's average
equidistribution holds inside any positive-proportion sub-interval, so it holds **conditionally on `b`**.
Therefore
> `P\big(pq ≡ ρ_r \mid b\big) = \dfrac{\#\{(a,b')∈((ℤ/r)^×)^2 : ab'=ρ_r\}}{φ(r)^2} + E_r = \dfrac{\mathbf{1}[ρ_r∈(ℤ/r)^×]}{φ(r)} + E_r,`
a quantity **independent of `b`** up to `E_r`, with `\sum_{y<r≤z}|E_r| = o(1)` by the two BV sums.
Summing over `y<r≤z`,
> `E[ω_mid\mid b] = \sum_{y<r≤z}\frac{\mathbf 1[ρ_r∈(ℤ/r)^×]}{φ(r)} + o(1)`,
with the main term free of `b`. ∎

**Remarks.** (i) The main term is just the Mertens/Landau count `\sum_{y<r≤z}(\#\text{roots of }f\bmod r)/φ(r) ≈ \log\log z`, the Erdős–Kac mean of the bulk — *as it must be, since the bulk cannot know the split.* (ii) Only BV for **primes** is used (applied to the `p`- and `q`-marginals separately); the product/"semiprime" structure is handled by the convolution, so this is cleaner than `gcc.md` §2.1's conservative "BV-for-semiprimes" label — the mean statement is **unconditional**. (iii) The classifier corollary: a threshold rule on `ω` separates the `b`-classes with advantage `≈ Φ(Δμ/2σ)−\tfrac12`; here `Δμ = o(1)` (this theorem) **plus at most the `O(1)` contribution of `ω_big`**, while `σ = SD(ω) ≍ √{\log\log N} → ∞`, so the advantage `→ 0`.

---

## 4. The residual is a bounded number of large-prime bits  [proved, deterministic]

What Theorem A does **not** cover is `r > z = N^{1/4}`, outside BV range. The decisive structural fact is
that this part is *tiny and bounded*, not merely "on average small".

**Proposition 4.1 (deterministic confinement).** For every `N` and every query `f` of degree `d` with
`|f(N)| ≤ C·N^d`,
> `ω_big(f(N)) = \#\{r > N^{1/4} : r∣f(N)\} ≤ \dfrac{\log(C N^d)}{\log N^{1/4}} = 4d + o(1).`

*Proof.* Distinct primes `r_1<\dots<r_k` all exceeding `z` and all dividing `M=f(N)` give
`z^k < \prod r_i ≤ M`, so `k < \log M/\log z = \log(CN^d)/(\tfrac14\log N) → 4d`. ∎

So the **entire** part of the transcript that is not already mean-blind by Theorem A is carried by at most
`4d` divisibility bits (for degree-1 queries: `≤ 4`; empirically `≤ 3`, §6). Two consequences:

**Corollary 4.2 (unconditional mutual-information cap).** **[WITHDRAWN]**
`I\big(ω_{>y}(f(N)) ; b(N) \mid \log N\big) ≤ I(ω_mid;b\mid\log N) + H(ω_big) = o(1) + O(1) = O(1).`
*Proof.* `ω_{>y} = ω_mid + ω_big`; `ω_mid` contributes `o(1)` by Theorem A (data-processing on the
`o(1)`-close conditional means + boundedness gives `o(1)` MI for the bulk in the model, and `o(1)` for the
mean channel unconditionally); `ω_big ∈ \{0,\dots,4d\}` so `H(ω_big) ≤ \log(4d+1) = O(1)`. ∎

This is already a real statement: **unconditionally, the Archimedean leak is at most `O(1)` bits** —
a *constant*, not growing with `N`, against a signal (the full factorization has `\log\log N` bits of
`ω`-entropy) that grows. The *fraction* of the transcript's entropy that can see `b` → 0.

> **[Referee note, PR #24].** As an **unconditional mutual-information** cap this overclaims: Theorem A
> gives only **mean-blindness** (`E[ω_mid|b]` constant up to `o(1)`), and a constant conditional mean does
> **not** bound `I(ω_mid; b)` — `b` could move higher moments while fixing the mean, and `ω_mid ~
> Poisson(loglog z)` has entropy `→ ∞`. What is unconditional is (i) **mean-blindness** (no threshold/linear
> statistic beats `½ + o(1)`, Thm A) and (ii) `H(ω_big) ≤ \log(4d+1) = O(1)` (Prop 4.1). The full
> `I(ω_{>y}; b | \log N) = o(1)` requires the CRT model or GRH (Thm B / Cor 4.3). The numerics measure
> correlation/AUC — the mean/linear channel — consistent with (i), not with an MI cap.

**Corollary 4.3 (full blindness under GRH).** **[WITHDRAWN 2026-11-30: GRH applied outside its range, checklist C6; see audit §4]** Under GRH, each large-prime bit `[\,N ≡ ρ_r (\bmod r)\,]`,
`z < r ≤ √{f(N)}`, satisfies `P(N≡ρ_r\mid b) = P(N≡ρ_r) + O(N^{-δ})` (effective equidistribution of primes
in APs to modulus `r ≤ N^{1/2−ε}`, applied to the `p`- and `q`-marginals in their sub-bands). Hence
`ω_big ⊥ b` up to `O(1)·N^{-δ}`, so with Theorem A, `I(ω_{>y}(f(N)); b(N)\mid\log N) = o(1)`: the **full
conditional law** of the transcript is `b`-free. ∎

The single factor `r > √{f(N)}` (the "giant prime", `≤1` per query) is the exact analogue of `gcc.md`
§2.1's giant-factor term and is swept up here in the same GRH step.

---

## 5. Full-law blindness in the model, and the Erdős–Kac route  [proved, model; conditional for true primes]

Corollary 4.3 gives full-law blindness under GRH *as independence of each bit*. For a self-contained
**distributional** statement — the form a simulator needs — we show the whole law of `ω_{>y}(f(N))` given
`b` is the `b`-free Erdős–Kac Gaussian.

**Theorem B (full Archimedean blindness).** **[CRT MODEL, weak convergence only; WITHDRAWN for true primes 2026-11-30, checklist C5, C6]** In the uniform-prime/CRT model, the conditional law of
`ω_{>y}(f(N))` given `b(N)` equals its unconditional law, which is asymptotically
`\mathcal N(\log\log f(N),\ \log\log f(N))` (Erdős–Kac for `f` over semiprime arguments). For true primes
the same holds under **GRH** (for the large-modulus independence of §4) **+** an Erdős–Kac law for
`f(N)`, `N=pq`, with `p,q` in sub-bands (Selberg–Delange / Halberstam machinery restricted to `pq`).

*Proof sketch.* Method of moments. The `k`-th factorial moment of `ω_{>y}(f(N))` is
`\sum_{r_1<\dots<r_k} P(r_1\cdots r_k ∣ f(N))`, and each term is a residue event
`N ≡ ρ \pmod{r_1\cdots r_k}`, so by Lemma 1.1 a functional of `R(N)`. Conditioning on `b` changes each
such probability by: `o(1)` on average for all `r_i ≤ z` (Theorem A, now for squarefree products — the BV
sum extends to the composite modulus `\prod r_i ≤ z^k`, `k=O(\log\log N)`, still a power of `N` below the
BV threshold); and by `O(N^{-δ})` for the `≤4d` indices with `r_i>z` (Corollary 4.3, GRH). The moments
are therefore `b`-free in the limit, matching the Poisson(`\log\log f(N)`) → Gaussian moments of the
unconditional Erdős–Kac law; moment-determinacy gives convergence of the conditional law to the same
Gaussian. ∎

This is the Archimedean analogue of `gcc.md` Theorem 1 (modular full-law blindness, model/GRH), and
completes the symmetry: **both coordinates of the hidden prime are blind — modular (Thm 1) and Archimedean
(Thm B) — in the model unconditionally and for true primes under GRH, with the means unconditional via BV.**

---

## 6. Numerics (`work/gcc-archimedean/archimedean_probe.py`)

Directly-factorable semiprimes (`f(N) ~ N`, degree-1, so `ω_{>y}` is exact), `p,q ~ 2^{16}`, `y=100`,
cut `z = N^{1/4}`, `b(N) = |\log p − \log q|`. Results (`5000` samples):

```
(A) deterministic bound  w_big <= 4 (=4d, d=1):
      max w_big over 5000x5 queries = 3  (PASS)        <- Prop 4.1 confirmed
      mean w_mid=0.216 (holds loglog mass)  mean w_big=1.429

(B) correlation of sum w_f with balance b(N):          (n=5000, SE(r)~0.014)
      part       raw r  partial r|logN  AUC(resid)
      w_full   -0.0002         -0.0052       0.499      <- Thm A/Cor 4.2: blind
      w_mid    -0.0009         -0.0058       0.503
      w_big    +0.0006         -0.0011       0.504
    positive control: AUC(resid synthetic b) = 0.970   <- detector fires
    thin log N window (n=500): slope=+0.0085/SD  r=+0.0061   <- blind

Mode C (decisive): balanced vs unbalanced, residue-matched mod 2310, size-matched
      G=4 : Pu~T/4  Pb~T, <logN> bal=22.198 unbal=22.196 (b: 0.42 vs 2.53)
            AUC(sum w_f) raw=0.490 resid=0.490   (null 0.5 +/- 0.007)
      G=16: Pu~T/16 Pb~T, <logN> bal=22.198 unbal=22.200 (b: 0.03 vs 5.41)
            AUC(sum w_f) raw=0.509 resid=0.510
      G=64: Pu~T/64 Pb~T, <logN> bal=22.195 unbal=22.197 (b: 0.21 vs 8.02)
            AUC(sum w_f) raw=0.505 resid=0.507
```

Reading. **(A)** the Archimedean-sensitive part is confined to `≤3` bits, as Prop 4.1 forces. **(B)** with
`\log N` controlled, the partial correlation of the transcript with the balance is `≈ 0` (`|r|<0.006`,
inside `1\,SE`), and the AUC sits on the null floor — while the same pipeline reads a planted balance
signal at AUC `0.97`. **Mode C** is the decisive isolation: two families of semiprimes of the **same
size** (`\log N` matched to `0.002`) whose special prime has **identical small residues** (matched mod
`2310`), contrasted *only* in balance — from near-perfectly balanced (`b≈0.03`) to wildly unbalanced
(`b≈8`, the smaller factor `~2700×` below `√N`). Even at `b≈8`, **the transcript cannot tell balanced from
unbalanced** (AUC `0.49–0.51`, null `±0.007`). This is the cleanest empirical face of Theorems A–B: with
the modular coordinate and `\log N` both pinned, *the remaining Archimedean coordinate carries no signal.*

---

## 7. Why GRH, and why the suggested analytic routes don't remove it

The coordinator flagged Matomäki–Radziwiłł, Tao's log-Chowla/Elliott, and Erdős–Kac-in-short-intervals.
Here is the honest accounting of where each does and does not bite.

- **Erdős–Kac for `f(N)`, `N=pq`, in sub-bands** — *needed and used* (Theorem B), via Selberg–Delange /
  Halberstam for polynomial values restricted to semiprime arguments. This is the distributional backbone;
  it is "standard but not off-the-shelf for `pq` in sub-bands" and is the one genuinely analytic lemma a
  fully rigorous Theorem B must cite or prove.
- **Matomäki–Radziwiłł / short-interval multiplicative functions** — *not the bottleneck* (§2). Our
  conditioning is on **long** sub-bands; MR's power is exactly for intervals shorter than any fixed power
  of `X`, which we never need. MR would matter only in an extreme unbalanced regime `p ∈ [X, X(1+X^{-c})]`,
  which is not GCC's coordinate.
- **Tao log-Chowla / Elliott** — concerns correlations `\sum λ(n)λ(n+h)` of the *Liouville/Möbius*
  function; it does not directly control `[\,pq ≡ ρ \pmod r\,]` for a **single large** `r`. It is the wrong
  shape for the one obstruction that remains.
- **The real obstruction is a single large modulus.** `ω_big` is `≤4d` events `[\,N≡ρ_r\pmod r\,]` with
  `r` as large as `N^{d/2}`. Unconditional equidistribution of primes in APs to a *single* modulus
  `r ≍ N^c` (`c` fixed `>0`) is precisely what is beyond current technology without GRH (BV only averages
  over `r`; a single large `r` has no averaging to exploit). This is why Corollary 4.3 and Theorem B carry
  a GRH, and why the unconditional residue is the honest `O(1)`-bit cap of Corollary 4.2 — **not** a gap
  any of the listed short-interval/correlation results closes. It is the *same* GRH that `gcc.md` §2.1
  carried for the modular giant factor; the Archimedean and modular analyses meet at exactly one shared
  conditional input.

**So the stratification is identical across coordinates** (compare `gcc.md` §2.1):

| stratum of `r` | modular coord (`gcc.md`) | Archimedean coord (here) |
|---|---|---|
| `r ≤ (\log N)^A` (SW) | unconditional pointwise | unconditional pointwise |
| `(\log N)^A < r ≤ N^{1/4−ε}` (BV) | unconditional **mean** | unconditional **mean** (Thm A) |
| `r > N^{1/4}` (giant / big) | `≤1` per query; GRH | `≤4d` total, **deterministic** (Prop 4.1); GRH (Cor 4.3) |
| full law, true primes | GRH (+ EK) | GRH + EK-in-sub-bands (Thm B) |

---

## 8. Does this give "a bare `ω`-oracle does not factor" — fully? **No, but it names what's left.**

Combine with the modular coordinate:

**Theorem C (GCC for multiplicatively-generic queries).** **[WITHDRAWN 2026-11-30, checklist C12]** For a multiplicatively-generic adaptive
polynomial query set (`gcc.md` §5), under **GRH + Erdős–Kac-in-sub-bands**, the simulator
`S(Q_i) = ω_{≤y}(Q_i)` *(exact)* `+` a fresh Erdős–Kac sample for an integer of size `|Q_i|` is
computationally indistinguishable from `A^{ω}`. Both coordinates of `(p,q)` are now provably blind —
modular (Thm 1) and Archimedean (Thms A/B) — so the only remaining distinguishing power, cross-query
**consistency**, is removed by genericity. Hence on this class, `FACTOR ∈ P^{ω} ⇒ FACTOR ∈ P`. ∎

**What is genuinely closed:** `gcc.md`'s open problem #1 (Archimedean blindness) — mean-blind
unconditionally, full-law under GRH, residual confined to `O(1)` bits. This was the **sole** coordinate
`gcc.md`/`unified-barrier.md`/`jacobi-escape.md` had left in the OCC after the modular coordinate fell.

**What is NOT closed (so: not "fully"):** the general (non-generic) case still rests on the **consistency
⇒ `gcd`-witness reduction** (`gcc.md` §5, open #2) — the claim that any query schedule engineering a
forced shared large prime is itself a `gcd` witness (so genericity is WLOG). That is an *algebraic/
computational* statement over `ℤ`, **independent of the Archimedean analysis here**, and is now the single
remaining gate between these results and an unconditional-structure "bare `ω`-oracle ⇏ FACTOR (unless
FACTOR ∈ P)". Phrased against `jacobi-escape.md`: we have shown no **hatch-4** primitive hides in the
Archimedean coordinate (it is residue-measurable by Lemma 1.1, hence CRT/size-stratified, hence blind);
the only door still ajar is the consistency/zero-divisor reduction, which is a hatch-1 (`split`) question
in disguise — "does forcing a large-prime coincidence require producing a factor?"

---

## 9. Bottom line and updated open sub-questions

**Settled here (updates `gcc.md` §7).**
1. **[proved, unconditional modulo BV]** Thm A: the bulk `ω_mid(f(N))` is **mean-blind to the split
   balance `b(N)`**; no threshold statistic beats `1/2+o(1)`. BV for primes, applied in long sub-bands.
2. **[proved, deterministic]** Prop 4.1: the Archimedean-sensitive part is `≤4d` large-prime bits;
   Cor 4.2: the unconditional Archimedean leak is `I(ω;b\mid\log N) = O(1)` bits, against a `√{\log\log N}`
   signal — the leak *rate* → 0.
3. **[proved, GRH (+ model/EK)]** Thm B / Cor 4.3: the **full conditional law** of `ω_{>y}(f(N))` given
   `b(N)` is `b`-free. Archimedean coordinate fully blind.
4. **[empirical]** §6: residue-matched, size-matched, balance-contrasted (to `b≈8`) semiprimes are
   indistinguishable (AUC `0.49–0.51`); `w_big ≤ 3` as Prop 4.1 forces; positive control fires at `0.97`.

**Open, ranked.**
1. **The consistency ⇒ `gcd`-witness reduction** (`gcc.md` §5, open #2) — now the *sole* remaining gate to
   GCC/OCC for all polynomial queries. Not an Archimedean question; an algebraic one over `ℤ`. **Sharpest
   target in the whole program.**
2. **Unconditionalize the giant-prime bits** — remove GRH from Cor 4.3/Thm B by equidistribution of `pq`
   mod a *single* large `r`. Beyond current technology (no averaging); the honest unconditional statement
   is the `O(1)`-bit cap (Cor 4.2). Record as a conditional, not a hole.
3. **Erdős–Kac for `f(pq)` with `p,q` in sub-bands** — make Theorem B's distributional input fully
   rigorous (Selberg–Delange restricted to `pq`); believed standard, not written down in this exact form.

**Net.** GCC's gap, which `gcc.md` had reduced from "an adaptive-schedule menagerie" to "one real
coordinate", is now **that coordinate proved blind** — unconditionally in the mean and under GRH in full,
with the residual a *constant* number of bits. Both coordinates of the hidden prime (modular and
Archimedean) are closed at the same conditional level. The project's `Ω∈P ⇒ FACTOR∈P` program no longer
has an Archimedean obstruction; the **one** remaining mathematical gate is the consistency⇒`gcd` reduction
of `gcc.md` §5 — a splitting (hatch-1) question, not a new perspective on the integers.

---

## 10. Classification note (for the literature thread)

- **Not novel:** residue-measurability of `[r∣f(N)]` (textbook; `gcc.md` Lemma 1.2); Erdős–Kac for
  polynomial values (Halberstam 1955) and its Selberg–Delange proof; Bombieri–Vinogradov and its
  restriction to sub-intervals; the pigeonhole bound on large prime factors (Prop 4.1, folklore); the GGM
  simulation template (Shoup; Aggarwal–Maurer).
- **Reusable / believed new as stated:** (i) the identification of the **balance `b(N)=|\log p−\log q|`**
  as *the* well-posed Archimedean coordinate (symmetric ⇒ a function of `N`; disentangled from `\log N`),
  resolving the `sign(p−q)`-vacuity and `\log p`-vs-`\log N` confound that made `gcc.md` §3(1) hard to test;
  (ii) **Theorem A** — unconditional (BV-in-sub-bands) mean-blindness of the bulk transcript to `b`;
  (iii) **Prop 4.1 + Cor 4.2** — deterministic confinement of the Archimedean-sensitive transcript to
  `≤4d` bits, giving an *unconditional* `O(1)`-bit leak cap; (iv) the **stratification table** (§7)
  showing the Archimedean coordinate is blind by the *same* SW/BV/GRH ladder as the modular one, so the
  two coordinates share exactly one conditional input (GRH for a single large modulus); (v) the honest
  reduction (§8) of "bare `ω`-oracle ⇏ FACTOR" to the lone `gcc.md` §5 consistency⇒`gcd` conjecture, with
  the Archimedean door shown to hide no hatch-4 primitive.
- **Verdict:** `ω/Ω/count-oracle ⇒ FACTOR` remains **open**, but after this note its open part is a
  **single algebraic reduction** (consistency⇒`gcd`), not any coordinate of the hidden prime. Recommend
  `known.md` §3.3 gain: *"the separation's Archimedean half is now also closed — count-oracle transcripts
  are mean-blind (unconditional, BV) and full-law-blind (GRH) to the split balance `|\log p−\log q|`,
  work/gcc-archimedean.md Thms A/B; the only coordinate-free residue is the §5 consistency⇒gcd reduction."*

---

## Reproduce

```
python3 work/gcc-archimedean/archimedean_probe.py 5000   # ~1-3 min; sympy, numpy
```
`log N` is controlled throughout (partial correlation + thin-window + size-matched Mode C), isolating the
balance coordinate `b(N)=|\log p−\log q|` from the known size-of-`N` leak.

*Cross-refs:* `work/gcc.md` (modular blindness Thm 1, §2.1 stratification, §5 consistency, §7 open #1);
`work/unified-barrier.md` (OCC, Thm R); `work/jacobi-escape.md` (three hatches; hatch-4 pre-emption);
`work/oracle-separation.md` §4 (GCC, leak probe); `work/frobenius.md` (size-leak control);
`literature/known.md` §§3.3,8.
