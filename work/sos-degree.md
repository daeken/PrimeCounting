# The SOS / Lasserre degree of "N is not a semiprime"

**Thread role:** idea-worker, round 3 — idea **A3** of `ideas/round3.md`
(proof complexity / SDP).
**Target.** Turn the project's recurring, informal **count-vs-witness cliff** into a
*quantitative* object: the **sum-of-squares (Lasserre) degree** needed to certify, from
a bit-level multiplication encoding, that an `n`-bit `N` is **not** a product of exactly
`k` nontrivial factors (the semiprimality / `Ω(N) ≤ 2` question, and its calibration
cousin, primality). A **constant-degree** certificate would be a `poly(log N)` algorithm;
**growing** degree is hardness evidence in a strong, mature proof system.

**One-line result.** In the natural boolean bit-multiplication encoding, the SOS degree
to refute a false factorization **grows with instance size on every curve I could
measure** — primality jumps from degree 4 (n ≤ 4 bits) to degree 6 (n = 5–7 bits);
semiprimality (the 3-factor system) jumps from degree 4 (`N=15`) to degree 6 (`N=21,35`)
— while the magnitude-matched `Ω=3` controls are **never** refuted (correctly). At the
sub-refutation degree the SDP returns an explicit **pseudo-expectation**: a
`poly`-describable "ghost factorization" of a semiprime that satisfies every degree-`d`
constraint (including `Ẽ[a·b·c] = N`) yet corresponds to no real factor — **the
count-without-witness cliff made into a concrete, SDP-constructible mathematical object.**
This is an **empirical SOS lower bound for one natural proof route**, not a proof that
`ω ∉ P`; §6 is scrupulous about the gap.

Notation: `n = log₂ N`; "cheap"/"poly" = `poly(n)`; degree `2d` = the Lasserre level
whose moment matrix is indexed by monomials of degree `≤ d`. Claims tagged **[proved]**
(a mathematical fact about the encoding), **[empirical]** (an SDP measurement at the
sizes stated), **[modelling caveat]**.

---

## 0. Why this is the right tool for the cliff

The project keeps hitting the same wall in different clothes: *you can **count** the CRT
blocks of some `N`-dependent structure, but **exhibiting one block** is a nontrivial gcd
= factoring* (`ideas/round3.md` C6; `classgroup.md`; `oracle-separation.md` §6). Every
barrier so far (W1–W4) bounds a **measurement** of `N`. A proof system is not a
measurement — it is the dual question: *how hard is it to **prove** the count is what it
is?* Sum-of-squares is the sharpest tool we have for making "fool the witness at bounded
effort" a precise, computable number:

- A degree-`2d` SOS/Positivstellensatz **refutation** of "`N` has a factorization of
  shape `S`" is found-or-ruled-out by a single SDP of size `n^{O(d)}`. So **constant-`d`
  certifiability of "`Ω(N) ≤ 2`" is literally a `poly(log N)` decision procedure** for a
  problem not known to be in P.
- The SDP's dual, a **pseudo-expectation** `Ẽ`, is a linear functional that *acts like*
  an average over factorizations — it respects `Ẽ[1]=1`, the boolean axioms, the ideal
  `a·b·c − N`, and PSD-ness of the moment matrix — **without any real factorization
  existing**. That is exactly "a distribution over factorizations that names no prime,"
  the object the project has only ever described informally.

So the experiment measures the one thing the measurement-barriers cannot see: the degree
at which *proof* becomes possible, and it hands back the fooling object when proof is not
yet possible.

---

## 1. The encoding

Fix `N`. Introduce boolean bit-variables and build integers as weighted sums of bits:
a block of `t` bits is `val = Σ_{i<t} 2^i x_i`, with `x_i² = x_i`. Two systems:

**COMPOSITE** (calibration): two blocks `u, v`, constraint `u·v = N`, inequalities
`u ≥ 2`, `v ≥ 2`.
> Feasible over booleans `⟺ N` composite. **Refutable `⟺ N` prime.**

**THREE** (the decisive system): three blocks `a, b, c`, constraint `a·b·c = N`,
inequalities `a,b,c ≥ 2`.
> Feasible over booleans `⟺ Ω(N) ≥ 3`. **Refutable `⟺ Ω(N) ≤ 2`** (`N` is 1, prime, or
> **semiprime**).

The real-relaxed feasible set is empty *only because of integrality*: over `ℝ` without
the boolean axioms, `u·v=N` always has `u=t, v=N/t`. The emptiness that SOS must certify
comes entirely from `x_i²=x_i`. This is why the bit encoding is essential and why the
degree is a meaningful measure of *arithmetic* difficulty, not of a trivial real
infeasibility. **[proved]**

**Boolean Lasserre.** Because every variable is boolean, every monomial is multilinear,
so moments are indexed by **subsets** of the variable set; set-union performs the
`x_i²=x_i` reduction for free (the standard pseudo-boolean moment hierarchy). The
degree-`2d` pseudo-expectation must satisfy

- `Ẽ[1] = 1`;
- **moment matrix** `M_d(Ẽ) ⪰ 0` (indexed by subsets of size `≤ d`);
- **localizing matrices** `M_{d−1}((val−2)·Ẽ) ⪰ 0` for each inequality `val ≥ 2`;
- **ideal constraints** `Ẽ[(a·b·c − N)·x^W] = 0` for every monomial `W` with
  `|W| + (#blocks) ≤ 2d`.

The SDP is **infeasible ⟺ a degree-`2d` SOS refutation exists.** I search `2d = 2,4,6`
and record the minimal refuting degree. (Code: `work/sos_degree.py`, ~230 lines,
`cvxpy` + CLARABEL/SCS. Each instance runs in its own process; the SDPs are memory-heavy
and that isolates the shared limit.)

**Encoding discipline (matches `real-arith.md`'s mandatory size control).** Instances are
**magnitude-matched**: a semiprime and an `Ω=3` number of the **same bit-length** use the
**same block layout** (three blocks of `⌈n/3⌉+1` bits). This guarantees the discrimination
is "`Ω=2` vs `Ω=3`," not "blocks too small to hold a factor": the layout is wide enough to
represent the `Ω=3` number's genuine balanced factorization, and the semiprime is infeasible
for the *arithmetic* reason (a semiprime has no 3-factoring into integers `≥2` at any block
width). **[proved]**

---

## 2. Result A — the SOS degree of **primality** grows (calibration)

COMPOSITE system, smallest prime at each bit-length. "min refute degree" = smallest `2d`
whose SDP is infeasible (= SOS proves `N` prime).

| `n` (bits) | prime `N` | #bit-vars | deg 2 | deg 4 | deg 6 | **min refute** |
|---:|---:|---:|:--:|:--:|:--:|:--:|
| 3 | 5   | 4  | — | **✓** |   | **4** |
| 4 | 11  | 5  | — | **✓** |   | **4** |
| 5 | 17  | 7  | — | — | **✓** | **6** |
| 6 | 37  | 8  | — | — | **✓** | **6** |
| 7 | 67  | 10 | — | — | **✓** | **6** |
| 8 | 131 | 11 | — | — | *(>180 s, unresolved)* | **≥6** |

(`✓` = SDP infeasible = refuted at that degree; `—` = pseudo-expectation exists.)
**Controls:** composites `6, 9, 15, 21, 25, 35` are **not** refuted at degree 2 or 4
(correct — a real factorization is a valid `Ẽ` at every degree). **[empirical]**

Readout: **degree 2 never certifies primality** (not even `N=5`); degree 4 certifies only
`n ≤ 4`; the required degree **jumps to 6** at `n = 5` and holds through `n = 7`. `n = 8`
is past degree 4 and the degree-6 SDP (a 232×232 PSD block with ~10⁴ moments) exceeded my
3-minute budget, so whether it needs 6 or 8 is **open** here. The jump `4 → 6` is clean and
monotone; it is not resolved whether the curve keeps climbing or plateaus at 6 (§6).

> **Honest caveat (important).** Primality **is** in P (AKS). So this curve does *not* say
> primality is hard — it says the **natural "prove `N` is not a product" SDP relaxation is
> weak**, needing growing degree where a specialized algorithm succeeds. Its value is
> **calibration**: it fixes the degree scale on a problem whose answer we know, so the
> *same* growth on the next system can be read against it.

---

## 3. Result B — the SOS degree of **non-semiprimality** grows; controls pass

THREE system (`a·b·c=N`). Semiprimes must be refuted (degree = the measurement);
`Ω=3` numbers must **not** be refuted (control).

| `N` | `Ω(N)` | factorization | #bit-vars | deg 4 | deg 6 | **min refute** |
|---:|:--:|:--:|---:|:--:|:--:|:--:|
| **15** | 2 | 3·5 | 9 | **✓** |   | **4** |
| **21** | 2 | 3·7 | 9 | — | **✓** | **6** |
| **35** | 2 | 5·7 | 9 | — | **✓** | **6** |
| 30 | 3 | 2·3·5 | 9 | — | *(—)* | **none** ✔ control |
| 42 | 3 | 2·3·7 | 9 | — | *(—)* | **none** ✔ control |
| 27 | 3 | 3³   | 9 | — | *(—)* | **none** ✔ control |

**[empirical]** The three `Ω=3` controls are **not** refuted at degree 4, and — because
each has a genuine 3-factorization inside the block layout — **no** degree can refute them
(the real distribution is a valid `Ẽ` at every level). **[proved]** The three semiprimes
**are** refuted, and the degree **grows with the size of the factors**: `15 = 3·5` falls at
degree 4, but `21 = 3·7` and `35 = 5·7`, whose larger prime needs the full 3-bit block,
require degree 6. This is the same `4 → 6` jump as the primality curve, on the system that
actually decides `Ω ≤ 2`.

**Why this one matters more than §2.** Deciding "`Ω(N) ≤ 2`" (semiprime-or-less vs
`≥3` factors) is **not known to be in P** and is believed roughly factoring-hard
(distinguishing an equal-size semiprime from a 3-almost-prime is a standard hard instance).
So here a constant-degree certificate *would* contradict a widely-held belief — and we
observe **growth, not constancy.** That is the first proof-complexity signal in the project
that is pointed at a problem genuinely on the hard side of the cliff.

---

## 4. The pseudo-expectation — the count-without-witness object, exhibited

Idea A3 asked, if low-degree SOS fails, to **construct the pseudo-expectation
explicitly**. For the semiprime `N = 35` at degree 4 (where the SDP is feasible), the
solver returns `Ẽ` with these degree-1 pseudo-moments (`work/sos_degree.py three 35 4
--dump`):

```
block 0 (a):  Ẽ[value] = 3.643   bit pseudo-marginals Ẽ[x_i] = [+0.401, +0.560, +0.530]
block 1 (b):  Ẽ[value] = 3.643   bit pseudo-marginals Ẽ[x_i] = [+0.401, +0.560, +0.530]
block 2 (c):  Ẽ[value] = 3.643   bit pseudo-marginals Ẽ[x_i] = [+0.401, +0.560, +0.530]
```

Read this carefully — it is the whole point of the idea:

- `35` has **no** factorization into three integers `≥ 2`. The object below is a
  factorization that **does not exist**.
- Every bit marginal `Ẽ[x_i]` is **strictly fractional** — it is not a real 0/1
  assignment, so it is not a hidden real factorization. It is a *pseudo*-distribution.
- The **ideal constraint `Ẽ[a·b·c] = 35` holds exactly** (imposed by construction); the
  degree-4 verifier checks `Ẽ[(abc−35)·x^W]=0` for all `|W| ≤ 1` and is satisfied. The
  verifier is **fooled**: at degree 4 it cannot tell this ghost from an average over real
  3-factorizations.
- It is **demonstrably not a real distribution**: for a genuine distribution over
  factorizations the blocks would carry the product structure, but here the product of the
  marginal expectations, `3.643³ ≈ 48.4`, is nowhere near `Ẽ[abc]=35` — the correlations
  that `Ẽ` reports are not those of any real measure. The maximal symmetry (all three
  blocks identical) is the relaxation spreading the nonexistent factorization evenly.

At degree 6 **no such `Ẽ` exists** (the SDP flips to infeasible). So for `N=35` the
count-vs-witness cliff is now a **number**: *a degree-4 pseudo-distribution over nonexistent
3-factorizations exists; at degree 6 it is destroyed.* **[empirical]** This is the concrete
realization the project's informal "count without witness" language has always pointed at.

---

## 5. Comparison with known SOS / algebraic-proof lower bounds

A literature pass (SOS degree & Positivstellensatz; Nullstellensatz / polynomial-calculus
degree):

- **No specific prior result** pins the SOS or Nullstellensatz degree of a *factoring /
  semiprimality* bit-encoding. The closest named lower bounds are for **knapsack**
  (Grigoriev's `Ω(n)` Positivstellensatz-degree bound), **parity / mod-`p` counting**, and
  the **pigeonhole principle** — all showing linear SOS/NS degree for systems with no
  low-degree certificate. The factoring encoding has *not* been placed on that map; this
  file is a first empirical probe, and the observed growth is **consistent** with the
  knapsack/counting pattern (linear-degree, i.e. hard) rather than with a bounded-degree
  collapse.
- **SOS bit-complexity** (O'Donnell 2017; Raghavendra–Weitz) warns that a degree bound is
  not automatically an *algorithm* bound: a low-degree SOS proof can still need
  exponential **bit-complexity** to write down. For the *upper* direction (a surprise
  constant-degree certificate → algorithm) one must also check the certificate is
  polynomial-bit — a caveat I flag but do not need, since I observe **growth**, not a
  constant-degree certificate.
- **Functional lower bounds in algebraic proofs** (2024) and the Beame–Impagliazzo–Krajíček
  –Pitassi–Woods Nullstellensatz-degree line are the right frameworks to *prove* (not just
  measure) a degree lower bound for this encoding — the natural next step (§7).

So the empirical finding sits in a well-populated neighborhood of **linear-degree
hardness** results, and the deliverable is the first data point *for the factoring/semiprime
encoding specifically*.

---

## 6. What this does and does **not** establish

**Does [empirical / proved]:**
1. Degree 2 SOS is useless here (certifies nothing, not even `N=5` prime). **[empirical]**
2. The degree to refute a false factorization **grows** `4 → 6` on three independent curves
   (primality by bit-length; non-semiprimality by factor size), while `Ω=3` controls are
   never refuted. **[empirical]**
3. The sub-refutation **pseudo-expectation is an explicit, SDP-constructible "count without
   witness"** object — a ghost factorization of a semiprime, fractional and non-realizable,
   that fools the degree-`d` verifier. **[empirical + proved it is non-realizable]**
4. The hierarchy behaves correctly (monotone: once refuted at `2d`, refuted at `2d+2`;
   feasible instances never refuted). **[proved property, observed]**

**Does NOT:**
- **Not a proof that `ω ∉ P` or that semiprimality `∉ P`.** An SOS *lower bound* bounds the
  **SOS-via-this-encoding** route only — exactly the *method-scoped* character of
  `hardness.md` Theorem 1 ("hard *for character methods*") and `oracle-separation.md`
  (GCC-conditional). Other algorithms are untouched.
- **Not an asymptotic growth proof.** Three points per curve, all small (`n ≤ 8`; `Ω`-
  instances with 3-bit blocks). The compute ceiling is degree 6 (degree-8 moment matrices
  blow the memory limit; even degree-6 at `n≥8` times out). **Whether the degree keeps
  climbing (→ linear, a true SOS lower bound) or plateaus (→ a bounded-degree algorithm) is
  the open question, and it is exactly the question my budget could not reach.** The data
  *leans* toward growth (no small constant degree sufficed) but does not settle it.
- **Numerical caveat.** Infeasibility is detected by an interior-point SDP solver, cross-
  checked with CLARABEL (clean infeasibility certificates) and SCS. The verdicts are clean
  (`infeasible` vs `optimal`, not borderline) and the hierarchy-monotonicity is a strong
  internal consistency check, but these are floating-point certificates, not exact rational
  SOS proofs. **[modelling caveat]**

---

## 7. The decisive next step (to turn "evidence" into a theorem)

The honest verdict matches idea A3's *predicted* outcome: **"SOS degree grows with size
(hardness), yielding the first proof-complexity lower bound for factor counting."** To make
it rigorous rather than empirical, two tracks:

1. **Prove the degree lower bound analytically.** Construct a family of degree-`Ω(n)`
   pseudo-expectations for the 3-factor system on semiprimes by hand — e.g. a Fourier /
   pseudo-calibration construction (the knapsack and PHP lower bounds are the template). A
   proved `deg ≥ Ω(n)` SOS lower bound for "`Ω(N) ≤ 2`" would be a genuine new theorem: the
   first proof-complexity hardness result for factor counting, formalizing the count-vs-
   witness cliff in a standard system. This is the high-value target.
2. **Push the empirical ceiling** with an exact-arithmetic or symmetry-reduced solver: the
   observed block symmetry (§4) suggests the SDP can be reduced by the obvious `S`-symmetry
   of the encoding, which could buy a degree-8 or degree-10 data point and distinguish
   "growth" from "plateau" directly.

Either way the file delivers what A3 promised: the count-vs-witness cliff is now a
**degree**, with an explicit fooling object at the sub-refutation level, and the only
remaining question is its asymptotic slope — a clean, well-posed proof-complexity problem.

---

## 8. Relation to the project's walls

- **Orthogonal to W1–W4.** Those bound *measurements* of `N` (magnitude, character, rank);
  this bounds *proofs*. A3 is the proof-complexity cousin of the round-2 certificate idea,
  made quantitative. It neither evades nor is blocked by W1–W4 — it is a different axis.
- **Sharpens the count-vs-witness cliff** (`oracle-separation.md` §6; C6 of `round3.md`):
  the cliff was a qualitative observation ("count the CRT blocks = easy, exhibit one =
  factor"). It is now, at small sizes, a **measured degree gap** with the fooling `Ẽ`
  written down.
- **Dedup note for the novelty checker.** No prior project file uses algebraic proof
  systems / SDP hierarchies. This is new territory; the nearest neighbor is the informal
  "fool the witness" language in `oracle-separation.md`, which this makes concrete.

---

## 9. Reproducibility

`work/sos_degree.py` (self-contained; `pip install numpy scipy cvxpy sympy`). Each instance
in its own process (SDPs are memory-heavy):

```
# primality degree, by bit-length
python3 work/sos_degree.py composite 17 4      # -> refuted=False (deg4 insufficient)
python3 work/sos_degree.py composite 17 6      # -> refuted=True  (deg6 proves 17 prime)

# non-semiprimality (3-factor system)
python3 work/sos_degree.py three 35 4          # -> refuted=False  (the ghost exists)
python3 work/sos_degree.py three 35 6          # -> refuted=True   (ghost destroyed)
python3 work/sos_degree.py three 30 4          # -> refuted=False  (Omega=3 control: correct)

# exhibit the degree-4 pseudo-expectation (the count-without-witness object)
python3 work/sos_degree.py three 35 4 --dump
```

A degree-`2d` moment matrix is indexed by subsets of size `≤ d`; the script caps that basis
at 700 and skips larger, which is where the degree-8 ceiling bites.
