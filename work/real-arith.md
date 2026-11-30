# Real, integer, and log-precision arithmetic over Z, R — does leaving Z/N open a door to ω(N)?

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). **Lemma 0 is false** (C1: O(n) bits of log N recover N), so §2.1's "log door is shut" and §4's "every factor-free scalar is magnitude, trial division or density N⁻¹" are withdrawn. §2.2's claim is withdrawn as a barrier (C3: residues and floor sums up to K ≈ 0.7n determine N). The §1 experiments stand within their scope (13 features plus a size control, 192 and 240 bits), including the θ₃ size-leak correction.
>
> **Note 2026-11-30.** Two restricted replacements for Lemma 0 have been proposed, both unreviewed sketches: [`ideas/rerun-wildcard.md`](../ideas/rerun-wildcard.md) W3 (Pfaffian or o-minimal formulas in x = log N cannot decide SEMIPRIME, because 1[Ω(N) ≤ 2] changes value about 2^n·log n/n times per bit window) and [`ideas/rerun-analytic.md`](../ideas/rerun-analytic.md) A1 (fixed linear combinations of Dirichlet-series values need (number of twists) × (height) ≳ N). Neither says anything about bit-level computation on log N. See [`ideas/rerun-merged.md`](../ideas/rerun-merged.md) §4.

**Thread:** "Try real and log-precision arithmetic over Z" (round-2 worker)
**Mandate:** Round 1 showed that computations *in Z/N* see ω only through CRT, so they are either ω-blind or they factor. The hope for round 2: step *outside* Z/N into **Z, R, and log N** — arithmetic over Z with poly-size numbers (polynomials at N, gcds of N with Fibonacci/Lucas/cyclotomic values, resultants), real-analytic functions of N to poly(log N) bits (truncated Dirichlet series, theta, floor sums `Σ f(⌊N/k⌋)`), and the log-scale / "precision is cheap, search is hard" angle. Find **one** invariant computable in poly(log N) over Z/R whose value correlates with ω or Ω at fixed magnitude; test at scale; prove barriers.

**Verdict:** The door is **closed**, and now closed *with reasons specific to the Z/R/log setting* rather than by analogy to the Z/N results. Every candidate on the menu falls to one of four clean barriers (two of them new theorems here), and a disciplined empirical scan — **14 invariants, magnitude-matched semiprime vs 3-prime vs 4-prime products at 192 and 240 bits** — finds **AUC ≈ 0.5 for every factor-free poly(log N) invariant, and for the best cross-validated linear combination of all of them**. The one invariant that *does* carry an ω-signal (the exact Miller–Rabin strong-liar density) is **factor-gated** and even then only *weakly* separates. The excursion into Z/R does not open a new door; it specifically shuts the **analytic / Fourier / log-scale** door the project had been most hopeful about, and hands the baton back to the single structural question round 1 isolated.

> `e(y) := exp(2πi y)`; ω = #distinct primes, Ω = #primes with multiplicity.

---

## 0. One methodological landmine, up front (it cost a false positive)

At first pass, a real-analytic invariant — `θ₃(0, q)` with `q = exp(−π/log N)` — appeared to **separate ω with AUC 0.78 (2-vs-3) and 0.87 (2-vs-4)**. It is a **pure artifact**. That θ depends on `N` *only through* `log N`, so it is literally a monotone proxy for magnitude; the "signal" was that products of `ω` equal-size primes land at slightly different mean `log N` across ω-classes when the window is loose. **After pinning `log₂N` to a common narrow band for all classes, the θ separation collapses to AUC 0.51.** This is the frobenius-probe hygiene note made vivid: *any* feature monotone in `log N` will fake a signal unless magnitude is controlled. Our final harness controls it two ways — rejection-sampling N into a common fractional-log window **and** residualizing every feature against a cubic in `log₂N` — and reports a `log₂N` feature (`S0`) as a live control that must read ≈ 0.5.

**Lemma 0 (real-analytic blindness).** **[WITHDRAWN 2026-11-30: false, checklist C1]** If `S(N) = F(log N)` for a fixed function `F` (any truncated Dirichlet series `Σ a_k k^{-s}` at fixed real `s`, theta/Eisenstein value at an argument set by `log N`, any Lipschitz-in-log-N transform), then `S` carries exactly the information in `log N` — magnitude — and nothing about ω at fixed magnitude. Within any one-bit window `[2^t, 2^{t+1})` there are semiprimes, 3-prime and 4-prime products (Dirichlet + prime density on the log scale), so `ω` is **not** a function of `log N`. Hence no smooth real-analytic function of N separates ω. *This is the rigorous form of "precision is cheap, search is hard": you can compute `F(log N)` to poly(log N) bits for free, but it never contains the arithmetic you want.* ∎

---

## 1. The experiment and what it found

**Benchmark (the only fair one).** Fix the magnitude of `N`; vary ω; keep the primes inside each `N` equal-size; keep all primes far above any poly trial-division bound. Concretely at `W = 192` bits: ω=2 is two 96-bit primes, ω=3 three 64-bit primes, ω=4 four 48-bit primes, and `N` is pinned to `bit_length = 192` with `frac(log₂N) ∈ [0, 0.1)` for **all** classes. 250–300 `N` per class; repeated at `W = 240`. (Smallest primes, 48-bit ≈ 3·10¹⁴, are astronomically beyond the K ≤ few-hundred truncations the cheap invariants use, so no invariant is secretly doing trial division.)

**Invariants tested** (all computable from `N` alone, no factorization, poly(log N)):

| tag | invariant | mechanism it probes |
|---|---|---|
| S0 | `log₂N` | **size control** (must read ≈0.5) |
| A1–A3 | `frac(√N)`, `frac(∛N)`, `frac(φ·N)` | real features of N (equidistribution) |
| B1 | `N mod 5040` | congruence / residue class |
| C1 | `#{k≤200 : gcd(N,F_k)>1}` | Fibonacci/Lucas **gcd-ladder** |
| E1,E2 | `Σ_{k≤400}(N mod k)`, `#{k≤400 : k∣N}` | **floor / divisor-probing** sums |
| F1 | `θ₃(0, e^{−π/log N})` | real-analytic **theta** |
| G1 | `#{p≤10⁴ : p∣N}` | smooth-peel (log-relation recovery) |
| D1–D3 | strong-liar / Euler-liar / "hit −1" fractions over m random bases | **Fermat/Miller–Rabin statistics** |
| R1\* | exact Monier strong-liar density `S(N)/N` | **factor-gated** reference |
| R2\* | ω itself | cheat / sanity |

**Result (192 bits, 250/class; AUC folded to [0.5,1], size-controlled):**

```
invariant                    ctl 2v3  ctl 2v4   verdict
S0 log2(N) [size control]     0.509    0.511    null   <- control passes
A1 frac(sqrt N)               0.516    0.502    null
A2 frac(cbrt N)               0.545    0.548    null
A3 frac(phi*N)                0.500    0.500    null
B1 N mod 5040                 0.527    0.518    null
C1 Fib gcd-ladder K200        0.500    0.500    null
E1 floor-sum K400             0.554    0.518    null (1-2 sigma noise, not reproduced)
E2 small-div-count K400       0.500    0.500    null
F1 theta_3(q(N))              0.510    0.543    null   <- was 0.78 before size control
G1 smooth-omega B1e4          0.500    0.500    null
D1 MR strong-liar frac        0.500    0.500    null
D2 MR euler frac              0.500    0.500    null
D3 MR hit(-1) frac            0.500    0.500    null
R1* exact SL density          0.620    0.610    SEPARATES  (factor-gated)
R2* omega (cheat)             1.000    1.000    SEPARATES  (factor-gated)
```

**Strongest version of the test** — the best **cross-validated linear classifier over the entire factor-free feature vector** (5-fold CV, logistic regression) gives

```
omega 2 vs 3:  CV-AUC = 0.555
omega 2 vs 4:  CV-AUC = 0.536
omega 3 vs 4:  CV-AUC = 0.538
```

i.e. **no learnable signal survives in any linear combination of the cheap features** (SE ≈ 0.02 at this n; these are 1–2σ from 0.5 and do not reproduce across sizes/seeds). Nothing a factor-oblivious poly(log N) algorithm can compute over Z or R moves the needle on ω at fixed magnitude. The ω information is *there* in the exact arithmetic (R1 separates), but it is factor-gated — see §2.4.

---

## 2. Four barriers, matched to the four families on the menu

### 2.1 Magnitude / real-analytic (families A, F, and the log-scale hope) — **Lemma 0** above.
Covers: fractional parts `frac(√N), frac(αN)`; truncated Dirichlet series `Σ_{k≤K} a_k k^{−s}` at a fixed argument; theta/Eisenstein values; and — crucially — the **log-scale / integer-relation** idea. `log N = Σ aᵢ log pᵢ`. An LLL/PSLQ integer-relation search against a dictionary `{log q : q small}` recovers only the **smooth part** (the small `pᵢ`); the large prime logs lie in no poly-size dictionary. And `log N` *as a real number* is ω-blind by Lemma 0: for any target ω there are `N` of essentially equal `log N` with that ω. Empirically: A1–A3, F1, G1 all null. *The analytic/Fourier/log door the project most hoped was ajar is the most firmly shut: a single real number computed to arbitrary precision is magnitude, period.*

### 2.2 Floor / short divisor sums (family E) — **trial division in disguise, made precise.**
**Claim.** **[WITHDRAWN 2026-11-30 as a barrier, checklist C3]** Any `Σ_{k=1}^{K} f(⌊N/k⌋)` or `Σ_{k≤K} g(N mod k)` with `K = poly(log N)` depends on the factorization of `N` only through its **divisors ≤ K**. *Proof.* `⌊N/k⌋` and `N mod k` are determined by `N` as an integer; the only factorization-sensitive event among `k ≤ K` is `k ∣ N`, which contributes a jump. For `N` whose smallest prime factor exceeds `K`, no such `k` exists, so the sum is a fixed arithmetic function of `N` with **no ω content**. To reach a nontrivial divisor you need `K ≥ p_min(N) = N^{Ω(1)}` — exponential in `log N`. ∎ The hyperbola/Dirichlet-divisor identities (`d(N)=Σ_{k}[k∣N]`, `Σ_{k≤N}⌊N/k⌋`) are **summatory** — they give averages over many `n`, never a single `f(N)` — which is Wall A of the project's taxonomy; truncating them to poly length is this barrier. Empirically: E1 null, E2 ≡ 0.

### 2.3 Lucas / Fibonacci / cyclotomic gcd-ladders (family C) — **trial division by entry point.**
For a Lucas-type sequence `X` (Fibonacci `F_k`, Lucas, `Φ_k(a)`, any `α^k+β^k`), `gcd(N, X_k) > 1` iff some prime `p ∣ N` has **rank of apparition** (entry point) `ϖ(p) ∣ k`. The entry point divides `p − (D/p)` and is **generically Θ(p)** in size. So catching a prime factor `p` with a ladder up to `K` needs `K ≥ ϖ(p) = N^{Ω(1)}` for the large primes in the benchmark. A poly-length ladder catches **nothing**: this is the Z-analogue of trial division, not a new invariant. (Resultants collapse here too: `Res(Φ_m, Φ_n)` and `Res(x^N−1, x^M−1)`-type quantities encode arithmetic of the **exponents** `m, n, N` — gcd/lcm/prime-power structure — not the factorization of the base, and "polynomials evaluated at N" either reduce to a gcd-ladder or produce an unrelated integer whose own ω ≠ ω(N).) Empirically: C1 ≡ 0.

### 2.4 Fermat / Miller–Rabin statistics (family D) — **the exact/estimate gap = the sampling–density dichotomy.**
This is the subtle one, because here the *exact* invariant **is** ω-sensitive. Monier's formula gives the exact strong-liar count of a squarefree `N = ∏ pᵢ` as
`S(N) = (1 + (2^{rν}−1)/(2^r−1))·∏ᵢ gcd(D, dᵢ)`, where `r = ω`, `pᵢ−1 = 2^{sᵢ}dᵢ`, `ν = min sᵢ`, `N−1 = 2^S·D` (verified here against brute force on 364 small composites, 364/364). The `r`-dependence is real, so **`S(N)/N` separates ω — but only weakly (AUC 0.62)** and only if you can evaluate it, which needs the `pᵢ`. The factor-free route is to **estimate** the density by sampling random bases. It fails twice over:

- **Sampling lemma (sharpened to N⁻¹).** For random primes the gcd factors are tiny, so `S(N)` is a *small integer* and the density is `S(N)/N = N^{−1+o(1)}`. Measured here: mean density ≈ **6·10⁻⁵⁵** at 192 bits — you would need ≈ **10⁵⁴ random bases to witness a single nontrivial strong liar.** With any poly budget (`m = 200`) the estimate is **identically 0 for every N of every ω-class** (AUC exactly 0.500). The ω-signal is an `N^{o(1)}` integer riding on a density-`N⁻¹` event — exactly the regime the round-1 sampling lemma forbids.
- **Density dichotomy (the escape is a factor).** The *only* way a sampled base reveals more than "liar/not" is if the Miller–Rabin squaring sequence passes through a nontrivial square root of 1 — and then `gcd(x−1, N)` **is a proper factor** (observed, and why D3 carries no extra info). Estimable-and-informative ⇒ factoring.

So family D obeys: **exact value ⇒ needs factorization; estimated value ⇒ needs N^{1−o(1)} samples or yields a factor.** Both roads are factoring. Empirically D1–D3 all null.

---

## 3. The menu, item by item (for the dedup ledger)

| Round-2 menu item | Family | Verdict | Barrier |
|---|---|---|---|
| Polynomials evaluated at N | C/— | trapped | §2.3 (gcd-ladder) or irrelevant integer |
| gcd(N, Fibonacci/Lucas/cyclotomic) | C | trapped | §2.3 entry-point = trial division |
| Resultants | C | trapped/irrelevant | §2.3 (encodes exponents, not base) |
| Truncated Dirichlet series (real arg) | A/F | trapped | §2.1 real-analytic blindness |
| Theta / modular values of N | F | trapped | §2.1 (empirically: pure size leak) |
| Floor sums `Σ f(⌊N/k⌋)` | E | trapped | §2.2 floor-reach |
| Log-scale / integer-relation (LLL) | A | trapped | §2.1 (smooth part only; log N = magnitude) |
| Fermat/MR statistics over Z | D | trapped | §2.4 exact⇒factor, estimate⇒N samples |

Nothing on the Z/R/log menu escapes. The "alternative perspective on the integers" the project hoped for (Fourier, logarithm) is precisely the set of §2.1/§2.2 barriers.

---

## 4. The one thing that is genuinely still open (unchanged, now better fenced)

Round 1 (reciprocity + frobenius threads) reduced every surviving hope to a single structural question:

> **Does a *fraction-free, division-free* rank / global-integer invariant (nullity, characteristic polynomial, Smith/Fitting data via Bareiss / Faddeev–LeVerrier) of an integer Frobenius/Berlekamp matrix `M(N)` exist that tracks ω — computed without ever inverting a zero-divisor `gcd(·,N) ∉ {1,N}` (which would itself be a factor)?**

Round 2's contribution to that question: the Z/R/log excursion that might have *bypassed* it — "forget operators, just compute a clever real number or integer from N directly" — **does not exist**. Every direct real/integer/log functional of N is either magnitude (§2.1), trial division (§2.2/§2.3), or a density-`N⁻¹` statistic (§2.4). So the only way an ω-invariant can be both factor-free and ω-sensitive is to live in the **global integer structure over Z of a matrix whose entries are reductions mod N** — i.e. exactly the round-1 crux — *not* in any scalar read off N itself. The "two walls" are now four, and they fence the crux from the one remaining side.

**Concrete next target for round 3 (not a rescan):** take the crux head-on. For a small explicit `M(N)` (e.g. the `(X↦X^N)`-Frobenius on `(Z/N)[X]/(X^r−1)` for a few small r, or a circulant/companion family), run **Bareiss / fraction-free Gaussian elimination over Z** on an *integer lift* of `M(N)` and ask empirically + structurally: does any pivot/minor/char-poly coefficient (a genuine integer over Z, not a Z/N quantity) correlate with ω at fixed magnitude, and is the elimination ever forced to divide by a non-unit mod N? That is the one experiment that is *not* pre-answered by a barrier.

---

## 5. Reproduce

```
work/real-arith/ntlib.py        # primality, random primes, Monier count (+ brute-force unit test)
work/real-arith/invariants.py   # the 14 invariants, grouped by family
work/real-arith/run_probe.py    # dataset gen (magnitude-matched), AUC, size-control, CV classifier
python3 work/real-arith/run_probe.py 192 250 200   # W-bits, samples/class, MR bases
python3 work/real-arith/run_probe.py 240 300 200
```
Monier unit test passes 364/364 vs brute force. `S0` size-control reads ≈ 0.5 (leak removed). `R2*` reads 1.0 (sanity). Everything factor-free reads ≈ 0.5.

**One-line summary for memory:** Over Z/R/log, every factor-free poly(log N) scalar invariant of N is magnitude, trial-division, or a density-N⁻¹ statistic — all ω-blind at fixed size (AUC≈0.5, incl. best linear combo); the real-analytic "theta signal" was pure size leak; the only ω-signal (exact MR strong-liar density) is factor-gated and weak; the lone survivor remains the round-1 fraction-free integer-rank-of-M(N) crux, now fenced from the analytic side too.
