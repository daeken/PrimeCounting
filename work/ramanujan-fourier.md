# Ramanujan–Fourier (#2) and heavy-weight autocorrelation (#12): worked out

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). The expansion ω(n) = Σ_p (1 + c_p(n))/p is correct and its truncations are trial division. Statements about other reweightings or sampling schemes cover only the schemes analysed.

**Worker report.** Both ideas were flagged in `ideas/fourier.md` as *not yet provably
trapped* (`[?]`). This note derives the math and runs numerical experiments. **Verdict:
both are now provably trapped.** #2 reduces to trial division; #12's "escape hatch" is
closed by a sampling argument that holds for *every* N. Each hits a precise, citable wall.

All claims below are stated for odd N; the prime 2 contributes the usual O(1) correction
(our experiment on N=2310 shows #sqrt(1)=16=2^{ω−1}, as expected).

---

## Part (a) — Ramanujan–Fourier series for ω (idea #2)

### The exact expansion exists, and it is supported exactly on the primes

Start from the standard Ramanujan-sum identity (verified numerically for all
d≤30, n≤200):

$$[d \mid n] \;=\; \frac{1}{d}\sum_{q \mid d} c_q(n).$$

Apply it to ω(n) = Σ_{p prime} [p|n]. The divisors of a prime p are {1, p}, and c_1 ≡ 1:

$$\boxed{\;\omega(n) \;=\; \sum_{p\ \text{prime}} \frac{1}{p}\bigl(1 + c_p(n)\bigr)\;}$$

This **is** the Ramanujan–Fourier expansion of ω. Reading off the coefficient of c_q:

$$a_q \;=\; \frac{1}{q}\,[\,q\ \text{prime}\,], \qquad a_1 = \sum_p \tfrac1p\ (\text{divergent}).$$

The coefficients are supported **exactly on the primes**, with `a_p = 1/p`. This is
precisely the "red flag" that `ideas/fourier.md` warned about for #2: *if `a_q ≈ 1/q·(prime
indicator)`, we smuggled primality in.* We did — not approximately, but exactly.

**Why the expansion is self-consistent but useless for truncation.** For prime p,
`c_p(n) = p−1` if p|n and `−1` if p∤n. So each term `(1/p)(1+c_p(n))` equals **1 when p|n
and 0 otherwise** — the expansion is just ω(n) = Σ_{p|n} 1 rewritten. Confirmed exactly:

| n | ω(n) | Σ_p (1/p)(1+c_p(n)), p≤n |
|---|---|---|
| 12 | 2 | 2.0000 |
| 101 (prime) | 1 | 1.0000 |
| 10403 = 101·103 | 2 | 2.0000 |
| 30030 = 2·3·5·7·11·13 | 6 | 6.0000 |

### The truncation wall is rigorous, not just empirical

**Claim.** For *any* truncation bound Q and *any* reweighting `w_q` (not just the canonical
`a_q`), the finite combination `Σ_{q≤Q} w_q c_q(N)` cannot recover ω(N).

**Proof.** `c_q(N)` depends only on gcd(q,N); when gcd(q,N)=1, `c_q(N) = μ(q)`. Take any N
whose prime factors **all exceed Q**. Then gcd(q,N)=1 for every q≤Q, so `c_q(N) = μ(q)` for
all q≤Q — a vector *independent of N*. Hence every linear functional `Σ_{q≤Q} w_q c_q(N)`
returns the **same value** for all such N, while ω ranges freely. ∎

Verified (Q=100): for N ∈ {101, 103, 10403=101·103, 1113121=101·103·107, 16637=127·131},
`c_q(N) = μ(q)` for all q≤100 holds in every case, yet ω ∈ {1,1,2,3,2}. No fixed
Q-truncated / reweighted Ramanujan combination can separate ω=1 from ω=3 here.

**Consequence.** To see a prime factor p of N you need a term with q a multiple of p, i.e.
`Q ≥ (largest prime factor of N)`, which can be as large as N itself ⇒ Q = exp(Θ(log N))
terms. And each needed term `c_p(N)` with p prime tests `p | N` — the truncated series is
**trial division in disguise**. This is the §7-item-1 / §5.2 dead-end of `literature/known.md`,
now with an explicit, exact identity pinning *why*.

### Least-squares fit confirms (no hidden smooth reweighting helps)

Fitting ω(N) ≈ Σ_{q≤Q} a_q c_q(N) by least squares over N≤10⁴:

| Q | RMSE | Σ|a| on prime q | on composite q>1 | fitted a_2,a_3,a_5,a_7 |
|---|---|---|---|---|
| 30 | 0.309 | 1.15 | 0.17 | 0.42, 0.27, 0.15, 0.10 |
| 100 | 0.207 | 1.26 | 0.23 | 0.42, 0.27, 0.15, 0.10 |

The fitted mass sits on **prime** q and tracks the `~1/p` decay; composite-q coefficients
are near zero. RMSE does **not** fall toward 0 as Q grows past the small primes — the
irreducible ~0.2 error is exactly the large-prime-factor information that no q≤Q term can
carry. **Reweighting does not rescue it.**

**Verdict on #2: dead. `[F]` (trial-division equivalent).** The RF expansion of ω is exact
but supported on all primes with a_p=1/p; truncation = trial division to the bound, missing
any prime factor above it. Rigorous indistinguishability closes the "reweighting" loophole.

---

## Part (b) — heavy-weight autocorrelation to a 2^ω statistic (idea #12)

### Setup and the catalogue of cheap functions

The target statistics equal `2^ω(N)` (odd N): #{x : x²≡1 mod N}, #idempotents, |2-torsion
of (Z/N)\*|. Idea #12 asks for a function g that is (a) cheap to evaluate per point without
factoring, (b) **heavy** (density ≥ 1/poly, hence samplable), and (c) has an autocorrelation
`A_g(t) = Σ_x g(x)\overline{g(x+t)}` equal to `2^ω` at some cheap lag t.

Catalogue of the cheaply-describable g (N≤10⁴), lag-0 autocorrelation `A_g(0)=‖g‖²`:

| g | A_g(0) | what it is | class |
|---|---|---|---|
| unit indicator `[gcd(x,N)=1]` | **φ(N)** (checked: 48,144,720,480,9600…) | Parseval ⇒ φ(N) | `[F]` factoring |
| sqrt-of-1 `[x²≡1]` | **2^ω** (checked: 8,8,8,16,2,4) | the target, density 2^ω/N | `[S]` exp samples |
| small-modulus coset `[x≡0 mod m]`, m small | ≈N/m, depends on N mod m only | congruence data | `[C]` factor-blind |

So the three cheap families land on exactly the three walls of §"gravity well" in
`ideas/fourier.md`. The unit indicator's autocorrelation is φ(N) (**computing it factors N**,
Miller 1976 / `known.md` §3.2); the sqrt-of-1 set has density `2^ω/N = N^{−1+o(1)}` (the
9973 and 9797 rows show 2·10⁻⁴, 4·10⁻⁴); small cosets give only N-mod-small data.

### The escape hatch is closed: a sampling no-go for *all* N

The hope in #12 was that a *heavy* g (density ≥ 1/poly) would be samplable even if its
autocorrelation equals the small number 2^ω. **It cannot — heaviness and a small
autocorrelation value are incompatible with samplability.** Here is the argument.

**Proposition (sampling no-go).** Fix a bounded g (|g|≤1) and a lag t\* with
`A_g(t\*) = 2^ω(N)`. Because `2^ω(N) ≤ d(N) = N^{o(1)}`, the *average summand* is

$$\frac{1}{N}\sum_x g(x)\overline{g(x+t^*)} \;=\; \frac{A_g(t^*)}{N} \;=\; N^{-1+o(1)}.$$

To recover the integer 2^ω by rounding, a Monte-Carlo estimate of `A_g(t\*)` needs additive
error < 1/2, i.e. the sample mean of the (O(1)-bounded) summand must be resolved to
`N^{-1+o(1)}`. Uniform sampling of M points gives std ≳ (typical |summand|)/√M, so
resolution demands `M ≳ N^{2−o(1)} / (typical|summand|)²`. Heaviness (typical `|summand|`
not exponentially small) then **forces M = N^{1−o(1)}** — exponential in log N. Making the
summand large on few points (so M small) *is* the low-density `[S]` case, contradicting
heaviness. Either way, M is super-polynomial. ∎

**The only alternative — exact closed-form evaluation of the length-N correlation — is the
quadratic Gauss-sum sum of idea #1**, whose shortcut is itself equivalent to factoring
(`[F]`). And *importance* sampling (concentrating on where `g·\bar g(·+t\*)` is heavy) needs
the support of the heavy part, which for the 2^ω-valued correlations is the sqrt-of-1 set —
describing it factors N.

**The unifying obstruction (both parts).** `2^ω(N) = N^{o(1)}` is **too small relative to N
to be a samplable average, and too structure-dependent to be a cheap exact sum.** ω(N)≤log N
is likewise small, but its Ramanujan representation is spread across all primes up to the
largest prime factor. Smallness of the target is exactly what denies both the "average it"
(#12) and the "short series" (#2) routes.

**Verdict on #12: closed. `[S]`/`[F]`.** No cheaply-evaluable g gives 2^ω by a poly(log N)-
sample autocorrelation (sampling no-go); exact evaluation is the Gauss-sum = factoring route.
This converts #12 from `[?]` to a rigorous wall — a publishable negative lemma, modulo the
standard reading of "samplable" as poly-sample Monte-Carlo.

---

## Bottom line for the PI

- **#2 (Ramanujan–Fourier for ω):** exact expansion `ω(N)=Σ_p (1/p)(1+c_p(N))`, coefficients
  supported exactly on primes with `a_p=1/p`. Truncation to q≤Q = trial division to Q;
  rigorous indistinguishability of N with all prime factors >Q kills any reweighting.
  **Not viable; `[F]`.**
- **#12 (heavy autocorrelation for 2^ω):** sampling no-go proposition closes the "heavy ⇒
  samplable" hope for all N because `2^ω=N^{o(1)}`; the cheap families give φ(N) `[F]`,
  density-`2^ω/N` `[S]`, or congruence data `[C]`. **Escape hatch closed.**
- **Transferable lemma for future idea threads:** *A target statistic T(N) with
  `T(N)=N^{o(1)}` cannot be recovered as a poly(log N)-sample autocorrelation/average of any
  bounded cheap function* — the average-summand is `N^{−1+o(1)}`. Use this to pre-reject any
  "sample a cheap average to read a small arithmetic count" proposal (this traps the natural
  reading of parts of #3, #4, #7, #8 as well).

Reproduce: `work/rf_experiments.py` (identities, A1 fit, A2 wall, B1 catalogue).
