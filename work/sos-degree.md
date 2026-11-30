# The SOS / Lasserre degree of "N is not a semiprime"

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Empirical, at the small sizes reachable; as the note itself says, the degree growth is not hardness evidence.

**Thread role:** idea-worker, round 3 — idea **A3** of `ideas/round3.md`
(proof complexity / SDP).
**Target.** Turn the project's recurring, informal **count-vs-witness cliff** into a
*quantitative* object: the **sum-of-squares (Lasserre) degree** needed to certify, from
a bit-level multiplication encoding, that an `n`-bit `N` is **not** a product of exactly
`k` nontrivial factors (the semiprimality / `Ω(N) ≤ 2` question, and its calibration
cousin, primality). A **constant-degree** certificate would be a `poly(log N)` algorithm.
The hoped-for reading was "**growing** degree = hardness evidence in a strong, mature proof
system" — but see the one-line result: the in-P control shows the same growth, so that
reading does **not** survive, and the honest contribution is narrower (§3a, §6).

**One-line result (corrected — the headline I first drew was wrong).** The SOS degree to
refute a false factorization does grow with size — but it grows **identically for an
in-P control and for the believed-hard target**, so *growth by itself is not hardness
evidence.* Primality (which **is** in P, by AKS) needs degree 4 at `n≤4` bits and degree 6
at `n=5–7`; non-semiprimality needs **exactly the same degree at every matched bit-length**
(`n=4`: 4 vs 4; `n=5`: 6 vs 6; `n=6`: 6 vs 6 — §3a). The *only* reading that would signal
hardness — a **degree gap** between the hard problem and the easy control at equal size —
is **absent in all the data I could reach.** This is the exact overstatement the literature
scout already flagged for generic-ring lower bounds (Jager–Schwenk: the Jacobi symbol is
generic-ring-*hard* yet sits in P): hardness in a **restricted model** — a generic ring, or
here a **bounded-degree proof system** — is not hardness. **The surviving, framing-independent
deliverable** is the explicit **pseudo-expectation** the SDP returns below the refuting
degree: a `poly`-describable "ghost factorization" satisfying every degree-`d` constraint
(including `Ẽ[a·b·c]=N`) yet realizable by no integer — a concrete, SDP-constructible
instance of the count-vs-witness cliff. It is a real object; it is **not** a lower bound,
and I do not claim `ω ∉ P` from it. §6 is the honest ledger.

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

**What this would mean, and the trap.** Deciding "`Ω(N) ≤ 2`" is **not known to be in P**
and is believed roughly factoring-hard, so a *constant*-degree certificate would contradict
a widely-held belief, and we do observe growth, not constancy. The tempting conclusion —
"growth ⇒ hardness evidence" — is **wrong**, and §3a shows why from this file's own data.

---

## 3a. The control kills the hardness reading — no primality↔semiprimality degree gap

SOS degree growth is only hardness evidence if the **hard** problem needs **more** degree
than an **easy** control at the same size. The §2 primality curve **is** that control
(primality ∈ P via AKS). Lining the two systems up by bit-length:

| `n` (bits) | primality (`u·v=N`) min degree | non-semiprimality (`a·b·c=N`) min degree | **gap** |
|---:|:--:|:--:|:--:|
| 4 | 4 (`N=11`) | 4 (`N=15`) | **0** |
| 5 | 6 (`N=17`) | 6 (`N=21`) | **0** |
| 6 | 6 (`N=37`) | 6 (`N=35`) | **0** |

**[empirical]** At every bit-length I could reach, the believed-hard problem refutes at the
**same** degree as the in-P problem. **There is no gap.** So the degree growth in §3 is not
a signature of semiprimality's hardness — it is the generic weakness of the bounded-degree
SOS relaxation on *this bit encoding*, shared by an easy problem and a hard one alike.

This is precisely the cautionary pattern the project's literature scout recorded for the
**generic-ring model** (Jager–Schwenk): the Jacobi symbol is provably hard for a generic
ring algorithm, yet it is computable in P — so "hard in a restricted model" ≠ "hard." A
**bounded-degree proof system is a restricted model in the same sense**, and primality is
the in-system witness that its degree bounds overstate difficulty. The lesson transfers
cleanly: an SOS degree lower bound, even a proved asymptotic one, would **not** by itself be
evidence that `ω ∉ P` — it would have to be a lower bound *beyond* what primality (or any
in-P factorization predicate under the same encoding) already incurs.

*Caveat on the control.* The two systems differ in shape (2 blocks vs 3), so the matched-
degree coincidence is a cross-system comparison, not a within-system controlled gap. It is
enough to **withdraw** the hardness claim (the hard problem is demonstrably no harder than
the easy one here); it is **not** enough to assert a theorem that the gap is exactly zero.
A within-system control (§7) is the way to make the gap measurement airtight.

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

**Not special to the hard side.** The identical phenomenon occurs for *primality* (a prime
`N` has a degree-4 pseudo two-factorization that degree 6 destroys — §2/§3a), so the ghost
object illustrates the cliff **equally** for the easy and the hard problem. Its value is as
a tangible instance of "bounded-degree SOS cannot see non-(semi)primality," not as evidence
that semiprimality specifically is hard.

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
- **Degree growth is NOT hardness evidence** (the headline correction). The in-P control
  (primality, AKS) shows the **same** growth, at the **same** degree per bit-length, with
  **no gap** to the believed-hard target (§3a). Reading growth as hardness repeats the
  generic-ring overstatement (Jager–Schwenk: Jacobi is generic-hard yet in P); a bounded-
  degree proof system is a restricted model in the same sense. Only a degree **gap beyond
  the in-P baseline** could signal hardness, and none is observed. **[empirical]**
- **Not a proof that `ω ∉ P` or that semiprimality `∉ P`.** Even a *proved* asymptotic SOS
  lower bound would bound the **SOS-via-this-encoding** route only — and, per the previous
  bullet, would have to exceed the primality baseline to mean anything about the hard side.
  This is the *method-scoped* character of `hardness.md` Theorem 1 ("hard *for character
  methods*") and `oracle-separation.md` (GCC-conditional). Other algorithms are untouched.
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

Idea A3 *predicted* "SOS degree grows with size (hardness)." The first half is confirmed;
the **"(hardness)"** half is **withdrawn** by this file's own control (§3a). The meaningful
quantity is not the degree but the **gap to the in-P baseline**, and the right targets are
about that gap:

1. **Measure a within-system gap (the airtight control).** The §3a comparison is cross-
   system (2-block vs 3-block). Build one system that discriminates an easy predicate and a
   hard one at identical encoding — e.g. refute "`N` is a `k`-th power" (easy, in P) vs
   "`Ω(N) ≤ k`" in the **same** `k`-block layout — and measure whether their degrees ever
   separate. **A nonzero, growing gap would be the real signal; the current data predicts
   zero.** This is the high-value experiment, and it is the one that could still turn up
   something, because a zero gap at every size would itself be a clean structural statement
   ("SOS cannot tell the hard factor-count predicates from the easy ones at any bounded
   degree").
2. **Prove whatever the gap is.** If the gap is provably zero (likely), that is a tidy
   negative: the count-vs-witness cliff is **invisible to bounded-degree SOS on the bit
   encoding** — it collapses onto the same degree as primality. If a gap exists, prove its
   growth (knapsack / PHP pseudo-calibration template) *relative to the primality baseline*,
   not in absolute degree.
3. **Push the empirical ceiling** with a symmetry-reduced solver: the block symmetry (§4)
   lets the SDP be reduced by the encoding's `S`-symmetry, buying degree-8/10 points — but
   now to measure the **gap**, not the absolute slope.

So the surviving deliverable is honest and smaller than A3 hoped: an explicit pseudo-
expectation (a real object), a measured **absence of a hardness gap** at reachable sizes,
and a sharpened next question — *is the primality↔semiprimality SOS-degree gap ever
nonzero?* — that the naive "degree grows" framing had hidden.

---

## 8. Relation to the project's walls

- **Orthogonal to W1–W4.** Those bound *measurements* of `N` (magnitude, character, rank);
  this bounds *proofs*. A3 is the proof-complexity cousin of the round-2 certificate idea,
  made quantitative. It neither evades nor is blocked by W1–W4 — it is a different axis.
- **Sharpens — and partly deflates — the count-vs-witness cliff** (`oracle-separation.md`
  §6; C6 of `round3.md`): the cliff was a qualitative observation ("count the CRT blocks =
  easy, exhibit one = factor"). It now has an explicit fooling `Ẽ` at small sizes — but also
  a negative: bounded-degree SOS on the bit encoding assigns the **same** degree to the easy
  (primality) and hard (semiprimality) sides, so the cliff is **invisible** to this proof
  system at the degrees reached. A route that "cannot see" the cliff is a clean calibration
  result, in the spirit of the project's other "route X = already-known-wall" lemmas.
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
