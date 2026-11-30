# Known-Results Map: The Complexity of Counting Prime Factors

**Maintained by:** the novelty-checker / literature-scout thread.
**Purpose:** a reference map of what is *already known* about computing
$\omega(N)$ and $\Omega(N)$ (and the tightly-coupled functions $\mu$, $\lambda$,
squarefreeness, $\varphi$, $\sigma$), so that ideas produced elsewhere in the
project can be quickly classified as **known**, **partially known**, or
**novel**. When an idea arrives, find its nearest family below and check it
against the baselines, reductions, dead-ends, and lower bounds listed there.

> **One-sentence state of the art (classical):** No algorithm is known that
> computes $\omega(N)$ or $\Omega(N)$ — or even decides whether $N$ is
> squarefree, or whether $N$ is a product of exactly two primes — in time
> polynomial in $\log N$ without, in effect, factoring $N$; and it is *not
> known* that doing so would be any easier than factoring, nor that it would
> imply a factoring algorithm.

---

## 0. How to use this map (classification protocol)

For an incoming idea, answer in order:

1. **What does it actually compute?** $\omega$, $\Omega$, parity of either
   ($\mu$/$\lambda$), squarefreeness, or a proxy ($\varphi$, $\sigma$, $d$,
   number of square roots mod $N$)? Jump to the matching section.
2. **What model / resource?** Classical deterministic, classical randomized,
   quantum, or a restricted model (bounded-depth circuits, algebraic/arithmetic
   circuits)? The answer changes everything — see §4 (quantum) and §6 (lower
   bounds).
3. **Does it hit a listed dead-end (§7) or a known reduction (§3)?** If it
   silently reduces to $\varphi$, $\sigma$, counting square roots mod $N$, or
   full factoring, it is **not novel** unless it carries a genuinely new idea
   for *that* harder problem.
4. **If it's an analytic/Fourier/log-based idea (§5):** does it explain how it
   escapes Perron/Mellin inversion cost *and* the Möbius-randomness barrier?
   If not, flag as **known dead-end family**.

Tag each verdict with the specific baseline/reduction it matches, and link
back to the entry here.

---

## 1. Definitions and the functions in play

For $N = \prod_i p_i^{a_i}$:

| Symbol | Name | Definition | Note |
|---|---|---|---|
| $\omega(N)$ | number of **distinct** prime factors | $\#\{p_i\}$ | the project's primary target |
| $\Omega(N)$ | number of prime factors **with multiplicity** | $\sum_i a_i$ | the project's other target |
| $\mu(N)$ | Möbius | $0$ if $N$ not squarefree, else $(-1)^{\omega(N)}$ | encodes squarefreeness + $\omega \bmod 2$ |
| $\lambda(N)$ | Liouville | $(-1)^{\Omega(N)}$ | completely multiplicative $=\Omega \bmod 2$ |
| $\varphi(N)$ | Euler totient | $\#(\mathbb{Z}/N)^\times$ | factoring-equivalent (see §3) |
| $\sigma(N)$ | sum of divisors | $\prod \frac{p_i^{a_i+1}-1}{p_i-1}$ | factoring-equivalent (see §3) |
| $d(N)$ | number of divisors | $\prod(a_i+1)$ | **not** known factoring-equivalent (no reduction from factoring known; §3.3). For squarefree $N$, $d=2^{\omega}$ |
| "squarefree" | — | every $a_i = 1$, i.e. $\omega = \Omega$, i.e. $\mu(N)\neq 0$ | status **open** (see §2, §3) |
| "squarefull / powerful" | — | every $a_i \ge 2$ | — |

Key identities the classifier will reuse:

- $N$ squarefree $\iff \omega(N)=\Omega(N) \iff \mu(N)\neq 0$.
- $N$ is a **prime power** ($\omega=1$) is **decidable in P** — see §2. The first
  open decision problems are **SEMIPRIME** ($\Omega(N)=2$; note $\omega(12)=2$ but
  $\Omega(12)=3$) and, for distinct primes, $\omega(N)=2$ versus $\omega(N)\ge 3$.
- $\Omega(2N)=1+\Omega(N)$, so with $T_k(N)=[\Omega(N)=k]$,
  $T_k(2^{k-j}N)=T_j(N)$ for $j\le k$: a test for one fixed $k$ gives all smaller $k$.
- $\lambda(N) = (-1)^{\Omega(N)}$, so "$\Omega \bmod 2$ in P" $\iff$ "Liouville
  in P"; and $\mu$ packages squarefreeness together with $\omega \bmod 2$.

---

## 2. What **is** in polynomial time (the "already solved" shelf)

Anything an idea leans on from this list is *not* where the novelty can be; these
are settled.

- **GCD, modular exponentiation, Jacobi symbol** — classical; Jacobi symbol in
  $O(\log^2 N)$ via quadratic reciprocity (no factoring needed).
- **Primality testing — $\omega(N)=1$ vs $N$ prime.** AKS: Agrawal, Kayal,
  Saxena, *PRIMES is in P*, Annals of Math. **160** (2004), 781–793.
  Deterministic, polynomial in $\log N$.
  [annals](https://annals.math.princeton.edu/2004/160-2/p12) ·
  [paper PDF](https://www.cse.iitk.ac.in/users/nitin/papers/aug02.pdf)
- **Perfect-power detection & root extraction** — decide if $N=m^k$ ($k\ge2$)
  and find $m,k$, in essentially linear time. D. J. Bernstein, *Detecting
  perfect powers in essentially linear time*, Math. Comp. **67** (1998),
  1253–1283.
  [AMS](https://www.ams.org/journals/mcom/1998-67-223/S0025-5718-98-00952-1)
- **Prime-power detection ($\omega(N)=1$) is therefore in P:** strip maximal
  perfect-power structure with Bernstein, then test the base with AKS. So an
  $\omega$-oracle gives *nothing new* at the $\omega=1$ level — see §8.
- **Squarefree factorization of polynomials over a finite field** — $\gcd(f,f')$
  in deterministic poly time (Euclid). The **integer analogue is exactly what is
  not known** (§3) — this contrast is the single most important thing to
  understand before proposing a "just take a derivative / gcd" style idea.

**Not known to be in P:** integer squarefree testing; $\omega$; $\Omega$; $\mu$;
$\lambda$; $\varphi$; $\sigma$; $d$; full factoring; **semiprime recognition**
($\Omega(N)=2$); quadratic residuosity modulo composite $N$; deciding whether $N$
is a sum of two squares.

---

## 3. The central baseline and the reduction web

### 3.1 The baseline: counting is not known to beat factoring

> "Neither can we count the prime factors of a number in any way better than
> finding them all."
> — Eric Bach, *Intractable Problems in Number Theory*, CRYPTO '88, LNCS 403,
> pp. 77–93.
> [Springer PDF](https://link.springer.com/content/pdf/10.1007/0-387-34799-2_7.pdf)

And on squarefreeness specifically:

> "…one might ask … if extracting the squarefree part of a number, or just
> deciding if it is squarefree, takes less time than computing the full
> factorization; **no such result is known.**" — Bach, *op. cit.*

So **full factoring is the universal upper bound**: factoring $N$ yields
$\omega,\Omega,\mu,\lambda,\varphi,\sigma,d$ and squarefreeness immediately. The
open question is whether any of them is strictly *easier*.

The canonical catalogue of these open problems: **Adleman & McCurley, *Open
Problems in Number Theoretic Complexity, II*, ANTS-I, LNCS 877 (1994),
291–322** — the first stop to confirm a problem is a recognized open one.

### 3.2 Reductions (what reduces to what)

| Function $f(N)$ | Known relation to factoring | Reference |
|---|---|---|
| $\varphi(N)$ | computing $\varphi$ **$\Rightarrow$ factor $N$** (so $\varphi \in \mathrm{P} \iff$ FACTOR $\in\mathrm{P}$, randomized) | G. Miller, *Riemann's Hypothesis and Tests for Primality*, JCSS **13** (1976), 300–317 |
| $\sigma(N)$ (and $\sigma_k$) | computing $\sigma$ **$\Rightarrow$ factor $N$** (random poly-time); factoring $\equiv$ computing sum-of-divisors | Bach, Miller, Shallit, *Sums of Divisors, Perfect Numbers and Factoring*, SIAM J. Comput. **15** (1986), 1143–1154 ([PDF](https://cs.uwaterloo.ca/~shallit/Papers/spf.pdf)) |
| class number of $\mathbb{Q}(\sqrt{\pm N})$ | $\Rightarrow$ factor $N$ | Shanks 1971 (via Bach, *op. cit.*) |
| discrete log mod $N$ | $\Rightarrow$ factor $N$ | Bach, *op. cit.* |
| $\#\{$square roots of a QR mod $N\} = 2^{\omega(N)}$ (odd $N$) | relates to $\omega$, but **"does not immediately imply a polynomial-time equivalence"**; counting square roots mod $N$ is itself not known easier than factoring | Bach, *op. cit.* |
| $d(N)$ | **No reduction from factoring known** (for $N=pq$, $d(N)=4$ always) | — (corrected 2026-11-30: an earlier version of this map called $d$ factoring-equivalent) |
| quadratic residuosity mod $N$ | reduces **to** factoring; the converse is **open** (the QR assumption) | Goldwasser–Micali 1984 |
| $\omega(N)$, $\Omega(N)$, SEMIPRIME | **No reduction from factoring known**; factoring trivially gives them | — (open; see §8) |

**Reading for the classifier:** an idea that computes $\omega$ by way of
$\varphi$, $\sigma$, or counting square roots mod $N$ has reduced the target to
a problem **as hard as factoring** — not progress unless it also cracks that
problem. Flag as *partially known / circular*.

### 3.3 The oracle-factoring boundary — structure factors, counts don't

A sharp asymmetry runs through the oracle-factoring literature, and it is the
single most useful fact for judging "does this oracle/sub-result break factoring":
**every oracle known to enable polynomial-time factoring reveals multiplicative
structure, not a bare count of prime factors.**

- **Factor from these:** $\varphi$ (Miller 1976, ERH; Shoup, unconditional
  randomized), $\sigma$ (Bach–Miller–Shallit 1986), Carmichael $\lambda$, the
  order oracle $\mathrm{ord}_N(a)$, and $\sigma$ again — Morain, Renault, Smith,
  *Deterministic factoring with oracles*,
  [arXiv:1802.08444](https://arxiv.org/abs/1802.08444) (2018); orders ≡ factoring
  (Long); an elliptic-curve point-count oracle — Dąbrowski, Pomykała,
  Shparlinski, *On oracle factoring of integers*,
  [arXiv:1912.00345](https://arxiv.org/abs/1912.00345) (2019); general oracle
  complexity — Maurer, Comput. Complexity **5** (1996), 237–247.
- **No such result exists for $\omega(N)$, $\Omega(N)$, or $d(N)$.** A single count
  answer carries only $O(\log n)$ bits, so a reduction making $O(1)$ count queries
  can be simulated by guessing the answers, with polynomial loss. That is the precise
  sense in which a count is weaker per query. It says nothing about reductions that
  make many queries: an oracle answering poly many count queries can carry poly many
  bits. So **"a count oracle $\Rightarrow$ factoring" is open** — see §8 and
  `SYNTHESIS.md` §5.
- **Witness vs count:** a *witness* square root of $1$ other than $\pm1$ factors
  $N$ instantly (Miller–Rabin); the *count* $2^{\omega}$ does not obviously yield
  one. Keep these apart when judging "count the group structure" ideas.

---

## 4. Quantum results (the problem is "easy" quantumly)

- **Shor** factors (and solves discrete log) in quantum polynomial time:
  P. Shor, *Polynomial-Time Algorithms for Prime Factorization and Discrete
  Logarithms on a Quantum Computer*, SIAM J. Comput. **26** (1997), 1484–1509.
  **Corollary:** $\omega,\Omega,\mu,\lambda,\varphi,\sigma,d$ and squarefreeness
  are all in **BQP**. *The entire counting problem is open only classically.*
- **Quantum squarefree decomposition** without full factoring:
  Li, Peng, Du, Suter et al., *An efficient exact quantum algorithm for the
  integer square-free decomposition problem*, Sci. Rep. **2**, 260 (2012);
  arXiv:[1108.5848](https://arxiv.org/pdf/1108.5848).
- **Recent, structure-exploiting:** *The Jacobi Factoring Circuit* (2024),
  low-resource quantum factoring of moduli like $N=p^2q$ via Jacobi symbols —
  arXiv:[2412.12558](https://arxiv.org/html/2412.12558v3). Relevant to any idea
  that singles out squarefull / repeated-factor structure.

**For the classifier:** a quantum proposal that "counts prime factors" is almost
certainly subsumed by Shor unless it beats Shor's resource cost or targets a
model where Shor doesn't apply. Classical is the only frontier for the project's
P conjecture.

---

## 5. The analytic / Fourier / log-of-$N$ perspective — and why it stalls

This is the family Sera flagged as of special interest. The analytic theory is
*rich* but every known result here describes **distributions and averages**, or
gives **closed-form transforms whose single coefficients are hard to extract**.
Any idea in this family must confront that gap head-on.

> **Audit note (2026-11-30).** The warnings below are known *obstacles*, not
> impossibility results. In particular $\log N$ known to $O(n)$ bits determines $N$
> (`REVIEW_CHECKLIST.md` C1), so "$\omega$ is not a function of $\log N$" is false;
> the real question is whether an efficiently computable analytic functional exposes
> $\omega$. The project's former "log barrier" (`work/real-arith.md` Lemma 0) is
> withdrawn.

### 5.1 Statistics of $\omega,\Omega$ (averages, not pointwise)

- **Hardy–Ramanujan (1917):** the normal order of $\omega(n)$ is $\log\log n$;
  almost all $n$ have $\omega(n) = (1+o(1))\log\log n$. (*Quart. J. Math.* 48,
  76–92.) Turán's second-moment proof is the clean modern version.
- **Erdős–Kac (1940):** $\dfrac{\omega(n)-\log\log n}{\sqrt{\log\log n}}
  \to \mathcal{N}(0,1)$ — $\omega$ is asymptotically Gaussian. (*Amer. J. Math.*
  62, 738–742.)
- **Landau (1900):** $\#\{n\le x : \Omega(n)=k\} \sim
  \dfrac{x}{\log x}\dfrac{(\log\log x)^{k-1}}{(k-1)!}$.

> **Dead-end warning (density ≠ pointwise).** These say what $\omega(N)$ looks
> like *on average over a range*. For a **specific** $N$ they give only
> $\approx \log\log N$ with fluctuations of order $\sqrt{\log\log N}$, while the
> true value ranges from $1$ to $\sim \log N/\log\log N$. No pointwise algorithm
> follows. "$\omega(N)\approx\log\log N$" is not an answer.

### 5.2 Dirichlet-series / Mellin ("Fourier on the multiplicative line") transforms

These are the natural "work in the logarithm / frequency domain" objects, all
with clean Euler products:

$$\sum_n \frac{1}{n^s}=\zeta(s),\quad
\sum_n \frac{\mu(n)}{n^s}=\frac{1}{\zeta(s)},\quad
\sum_n \frac{\lambda(n)}{n^s}=\frac{\zeta(2s)}{\zeta(s)},$$
$$\sum_n \frac{d(n)}{n^s}=\zeta(s)^2,\quad
\sum_n \frac{2^{\omega(n)}}{n^s}=\frac{\zeta(s)^2}{\zeta(2s)},\quad
\sum_n \frac{z^{\omega(n)}}{n^s},\ \sum_n \frac{z^{\Omega(n)}}{n^s}\ \text{(Selberg–Delange)}.$$

The **Selberg–Delange method** extracts *mean values* of $z^{\omega(n)}$ and
friends from these Euler products — again averages over ranges, by contour
integration of $\zeta(s)^z$.

> **Dead-end warning (inversion cost).** Recovering the single coefficient
> $a(N)$ from a Dirichlet series needs a Perron/Mellin inversion — a contour
> integral requiring the function's behavior over a *range* near $N$, not
> $\mathrm{poly}(\log N)$ local evaluation. There is **no known way** to read off
> the $N$-th coefficient of $1/\zeta(s)$, $\zeta(2s)/\zeta(s)$, or
> $\zeta(s)^2/\zeta(2s)$ at a specific $N$ without, in effect, factoring $N$. A
> proposal that "just inverts the Dirichlet/Fourier transform" has hidden this
> cost and is **not novel** until it says how it is paid.

### 5.3 The Möbius-randomness barrier (why "simple/structured" is suspect)

- **Sarnak's conjecture / Möbius randomness principle:** $\mu$ is
  (conjecturally) asymptotically orthogonal to every "low-complexity"
  (zero-entropy, deterministic) sequence. P. Sarnak, *Three lectures on the
  Möbius function, randomness and dynamics* (2011).
- **Chowla's conjecture:** higher-order autocorrelations of $\mu$/$\lambda$
  vanish — i.e. the sign pattern of $\Omega \bmod 2$ is "random."

Heuristic consequence for this project: the parity bits $\mu(N),\lambda(N)$ —
hence $\omega\bmod2,\ \Omega\bmod2$ — are believed to behave pseudorandomly, so
any *structured/closed-form/low-complexity* extraction of them is conjecturally
impossible. This is the deep reason the Fourier/log family keeps failing, and it
is backed by *proven* restricted-model lower bounds in §6.

---

## 6. Lower bounds in restricted models (proven obstructions)

These are theorems, not conjectures — they rule out *simple* circuits and are
the sharpest "this won't be easy" evidence.

- **Möbius / Liouville vs bounded-depth circuits.** Ben Green, *On (not)
  computing the Möbius function using bounded depth circuits*, Combin. Probab.
  Comput. **21** (2012), 942–951; arXiv:[1103.4991](https://arxiv.org/abs/1103.4991).
  Main result: for any $\mathrm{AC}^0$ function $F$,
  $\mathbb{E}_{x<N}\,\mu(x)F(x)=O\!\big(\exp(d\log n - c\,n^{1/(6d)})\big)=o(1)$
  — $\mu$ (and $\lambda$) have vanishing correlation with any constant-depth
  poly-size circuit. **Bourgain** later removed the depth restriction on the
  bound. Motivated directly by Sarnak's programme (§5.3).
- **Squarefreeness is not detectable by bounded-depth circuits** (via
  Linial–Mansour–Nisan Fourier concentration) and **primality is not in
  $\mathrm{AC}^0$** — both cited within Green's paper as companion facts.
- **Generic-ring model (algebraic/straight-line algorithms over $\mathbb{Z}/N$).**
  *[Correction 2026-11-30: over-broad as written. Miller–Rabin separates primes from
  composites generically without producing a zero divisor, so the statement needs its
  hypothesis (inputs from a hard core of fixed factorization shape). In the fixed-shape
  model of `work/semiprime-identity.md` Thm 1, Ω = 1 is separable from Ω ≥ 2 (the isolated
  zero m = 1) and Ω = k is not separable from Ω = k + 1 for k ≥ 2.]*
  Any generic-ring algorithm that does something factorization-dependent must
  produce a **zero-divisor**, which factors $N$ — so, *in-model*, computing
  $\omega,\Omega$ or recognizing semiprimes is "split-or-blind" (cf.
  `work/unified-barrier.md` Thm G). Lineage: Shoup (generic groups, EUROCRYPT
  1997); Boneh–Venkatesan, *Breaking RSA may not be equivalent to factoring*
  (EUROCRYPT 1998); Aggarwal–Maurer, *Breaking RSA generically is equivalent to
  factoring* ([EUROCRYPT 2009](https://www.iacr.org/archive/eurocrypt2009/54790037/54790037.pdf)); Jager–Schwenk, *On the analysis of cryptographic assumptions
  in the generic ring model* ([J. Cryptology 2013](https://link.springer.com/content/pdf/10.1007/s00145-012-9120-y.pdf)).
  **Crucial caveat:** Jager–Schwenk prove the **Jacobi symbol is factoring-
  equivalent *in the generic ring model*** — yet Jacobi is in P via reciprocity,
  which reads the integer representation of $N$. So the generic ring model
  **over-states hardness**; a generic lower bound for $\omega$ is *not* evidence
  that $\omega\notin\mathrm{P}$ (since $\mathrm{P}$ uses representation-aware
  primitives the model forbids). On the hard core $N=pq$ the same argument shows a
  split-free generic program cannot even output $N \bmod 3$, which is trivially in P.
- **Finite automata.** $\omega$ and $\Omega$ are not $k$-regular, and the Liouville
  function $\lambda$ is not $k$-automatic, for any $k\ge 2$: M. Coons,
  *(Non)automaticity of number theoretic functions*, J. Théor. Nombres Bordeaux
  **22** (2010), no. 2, 339–352, Thm 3.4 ($\omega,\Omega$) and Thm 1.4 ($\lambda$);
  [arXiv:0810.3709](https://arxiv.org/abs/0810.3709) (there numbered Thm 3.5 for
  $\omega,\Omega$). This is prior art for `work/additive-functional.md` §4. Like the
  other entries here it rules out a model, not polynomial-time algorithms.

**For the classifier:** any idea that amounts to a constant-depth / low-degree /
"local" computation of $\mu,\lambda$, parity of $\omega/\Omega$, or
squarefreeness is **already refuted** in that model. Novelty requires either a
genuinely non-$\mathrm{AC}^0$ mechanism or a result *about* these barriers.

---

## 7. Known dead-end families (quick-reject list for idea generators)

1. **"Closed-form Dirichlet/Fourier/Mellin inversion of $\omega$."** Blocked by
   Perron-inversion cost (§5.2) + Möbius randomness (§5.3, §6).
2. **"Use the $\omega=1$ (prime-power) case."** Already in P (§2); the real
   difficulty begins at $\omega=2$ (§8).
3. **"Reduce to $\varphi$ or $\sigma$."** Those are factoring-equivalent (§3.2) —
   circular. ($d$ is *not* known to be factoring-equivalent; for squarefree $N$,
   $d=2^\omega$, so "reduce to $d$" restates the problem.)
4. **"Count square roots / quadratic residues mod $N$ to read $2^{\omega(N)}$."**
   Counting square roots mod $N$ is not known to be easier than factoring
   (Bach, §3.2).
5. **"Approximate $\omega\approx\log\log N$."** An average only; worthless for a
   specific $N$ (§5.1).
6. **"Low-depth / local / small-circuit sieve for $\mu$ or squarefreeness."**
   Refuted in $\mathrm{AC}^0$ (§6).
7. **"Derivative/gcd trick, as over $\mathbb{F}_q[x]$."** The polynomial
   squarefree-test ($\gcd(f,f')$) has **no known integer analogue** — the whole
   open problem (§2).
8. **Quantum "counting" proposals** are subsumed by Shor unless they beat it or
   change model (§4).

An idea surviving all eight *and* offering a concrete mechanism is a **novelty
candidate** worth deep review.

*Audit note (2026-11-30): items 1, 5, 6 and 7 are known obstacles to the naive
versions of these ideas, not impossibility theorems. Before rejecting an idea, check
the rejection against `REVIEW_CHECKLIST.md`; several of the project's own former
"dead ends" (log-based, residue-based, additive, lift-based) were reopened by it.*

---

## 8. Implication facts (what "$\Omega \in \mathrm{P}$" would and wouldn't mean)

Headline facts the PI asked to surface:

- **Upper bound (trivial):** FACTOR $\in\mathrm{P}\Rightarrow
  \omega,\Omega,\mu,\lambda,\varphi,\sigma,d,\text{squarefree}\in\mathrm{P}$.
- **No known downward reduction.** It is **not known** that
  $\omega\in\mathrm{P}$ or $\Omega\in\mathrm{P}$ implies FACTOR $\in\mathrm{P}$.
  By current knowledge, **proving the project's conjecture ($\Omega\in$ P) would
  be a major result but would *not* automatically yield a factoring algorithm /
  break RSA.** (Bach: counting is not *known* to be easier than factoring, but
  no equivalence is proven either.)
- **…yet the alarming case is small.** Recognizing $\Omega(N)=2$ — detecting that
  $N$ is a **semiprime** ($p^2$ or $pq$) — in $\mathrm{poly}(\log N)$ is **open**.
  It is not the same as $\omega(N)=2$ ($p^2q$ has $\omega=2$). It is in
  $\mathrm{NP}\cap\mathrm{coNP}$, and no reduction from factoring to it is known. So
  even a *partial* counter — distinguishing $\Omega=1$ (in P) from $\Omega=2$ from
  $\Omega\ge3$ — would already be striking.
- **$\mu\in\mathrm{P}\Rightarrow$ squarefree testing $\in\mathrm{P}$** (since
  $\mu(N)\neq0\iff$ squarefree). Squarefree testing is the key open sub-problem;
  best unconditional bound is $N^{1/6+o(1)}$ (§9), far from
  $\mathrm{poly}(\log N)$.
- **$\{\omega,\Omega\}\in\mathrm{P}\Rightarrow$ squarefree testing $\in\mathrm{P}$**
  (since squarefree $\iff\omega=\Omega$).
- **$\varphi\in\mathrm{P}\iff$ FACTOR$\in$P** (Miller); **$\sigma\in\mathrm{P}\iff$
  FACTOR$\in$P** randomized (Bach–Miller–Shallit). Routing a counting idea
  through $\varphi$ or $\sigma$ buys nothing.

**Net:** the cleanest "surprising but not RSA-breaking" targets are $\omega$,
$\Omega$ and SEMIPRIME *directly*; the moment an approach passes through $\varphi$ or
$\sigma$, it has taken on full factoring difficulty. (Corrected 2026-11-30: semiprime
recognition is **not** known to be factoring-hard.)

---

## 9. Squarefree testing — the key open sub-problem, in detail

Because squarefreeness sits underneath $\mu$, $\omega$-vs-$\Omega$, and much of
the Fourier story, its precise status matters.

- **The open question (verbatim framing):** "can one determine whether
  $N\in\mathbb{Z}$ is squarefree more rapidly than by factoring it?" — "a
  long-standing question in algorithmic number theory."
  Booker, Hiary, Keating, *Detecting squarefree numbers*, Duke Math. J. **164**
  (2015), 1735–1766; arXiv:[1304.6937](https://arxiv.org/pdf/1304.6937).
- **Best unconditional (updated 2026-11-30, `work/cubefree.md` §2):** Harvey and
  Hittmeir, *A deterministic algorithm for finding r-power divisors*, Res. Number
  Theory **8** (2022), no. 94 (ANTS XV; arXiv:2202.12401), Thm 1.1: all $p$ with
  $p^r \mid N$, for $r \le \lg N$, in $O(N^{1/(4r)}(\lg N)^{10+\varepsilon}/r^3)$,
  deterministic. Their abstract: squarefreeness in $O(N^{1/8+\varepsilon})$,
  where "the best rigorous bound for this problem was $O(N^{1/6+\varepsilon})$"
  (Pollard–Strassen, as surveyed by Booker–Hiary–Keating, who also give
  $O(N^{1/6 - c/\log\log N})$, practical only to $\sim10^{70}$). The worst case
  is $p \approx N^{1/(2r)}$, $q \approx N^{1/2}$; balanced $p^r q$ costs
  $N^{1/(r+1)^2}$ (their Remark 3.5, after Boneh–Durfee–Howgrave-Graham,
  CRYPTO '99). Gao–Feng–Hu–Pan (arXiv:2512.19076, Dec 2025) improve only the
  log factors. **Exponential in $\log N$.**
- **Conditional:** Booker–Hiary–Keating assume GRH for quadratic Dirichlet
  $L$-functions and output a square factor or a proof of squarefreeness; the
  running time is conjectured (their Conj 3.1, not proven even under GRH) to be
  $\exp[(\log N)^{2/3+o(1)}]$ — **subexponential, still super-polynomial.**
- **Heuristic:** Mulder, *Fast square-free decomposition of integers using class
  groups* (arXiv:2308.06130, 2023): $N = a^2 b$ in heuristic expected time
  $L_N[1/2]$ under conjectural assumptions (his Assumptions 3.4). By
  `work/cubefree.md` Prop 1.3 this also decides every $k$-free property.
- **Characterizations:** Gu–Martin (arXiv:1709.02411): for $N \ge 10$, $N$ is
  squarefree iff $A(k,N) = G(k,N)$ (counts of automorphic representations);
  computing $A$ needs the factorization. They write "we do not know any
  polynomial-time algorithm for testing squarefreeness."
- **Restricted model:** not detectable by bounded-depth circuits (§6;
  Shparlinski 2003).
- **$k$-free and cubefree:** for fixed $k$, $N$ is squarefree iff $N^{k-1}$ is
  $k$-free, so no fixed $k$ is easier in the worst case; the best known
  exponents are $N^{1/(4k)}$ (cubefree: $N^{1/12}$). Hales–Hiary
  (arXiv:2209.15586) give a decision-form "factor or prove $r$-power free" in
  $N^{1/(r+2)}$. Coron–Faugère–Renault–Zeitoun (CT-RSA 2016): $p^r q^s$ factors in
  polynomial time when $r$ or $s \ge (\log p)^3$. See `work/cubefree.md`.

No $\mathrm{poly}(\log N)$ algorithm — unconditional or under GRH — is known.

---

## 10. Reference index (by topic)

- **Surveys / open-problem lists:** Bach, *Intractable Problems in Number
  Theory*, CRYPTO '88 ([PDF](https://link.springer.com/content/pdf/10.1007/0-387-34799-2_7.pdf)) · Adleman & McCurley, *Open Problems in Number Theoretic Complexity II*, ANTS-I 1994.
- **In P:** AKS primality ([annals](https://annals.math.princeton.edu/2004/160-2/p12)) · Bernstein perfect powers ([AMS](https://www.ams.org/journals/mcom/1998-67-223/S0025-5718-98-00952-1)).
- **Factoring-equivalence:** Miller 1976 ($\varphi$) · Bach–Miller–Shallit 1986 ($\sigma$) ([PDF](https://cs.uwaterloo.ca/~shallit/Papers/spf.pdf)). Not known: $d$, $\omega$, $\Omega$, SEMIPRIME, quadratic residuosity (Goldwasser–Micali 1984).
- **Oracle factoring (structure factors, counts don't — §3.3):** Morain–Renault–Smith 2018 ([arXiv](https://arxiv.org/abs/1802.08444)) · Dąbrowski–Pomykała–Shparlinski 2019 ([arXiv](https://arxiv.org/abs/1912.00345)) · Maurer, Comput. Complexity 5 (1996) 237–247.
- **Quantum:** Shor 1997 · Li–Peng–Du 2012 squarefree decomposition ([arXiv](https://arxiv.org/pdf/1108.5848)) · Jacobi Factoring Circuit 2024 ([arXiv](https://arxiv.org/html/2412.12558v3)).
- **Lower bounds / randomness:** Green 2012 Möbius–$\mathrm{AC}^0$ ([arXiv](https://arxiv.org/abs/1103.4991)) · Sarnak 2011 Möbius randomness · Chowla conjecture.
- **Finite automata:** Coons 2010, *(Non)automaticity of number theoretic functions*, J. Théor. Nombres Bordeaux 22(2), 339–352 ([arXiv:0810.3709](https://arxiv.org/abs/0810.3709)): $\omega,\Omega$ not $k$-regular (Thm 3.4), $\lambda$ not $k$-automatic (Thm 1.4).
- **Generic-ring model (in-model, over-states hardness):** Shoup 1997 · Boneh–Venkatesan 1998 · Aggarwal–Maurer 2009 ([PDF](https://www.iacr.org/archive/eurocrypt2009/54790037/54790037.pdf)) · Jager–Schwenk, J. Cryptology 2013 ([PDF](https://link.springer.com/content/pdf/10.1007/s00145-012-9120-y.pdf)) — Jacobi ≡ factoring *generically* though Jacobi ∈ P.
- **Analytic statistics:** Hardy–Ramanujan 1917 · Erdős–Kac 1940 · Landau 1900 · Selberg–Delange method.
- **Squarefree status:** Booker–Hiary–Keating 2015 ([arXiv](https://arxiv.org/pdf/1304.6937)).

---

*Living document — extend as the project's threads surface new ideas and as
classifications are made. When you classify an idea, cite the section here it
matched.*
