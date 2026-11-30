# Reviewer checklist

*Standing checklist for every referee, auditor and worker who labels a claim `[proved]`.
Adopted 2026-11-30 after an external review found that several of the project's "barriers"
were false as written. The dependency audit that applied it is
[`audit/AUDIT-2026-11-30.md`](audit/AUDIT-2026-11-30.md).*

Run the counterexamples first (standard library only, about one second):

```
python3 audit/counterexamples.py        # expect: 14/14 checks passed
```

The recurring failure was not bad algebra. It was **treating "the information is present in
this encoding" as if it meant "the encoding is useless for computing ω", or the reverse.**
Almost every withdrawn claim fails one of the cheap tests below.

---

## A. Acceptance criteria for a `[proved]` label

1. **Exact statement.** Name the size parameter, the input distribution (explicit intervals
   for the primes), the model of computation (deterministic or randomized, worst case or
   average case), the query grammar with its degree and coefficient bounds, the number of
   queries, and the success or indistinguishability requirement with its error term. Phrases
   such as "polynomial queries", "cheap observables" or "Erdős–Kac in sub-bands" are not
   definitions.
2. **Information is not computation.** If a claim says a quantity "is not a function of X",
   "is X-measurable" or "is independent of the factorization given X", first ask whether X
   determines N. If it does, the claim is either vacuous or false (§B, C1–C4, C13, C16). A
   complexity claim has to be about *efficient* extraction, and needs a proof of that.
3. **Restricted models stay restricted.** A result proved in the generic-ring model, the
   uniform-prime/CRT model, a query-only model, a finite-automaton model or a fixed family
   carries that model's name in every downstream use. Apply the trivial-function test (C15):
   if the model also makes an obviously easy function hard, its lower bounds say nothing
   specific about ω.
4. **Analytic inputs with ranges.** For every use of GRH, Bombieri–Vinogradov, Erdős–Kac or a
   sieve bound, write the modulus range and the interval length, and check that the main
   term beats the error term **at the moduli actually used**, including the combined modulus
   of joint events and of any conditioning (C6).
5. **Distributions are not simulations.** Convergence in law, a Gaussian limit or matching
   moments does not give total-variation closeness, and total-variation closeness of
   marginals does not give a joint simulation. A simulator must survive every polynomial-time
   test the distinguisher can run on public data: primality, perfect powers, small factors,
   repeated queries (C5, C11, C12).
6. **Say which oracle statement you mean.** "FACTOR ∈ FP^ω ⇒ FACTOR ∈ FP" is *oracle
   elimination*. It is not a separation, and it holds trivially if ω ∈ FP. An unrestricted
   "FACTOR ∉ FP^ω" would imply FACTOR ∉ FP and hence P ≠ NP. A restricted version must keep
   its restriction in the conclusion, and a randomized average-case argument proves a
   randomized average-case statement (C17).
7. **Dependency hygiene.** When a lemma fails, mark every claim that uses it. A note that
   acknowledges a gap cannot coexist with downstream `[proved]` labels.
8. **Classifications need proofs of exhaustiveness and exclusivity.** For "every X is A, B or
   C" or "there is no fourth case", test the degenerate members first: constant weights,
   identity maps, canonical representatives, trivial characters (C8, C9).
9. **Prior art before novelty.** Search before calling a result new (for example, ω and Ω not
   k-regular is Coons 2010).
10. **Briefing hygiene.** Never brief a worker to "close the sole remaining gap". That phrasing
    makes the worker inherit every earlier conclusion. A reviewer must be free to conclude
    that there are several gaps, that a theorem needs a weaker statement, or that a proposed
    distinction is meaningless.

---

## B. Standing counterexamples

Each entry gives the trap, the counterexample, where it bit this repository, and what a valid
argument has to do instead. C1–C14 are executable in `audit/counterexamples.py`.

**C1. Logarithmic reconstruction.** If |y − log N| < 2^{−n−4} for an n-bit N, then
|e^y − N| < 1/8, so rounding e^y recovers N. O(n) bits of log N are the whole input.
*Bit:* `work/real-arith.md` Lemma 0 ("ω is not a function of log N", from a one-bit size
window), SYNTHESIS's "log N is provably not it". *Instead:* ask whether some function of
log N is efficiently computable and determines ω. Coarse size control (fixing the bit length)
is a legitimate experimental control, not a theorem about log N.

**C2. One residue can be the whole input.** For odd n-bit N, a = 2^{n−1} is coprime to N,
a < N, non-adaptive, and N = a + (N mod a). Reading ⌊N/1⌋ or the low n bits does the same.
*Bit:* `work/jacobi-escape.md` Thm 2.2 ("RED residue data is ω-blind by Dirichlet"), and so
the O⁺ "decision" (Thm 4.1): with RED, O⁺ can recover N and run any polynomial-time
algorithm, so O⁺ contains P. *Instead:* Dirichlet's theorem is about an unbounded domain;
inside an n-bit window a modulus above 2^n leaves at most one candidate.

**C3. CRT on small moduli.** The residues of N modulo every prime q ≤ K determine N once
∏q > 2^n, which happens at K ≈ 0.7n (K = 743 for 1024-bit N). *Bit:* any claim that a
poly-size family of "congruence data" is ω-blind. *Instead:* fix the family and bound its
joint modulus below the input range, or argue computationally.

**C4. CRT on large moduli.** σ({N mod r : r > y}) = σ(N) for any y (take one prime r > N,
or enough primes just above y = n²). *Bit:* `work/gcc.md` Prop 1.3 and Thm 1 (𝒢-measurability
"kills adaptivity"; independence holds only in the fictional model where all residues are
independent), `work/consistency-gate.md` Lemma 1.2 (measurability with respect to all
residues), `work/general-queries.md` §2.1 (𝒢 contains N mod 2^{n+1} = N). *Instead:* a
model with independent residue coordinates needs an explicit transfer theorem with limits on
the joint moduli before it says anything about bounded integers.

**C5. Same Gaussian, opposite parity.** X ~ Bin(m, ½) conditioned on even and Y ~ Bin(m, ½)
conditioned on odd have identical first m − 1 moments and the same Gaussian limit, yet
disjoint supports (total variation 1). Equal means also do not control threshold tests
(m = 12: P(X ≥ 7) = 0.274 versus 0.500). *Bit:* `work/gcc-archimedean.md` Thm A's threshold
and Lipschitz corollaries, Thm B ("moment-determinacy gives the same Gaussian"), the
Erdős–Kac simulators of `gcc.md` Thm 2, `gcc-archimedean.md` Thm C and
`consistency-gate.md` Thm 3. Parity of a prime-factor count is exactly the kind of bit an
algorithm might exploit.

**C6. Ranges of analytic inputs.** For primes p, q ~ x = √N, the GRH error √x·log²(mx) beats
the main term x/φ(m) only for m ≲ N^{1/4}/log²N, which is also Bombieri–Vinogradov's level
on average. Products of k primes below z = N^{1/4−ε} have modulus up to N^{k(1/4−ε)}, outside
that range for k ≥ 2. A conditioned history of t residues has combined modulus ~2^{64t},
larger than N itself. *Bit:* `work/gcc-archimedean.md` Cor 4.3 and Thm B, `work/gcc.md` §2.1,
`work/adaptive-schedule.md` Lemma 2(b) and the post-GRH "single-modulus AP" claim, and the
SYNTHESIS statement that GRH makes the modular coordinate unconditional. *Note:* a bilinear
argument does better for a single modulus (see the audit, §4: under GRH,
#{pq ≡ ρ (mod r)} is equidistributed for r ≤ N^{1/2−ε}), but it still does not cover joint
events, the giant prime, or conditioning.

**C7. ω versus Ω.** SEMIPRIME is Ω(N) = 2. ω(12) = 2 but Ω(12) = 3, and N = p²q has ω = 2,
is not a perfect power, and is not a semiprime. *Bit:* old SYNTHESIS §1 table,
`work/oracle-separation.md` §6 ("ω ∈ P ⇒ SEMIPRIME ∈ P after one perfect-power peel"),
`literature/known.md` §1 and §8.

**C8. Constant and congruence prime weights.** g ≡ 1 is a congruence weight (constant in p
mod M) and gives F = Σ_{p|N} g(p) = ω. With g(p) = 1[p ≡ 1 (mod 4)], F(65) = 2 and F(21) = 0
although 65 ≡ 21 (mod 4); the script also finds semiprimes congruent modulo 60060 with F = 2
and F = 0. *Bit:* `work/additive-functional.md` Thm 2, whose cells are neither exclusive nor
blind, and whose "LEAK" and "COLLAPSE" questions are information questions (N already
determines its factors; every F(N) is a function of N).

**C9. Canonical representatives.** An algorithm may fix a lift convention. The [0, N) lift of
the matrix [[1, 1], [0, −1]] over ℤ/N has determinant N − 1, which recovers N. The symmetric
lift gives −1. Dependence on the convention does not show absence of information under the
chosen convention. *Bit:* `work/integer-rank.md` Thm 2.

**C10. Valuations.** Exact division is not set difference of prime supports: 147/gcd(147, 35)
= 21 still contains 7. Whether 7 divides (N + 1)/gcd(N + 1, 7) depends on N mod 49, not
N mod 7. *Bit:* `work/consistency-gate.md` Lemma 1.2's proof ("division ⟺ set difference").

**C11. Repeated queries across a hybrid boundary.** In a hybrid where queries 1..j are
simulated and the rest are real, the continuation can repeat query j and compare. On a toy
run, the test [a₁ = a₂] passes with probability 1 in the all-real and all-simulated (memoized)
worlds and 0.25 in the mixed one. *Bit:* `work/adaptive-schedule.md` Thm 1, whose δ_j is not
a single-query quantity because the continuation keeps oracle access. *Instead:* order the
hybrids so the simulator continues from real answers, which requires sampling from the
conditional law given those answers; that is the adaptive problem restated, not dissolved.

**C12. Public-atom checks.** A simulator that samples ω of a public integer from an Erdős–Kac
or Poisson law fails polynomial-time checks: is the large part 1, a prime power (count = 1),
or composite and not a prime power (count ≥ 2)? On 64-bit semiprimes with Q = N + 1, the
check accepts the true answer always and the sampled answer about 45% of the time. For a
constant query P (a known prime) the sample equals 1 only about 30% of the time. *Bit:*
`work/gcc.md` Thm 2, `work/gcc-archimedean.md` Thm C, `work/consistency-gate.md` Thm 1
("every consistency relation a distinguisher can derive") and Thm 3. *Lesson:* indistinguishable
simulation of ω on public integers presupposes that ω is pseudorandom on them, a strong
hardness assumption about ω itself.

**C13. "A function of N mod D" with D growing.** Jacobi symbols (q | N) for the first 40 odd
primes q separate every non-square odd 15-bit N (8160 distinct vectors, none mixing different
ω); for 4 primes, all 81 vectors mix ω. A family of poly(n) symbols is a function of N mod D
only for a D that grows with the family and can exceed N. *Bit:* `work/higher-reciprocity.md`
Proposition (generalized rank bound), whose "fixed D" step needs |S| = O(1).

**C14. A conjunction over prime powers can carry count information.** N | a^N − a for every a
holds for the Carmichael numbers 561, 1105, 1729 and, by Korselt, never for a squarefree
semiprime: composites passing it have at least three prime factors. *Bit:*
`work/jacobi-escape.md` Thm 3.2's inference from "conjunction over p^a ‖ N" to "reads only the
ω = 1 shell".

**C15. Trivial-function test for restricted models.** On the hard core N = pq, a split-free
generic-ring program's run is independent of N (Theorem G), so it cannot output N mod 3 or
the top bit of N, which are trivially in P. *Bit:* `work/unified-barrier.md` Thm G and every
"split-or-blind" use of it. In-model hardness of ω is real but says nothing specific about ω.

**C16. A simulator that receives N.** If a polynomial-time simulator is given N, it can run
the algorithm whose view it is simulating, so "the view is simulable from N" is automatic,
and I(view; factorization(N) | N) = 0 because N determines its factorization.
*Bit:* `work/unified-barrier.md` OCC and Thm R (vacuous hypothesis, invalid conclusion).
`work/gcc.md` §4 makes this point correctly for one case; it recurs elsewhere.

**C17. Oracle elimination versus separation.** See A.6. *Bit:* old SYNTHESIS §4.3 ("ω ∈ P ⇒
FACTOR ∈ P fails in that model"), `work/general-queries.md` Claim 2.1 (states that simulation
makes the elimination "fail"; simulation would make it hold).

**C18. Literature status labels.** φ and σ are factoring-equivalent (Miller 1976;
Bach–Miller–Shallit 1986). d(N) is not known to be. Quadratic residuosity reduces to
factoring, but the converse is open. SEMIPRIME (Ω = 2) is open and not known to be
factoring-equivalent. *Bit:* old SYNTHESIS §2 (d "factoring-equivalent" and also "no such
result"), `literature/known.md` §1, §7, §8, `work/semiprime-aks.md` ("QR = factoring-hard").

---

## C. What survives these checks (for calibration)

These passed: gcd(f(N), N) = gcd(f(0), N) for f ∈ ℤ[x]; coprime bases by factor refinement
(Bach–Driscoll–Shallit; Bernstein); the large-factor bound #{r > z prime : r | Q} ≤ log Q/log z
(constant only when deg f = O(1) and log of the coefficients is O(log N)); the
arithmetic-derivative leak (pq)′ = p + q; the Ramanujan-sum identity ω(n) = Σ_p (1 + c_p(n))/p;
the class-group identity r₂(Cl(−4N)) = ω − 1 + [N mod 8 ∈ {0, 1, 5}] (classical genus
theory); the downward reduction T_k(2^{k−j}N) = T_j(N) for Ω-tests; and the experiments, within
the features, sizes, distributions and classifiers they actually tested. Details are in the
audit, §5.
