# Compressed sensing of the exponent vector: why the sparsity prior doesn't save us

> **Audit 2026-11-30** ([audit](../audit/AUDIT-2026-11-30.md), [checklist](../REVIEW_CHECKLIST.md)). Restricted to the measurement models analysed (linear and the stated cheap measurements); it does not cover nonlinear efficient computations.

**Thread:** worker on `ideas/round2.md` **A3** — *compressed sensing of the exponent vector.*
**Target of the bet.** Write `N = ∏_p p^{a_p}`. The exponent vector `a = (a_p)` is
**`ω(N)`-sparse** (`ω ≤ log₂N`). Classical compressed sensing recovers a `k`-sparse
vector in `ℝⁿ` from `O(k·log(n/k))` **incoherent real linear measurements**. Here
`k = ω`, `n = π(N)`, so `O(ω·log N) = poly(log N)` measurements would suffice —
**if we had incoherent cheap ones.** The task: exhibit `ω·poly(log N)` cheap linear
measurements of `(a_p)` with bounded coherence (an RIP / incoherence certificate),
or prove none exist.

**Verdict.** None exist, and the reason is a sharp **three-way split** of the cheap
measurement space. The property that makes CS work — *many mutually-incoherent
**real** measurements with a tractable (convex/greedy) recovery* — is never present:
each cheap family satisfies at most two of the three requirements. This **upgrades
W4** ("cheap characters are rank 1") from a character-counting statement to a
measurement-geometry impossibility that covers **non-character** functionals: the
binding constraints are *realness* versus *finite-field* versus *the single
Archimedean line*, not incoherence per se. There is a genuinely incoherent cheap
family (it was missed by the rank-1 picture) — the Jacobi/power-residue challenge
matrix — but it lives over `𝔽₂`, where incoherence buys no polynomial recovery and
reveals only `a mod 2`.

This note proves the split, gives an exact mutual-coherence computation, an RIP
null-vector certificate, and numerics for all three cases. It also states the one
honest gap: a *full* classification of "cheap linear functional" is left as a framing
conjecture (the three families are the known instances).

Builds on `work/rank-descent.md` (W4, the Jacobi all-ones collapse) and
`work/reciprocity.md` (Thm 1, scalar magnitude collapse); this is their quantitative,
geometry-of-measurements form.

---

## TL;DR (one paragraph)

To recover an `ω`-sparse real vector you need `≳ ω` **incoherent real** measurements
and a **tractable** way to invert them. The cheap (`poly(log N)`-from-`N`) linear
functionals of `a` are exactly three families, and each fails one requirement.
**(i) `log N = Σ_p a_p log p`** is real but it is the *only* Archimedean functional
(multiplicity 1); recovering `a` from the single value `log N` is subset-sum over the
prime-log dictionary = **factoring**. **(ii) Dirichlet characters `χ(N)` mod `m ≤ M`**
give many real measurements, but every per-prime weight `χ(p)` is a function of
`p mod m`, so two primes congruent mod `lcm(1..M)` have **identical columns** —
**mutual coherence is exactly 1**, killing RIP for every `k ≥ 2`. **(iii) The Jacobi
challenge matrix `Φ_{c,p} = [(c|p) = -1]`** *is* incoherent (distinct primes
decorrelate, Weil), but it lives over `𝔽₂`: recovery is **sparse syndrome decoding**
(NP-hard worst-case, LPN on average), there is no `ℓ₁` relaxation, and it only exposes
`a mod 2` — the squarefree parity pattern, not `ω`. Realness + multiplicity + tractable
recovery never co-occur among cheap measurements.

---

## 1. Setup: the dictionary, the sparsity, and what "cheap measurement" means

The dictionary is the primes `p ≤ N`; the unknown is `a = (a_p)_{p ≤ N} ∈ ℤ^{π(N)}_{≥0}`
with `‖a‖₀ = ω(N)` and `‖a‖₁ = Ω(N)`, both `≤ log₂N`. A **measurement** is a linear
functional `L(a) = Σ_p w_p a_p`; it is **cheap** if its value on the specific input `N`
is computable in `poly(log N)` time **from `N` alone, without factoring**. The weight
vector `w = (w_p)` is the *measurement's column pattern*; the measurement matrix `Φ`
has one row per functional and column `φ_p = (w_p^{(j)})_j` per prime.

The CS recovery guarantees we are trying to invoke:
- **Mutual coherence.** `μ(Φ) = max_{p≠p'} |⟨φ_p,φ_{p'}⟩| / (‖φ_p‖‖φ_{p'}‖)`. `ℓ₁`/OMP
  recover every `k`-sparse `a` when `μ < 1/(2k-1)`.
- **RIP of order `k`.** `(1-δ)‖x‖² ≤ ‖Φx‖² ≤ (1+δ)‖x‖²` for all `k`-sparse `x`; `δ_k < 1`
  is necessary even for *information-theoretic* `k`-sparse identifiability (no two
  `k`-sparse vectors share an image iff `δ_{2k} < 1`).

**Which functionals are cheap?** An input `N` hands an algorithm exactly two kinds of
free data: its **residues** `N mod m` for small `m` (multiplicative/character data) and
its **Archimedean size** `log N` (one real number). Every cheap *linear* functional of
`a` we know factors through one of these, giving three families:

| Family | measurement | per-prime weight `w_p` | lives over |
|---|---|---|---|
| **Archimedean** | `log N = Σ_p a_p log p` | `log p` | `ℝ`, multiplicity 1 |
| **mod-`m` characters** | `χ(N) = ∏_p χ(p)^{a_p}` for `χ` mod `m ≤ M` | `χ(p)` (a function of `p mod m`) | `ℝ`/`ℂ`, many |
| **power-residue challenges** | `(c∣N) = ∏_p (c∣p)^{a_p}` for challenges `c` | `(c∣p)` (residue symbol) | `𝔽₂` (or `𝔽_ℓ`), many |

The claim of this note is that **these three are the whole cheap linear budget**, and
each fails CS for a different, provable reason. (Section 7 is honest that "these three
are the whole budget" is a framing conjecture, not a theorem.)

---

## 2. Obstruction I — the mod-`m` character family has mutual coherence **exactly 1**

Take **all** Dirichlet characters of all moduli `m ≤ M` (with `M = poly(log N)`, so
every `χ(N)` is cheap). For `p, p'` coprime to the moduli, orthogonality of characters
gives a closed form for the column inner product:

> **Lemma (coherence of the mod-`m` family).**
> `⟨φ_p, φ_{p'}⟩ = Σ_{m ≤ M} Σ_{χ mod m} χ(p)·\overline{χ(p')} = Σ_{m ≤ M,\ p ≡ p' (mod m)} φ(m)`,
> and `‖φ_p‖² = Σ_{m ≤ M} φ(m)`. Hence
> `μ(p,p') = [ Σ_{m ≤ M,\ m \mid (p'-p)} φ(m) ] / [ Σ_{m ≤ M} φ(m) ]`,
> and `μ(p,p') = 1` **iff** `p ≡ p' (mod\ lcm(1..M))`.

*Proof.* `Σ_{χ mod m} χ(p)\overline{χ(p')} = Σ_{χ} χ(p p'^{-1}) = φ(m)·[p ≡ p' \bmod m]`
by the orthogonality of the character group of `(ℤ/m)^×`. Sum over `m ≤ M`. Equality
with the norm forces `p ≡ p'` for **every** `m ≤ M`, i.e. mod their lcm. ∎

The coherence `μ(Φ) = max_{p≠p'} μ(p,p')` of the whole family is therefore `1`, and it
is attained: `lcm(1..M) =: Q = e^{ψ(M)} ≤ e^{O(M)}`, so for `M = O(log N)` we have
`Q ≤ N`, and every residue class mod `Q` coprime to `Q` holds **many** primes `≤ N`
(Dirichlet). Any two of them have **identical columns** across the entire mod-`m`
family. Identical columns mean `Φ(e_p - e_{p'}) = 0`: a **2-sparse null vector**, so the
RIP constant of order 2 is `δ_2 = 1` — the measurement family cannot even distinguish
`N` from an `N'` that swaps one prime factor for a congruent one.

This is exactly W4 ("the computable character data is the all-ones Jacobi functional")
made quantitative: not merely *rank 1 in the character space* but *mutual coherence 1
as a measurement matrix*, and the obstruction now covers the real and imaginary parts of
`χ(N)` for **all** Dirichlet characters, not just the quadratic one.

**Numerics** (`work/compressed_sensing.py`, Obstruction I; `M = 6`, `Q = 60`):
```
  prime p   prime p'   p==p' mod 60?   column(p)==column(p')?   coherence mu(p,p')
     7        67       yes (r=  7)          IDENTICAL             1.0000
    11        71       yes (r= 11)          IDENTICAL             1.0000
    13        73       yes (r= 13)          IDENTICAL             1.0000
    19        79       yes (r= 19)          IDENTICAL             1.0000
    23        83       yes (r= 23)          IDENTICAL             1.0000
  max coherence among primes in [5,120): 1.0000 at (7, 67)  (differ by 60 = lcm(1..6))
```

---

## 3. Obstruction II — within one residue class **all cheap real measurements** are 2-D

Obstruction I kills the mod-`m` family alone. The honest question is whether adding the
**Archimedean** measurement `log N` rescues recovery — it is the one cheap real
functional with distinct weights `log p ≠ log p'`. It does not, and the reason is a
dimension count that holds **information-theoretically**, not just for a sufficient
condition.

Fix a residue class `r mod Q` (`Q = lcm(1..M)`) and let `p_1 < … < p_t` be primes in it.
On this set:
- every mod-`m` real measurement (real/imag part of any `χ(N)`, `m ≤ M`) is **constant**
  (the weight `χ(p_i)` depends only on `p_i mod m = r mod m`);
- the only non-constant cheap real measurement is `log N`, contributing the column
  `(log p_i)_i`.

So the **entire cheap real measurement matrix restricted to `{p_1,…,p_t}` has rank ≤ 2**
(one constant direction ⊕ the log-axis). For `t ≥ 3` there is a `3`-sparse combination
`Σ c_i e_{p_i}` with `Σ c_i = 0` and `Σ c_i log p_i = 0` in the image's kernel — **no RIP
of order ≥ 3** — and more strongly, a set of `t` primes in one class is **set-
indistinguishable** by all cheap real measurements once `t > 2`. The sparsity prior does
not help because the collision set is enormous: class `1 mod 60` already contains **4 864
primes below `10⁶`**, vastly more than any `ω`. A `k`-sparse `a` supported inside one
residue class is unrecoverable from cheap real measurements for `k ≥ 3`.

The lone escape — use `log N` at full precision — is a trap: `log N` at `poly(log N)`
bits *is* `N`, and "find the sparsest `a` with `Σ_p a_p log p = log N`" is **subset-sum /
integer-relation over the prime-log dictionary**, whose sparsest solution is the
factorization itself (cf. `prime-counting-framing`: LLL recovers only the smooth part).
One real measurement cannot linearly separate a `k`-sparse vector; using its *value*
to recover `a` is factoring.

**Numerics** (`work/compressed_sensing.py`, Obstruction II):
```
  Primes == 1 (mod 60):  [61, 181, 241, 421, 541, 601]
  mod-m character columns (p mod m, m=1..6):  all = [0,1,1,1,1,1]   (1 shared vector)
  Full cheap-real measurement matrix on these 6 primes:  rank 2  (<= 2)
  Class 1 mod 60 contains 4864 primes below 1,000,000   (>> any omega)
```

---

## 4. Obstruction III — the incoherent cheap family lives over `𝔽₂`

The rank-1 picture (W4) suggested *no* incoherent cheap measurements exist. That is
**false**, and spotting the counterexample is the main new content here. Take challenges
`c` and the matrix

> `Φ_{c,p} = [\,(c\mid p) = -1\,] ∈ 𝔽₂`,  measured value  `y_c = Σ_p a_p Φ_{c,p} = [\,(c\mid N) = -1\,]`,

computable from `N` by the Jacobi symbol `(c|N)` — **no factoring**. The columns
`φ_p = ((c_i|p))_i` are quadratic-character strings of *distinct* primes, which
**decorrelate** (Weil bounds on character sums): the matrix is genuinely **incoherent**.

**Numerics** (`work/compressed_sensing.py`, Obstruction III; `150 × 61`):
```
  mutual coherence (centered +-1 lift):  max = 0.293,  mean = 0.064
  1/sqrt(m) = 0.082   => columns are INCOHERENT (distinct primes decorrelate)
```

So why is the project not over? Because **incoherence over `𝔽₂` is worthless for
polynomial recovery**:

1. **No convex relaxation.** `ℓ₁` minimization, OMP, and the whole RIP→recovery pipeline
   are theorems about `ℝ`/`ℂ`. Over `𝔽₂` there is no norm to relax. Recovering a
   `k`-sparse `a` from `y = Φa` over `𝔽₂` is **sparse syndrome decoding of a random
   linear code**: NP-hard in the worst case (Berlekamp–McEliece–van Tilborg 1978), and
   average-case hard — it *is* Learning Parity with Noise, the hardness assumption under
   code-based cryptography. Incoherence (= the code has good distance) is exactly what
   makes the code a *good* code and the decoding *hard*, not easy.
2. **It only sees `a mod 2`.** `(c|N)` is a quadratic symbol, so `Φ` measures `a mod 2`:
   the exponents are collapsed to parities. Even a free decoding oracle would return the
   squarefree parity pattern, from which `ω` is **not** recoverable (a prime with even
   exponent is invisible).

**Numerics** (same block): for `N = 11011 = 7·11²·13`, the true support is `{7,11,13}`
but `a mod 2` has support `{7,13}` — the `11²` is invisible — and `Φ(a mod 2)` equals the
Jacobi syndrome of `N` exactly. The incoherent system faithfully, cheaply measures the
one thing that both hides `ω` and resists inversion.

(The same holds for `ℓ`-th power-residue symbols: incoherent over `𝔽_ℓ`, recovery is
syndrome decoding over `𝔽_ℓ`, and it sees only `a mod ℓ`.)

---

## 5. The theorem this assembles (W4, upgraded to measurement geometry)

> **Three-way obstruction.** Every cheap linear measurement of the exponent vector
> `a = (a_p)` belongs to one of three families, and compressed sensing of `a` fails on
> each for a distinct, provable reason:
>
> | requirement for CS | Archimedean (`log N`) | mod-`m` characters | Jacobi/power-residue |
> |---|:--:|:--:|:--:|
> | real-valued | ✅ | ✅ | ❌ (`𝔽₂`) |
> | multiplicity `≥ k` | ❌ (unique) | ✅ | ✅ |
> | incoherent (RIP) | — | ❌ (`μ = 1`) | ✅ |
> | tractable recovery | ❌ (= factoring) | ❌ (no RIP) | ❌ (syndrome decoding) |
> | reveals `ω` | if solved: yes | — | ❌ (only `a mod 2`) |
>
> No cheap family is simultaneously real, of multiplicity `≥ 2`, and tractably
> invertible. Hence no `O(ω·poly(log N))` cheap measurement system satisfies the CS
> recovery hypotheses for `a`, `ω`, or `Ω`.

This is **strictly stronger than W4**. W4 observed that the cheap *character* data is
rank 1. The measurement-geometry statement says *why the sparsity prior — the whole point
of invoking CS — cannot rescue the situation*: the incoherent measurements that CS
demands **do** exist, but only over finite fields where "incoherent" means "good code"
means "hard to decode" and "sees only `a mod ℓ`"; the real measurements that CS can
actually invert are either coherent (mod-`m`, `μ=1`) or singular (`log N`, multiplicity
1 = factoring). The obstruction is now about the *arithmetic of the value field* and the
*Archimedean/finite dichotomy of what `N` reveals*, so it covers **non-character** cheap
functionals too, which W4 did not.

---

## 6. Why this was the predictable outcome (ties to the four walls)

- **W1 (CRT collapse).** The mod-`m` weights `χ(p)` are functions of `p mod m`; two
  primes in the same class mod `lcm(1..M)` are CRT-indistinguishable to all cheap
  residues — this is precisely the coherence-1 collision of §2.
- **W2 (averages, not pointwise)** / **W3 (small counts not samplable).** CS was the
  designated *anti-W3* escape: use the smallness of `ω` as a prior instead of sampling.
  §3 shows the prior is defeated not by sampling cost but by **non-identifiability** —
  the cheap real measurement image is 2-dimensional on each residue class, so the
  information simply is not present at any sample size.
- **W4 (cheap characters rank 1).** §2 + §5 are W4 restated as mutual coherence 1 and
  then generalized past characters to all real cheap functionals via the realness/finite
  split.

The one structural fact that keeps the broader project alive (`triage.md` §3.4: no bare
*count* oracle is known to factor) is untouched here — this note constrains **linear
measurement** routes, not counting oracles or division-free global integers (A1).

---

## 7. What this closes, and the honest gap

**Closed (don't re-propose):**
- "Find `ω·poly(log N)` incoherent cheap **real** linear measurements of `(a_p)`" — the
  real cheap functionals are the Archimedean line (multiplicity 1) ⊕ the mod-`m`
  family (coherence 1); no incoherent real family of multiplicity `≥ 2` exists (§2–§3).
- "Use `ℓ₁`/OMP sparse recovery on cheap measurements" — the incoherent cheap family is
  over `𝔽₂`/`𝔽_ℓ` where recovery is syndrome decoding and the measurement is `a mod ℓ`,
  not `ω` (§4).
- Using `log N` at full precision to recover `a` = subset-sum over prime-logs = factoring
  (§3).

**The honest gap (framing conjecture, = the project's core open problem):**
> *Classify* the cheap linear functionals of `a`. This note proves the obstruction for
> the three known families and conjectures they are exhaustive — i.e. every
> `poly(log N)`-computable linear `Σ_p w_p a_p` factors through `{N mod m : m ≤ poly}`
> (⇒ coherence 1 or finite-field) or through `log N` (⇒ multiplicity 1). A proof that no
> *fourth* kind of cheap real incoherent functional exists would turn the three-way split
> into a genuine lower bound. This is `≈` the project's hardness heart and is left open.

**Not covered (possible residue, for a future thread):** **nonlinear** or **adaptive**
cheap measurements (gcd's with structured numbers, products `N mod m` used
multiplicatively, sequential queries). CS theory is linear; a nonlinear cheap probe is
outside this note's model and is the only direction it does not foreclose. The
`𝔽_ℓ`-syndrome-decoding hardness in §4 is also average-case *conjectural* (LPN), though
the worst-case NP-hardness is unconditional.

---

*Reproduce:* `python3 work/compressed_sensing.py` (prints the three obstruction blocks
above; sympy is used only to enumerate primes and label the true exponent vector, never
inside a cheap measurement).
