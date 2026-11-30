# Rerun: algebraic identities and structures for SEMIPRIME / Ω(N)

Idea generator, algebra lens (AKS-type identities, (Z/N)*, elliptic curves and ECPP,
class groups, quaternion algebras, Galois theory, λ-rings/Witt vectors, formal groups,
matrix rings, representation theory). Fresh rerun; the earlier ideation ran on a
weaker fallback model.

**Summary.** Five structural facts (§1) organise the algebra lens: Z/N-linear algebra
reads ranks, while ω lives in cardinalities; AKS-type identities see the cofactor only as
an exponent in the other characteristic; residue leakage factors N; only unipotent-like
groups have a known order over Z/N; and constant-count points are factor witnesses.
Sixteen candidates follow (§2). **Top 5** (§5): C2+C16 (cofactor predicates: the AKS
question made precise, with Korselt as a working but sparse example), F3+C1 (any
guess-indexed semiprime identity is a factoring algorithm), C5 (ω as a rank:
SL_2(Z[1/N]) = ⟨S, T, diag(N, N⁻¹)⟩ has vcd 1+ω), C4 (μ(N) via Zolotarev and
quaternions), and C3 (the function-field mirror). I also found an audit correction:
Korselt-type properties *are* Lagrange-testable, and mixed tori accept twin-prime
semiprimes (P9). Probes are in `ideas/rerun-algebraic/probes.py`; all 8 pass.

**How this was written.** §1–§2 were drafted *blind*, before I read anything in the
repo, as the brief required. §3 was added afterwards and marks overlaps with
`ideas/*.md` and `SYNTHESIS.md` (which the external review says contains errors).

**Rules I held myself to** (these are the external review's acceptance criteria):
* Separate *information present* from *efficiently extractable*. Every obstruction
  below says which one it is. Most are extraction obstructions.
* A restricted-model statement stays restricted. When I say "this family of
  computations can't see X", I name the family.
* No "barrier ⇒ direction closed" leaps. A closed *mechanism* is not a closed *direction*.

Notation: N is odd, not a perfect power, and has no prime factor below poly(log N).
For readability most of the algebra below treats squarefree N, where CRT counts are clean
products. SEMIPRIME means **Ω(N) = 2**, so it must also reject p²q (ω = 2, Ω = 3), and
squarefreeness testing is itself open (checklist C7). Every "ω" statement below should
be read with that caveat. N = pq means the squarefree semiprime case, and p_i ranges over
the prime factors.

---

## 1. Organizing frame: three ways N can enter an algebraic computation

**(M) N as a modulus.** Every finite Z/N-algebra A splits as ∏_p A_p (CRT). Ring
operations act componentwise and in parallel.

**(E) N as an exponent or index.** For example (X+a)^N, x^{N−1}, U_N or C(N,k). At
component p, Frobenius swallows the factor p and **the cofactor N/p survives only as
an exponent in characteristic p.**

**(I) N as an integer.** Examples: Pocklington's N−1, the binomials C(N,k) as integers
(the divisibility test behind AKS), lattices containing N (Coppersmith), and rings with
N as an *element*, such as Z[√N] and Z[1/N].

Five structural facts organise everything below. Each is stated with its scope.

**F1. Rank-vs-cardinality (scope: Z/N-linear algebra, Howell/Hermite forms, polynomial
Euclid over Z/N).** Any rank, dimension, degree, or invariant-factor pattern computed
by these algorithms comes out one of two ways. Either it is *uniform across components*,
so the algorithm returns the common per-component value, or some pivot is a zero-divisor
and gcd(pivot, N) is a proper factor. This is Lenstra's "succeed or find a factor"
principle, and it's a statement about these algorithms. ω, by contrast, shows up as
**cardinalities**:

  |X(Z/N)| = ∏_p |X(F_p)|, which is c^ω when |X(F_p)| ≡ c.

That covers idempotents, μ_2(Z/N), Aut_{Z/N}(Z/N[Y]/(Y²−1)), the centre of
SL_2(Z/N), and so on. Ranks of free Z/N-modules are never products over components;
cardinalities of point-sets always are. *Consequence, with its scope:*
if the input data's component at p depends only on p (fixed integer polynomials, fixed
algebras Z/N[X]/(f)), linear algebra over Z/N reads ω only through a factor. **If the
data are built with exponent-N operations, the per-component value can depend on the
cofactor N/p.** Then a "uniform" readout is a conjunction over components of a cofactor
predicate, and such conjunctions *can* carry count information. Korselt is the example:
p−1 | N−1 for all p | N forces ω ≥ 3 (audit item C14). That moves the question to
F2/C2 and C16. This is not an information claim (N determines everything). It describes
what these algorithms compute. Prior art in the repo: `frobenius.md` Prop 4 and
Cor 4′ (uniform-or-split Howell/Smith readouts); `rerun-fourier.md` F11.

**F2. Cross-characteristic exponent (scope: identities in Z/N[X]/(g) built from ring
operations, automorphisms X ↦ X^m, and power maps).** At component p,

  f(X)^N = σ_p( f(X)^{N/p} ) in F_p[X]/(X^r−1),  where σ_p : X ↦ X^p

(checked numerically in §4, P1). So an AKS-style identity that holds exactly for
semiprimes would hold at component p iff a predicate of the **cofactor q = N/p**,
evaluated by exponentiation *in characteristic p*, says "q is prime". Information is
**not** absent here: q < |A_p^×| typically, so f ↦ f^q is injective in q. What's
missing is any known primality test of q that runs in characteristic p ≠ q with q
entering only as an exponent. Fermat, Lucas, AKS and Pocklington all work modulo q,
or in groups whose order is a polynomial in q. Call this the
**cross-characteristic primality problem (XCP)**. Candidate C2 broadens it to any
cofactor predicate. Prior art in the repo: `frobenius.md` Thm 3 ("the cofactor m is
introspective for f modulo p") and `rerun-fourier.md` F10 (the known-exponent wall).

**F3. Residue-leakage ⇒ factoring (a theorem, not a heuristic).** Two versions. (a)
*Unordered:* suppose a procedure outputs the pair {p mod r, q mod r}, or just
p+q mod r, for every prime r ≤ O(n log n). Then CRT gives p+q mod M with M > N > p+q,
so p+q is known exactly and x² − (p+q)x + N = 0 factors N. No lattices are needed.
(b) *Ordered:* p mod r for primes r with ∏r ≥ N^{1/4} gives p mod M, M ≥ N^{1/4}, and
Coppersmith/Howgrave-Graham ("factoring with a known residue of p") finishes in
polynomial time. *Design constraint:* a SEMIPRIME test that
doesn't factor must discard all per-prime residue information. It must be a **pure
count**. That rules out every "twisted" identity whose correctness certifies m ≡ p (mod r);
see C1.

**F4. The known-order lemma (scope: group functors with |G(Z/N)| = ∏_p |G(F_p)|).** If
|G(F_p)| = Q(p) for a fixed polynomial Q and |G(Z/N)| = Q(N) for all squarefree N, then
Q(x) = x^k. *Proof:* Q(py) = Q(p)Q(y) for infinitely many primes y, so this holds as a
polynomial identity in y for each prime p. Comparing coefficients, c_k·p^k = Q(p)·c_k,
so Q is a monomial, and it's monic. ∎ So the only algebraic groups whose order over
Z/N is a known polynomial in N are the "unipotent-like" ones, with order N^k. These
have no c-torsion for c coprime to N, and their subgroup lattices are just the divisor
lattice of N again (see C14). This is why Pocklington, ECPP, Lucas and AKS certify
**primes only**: their group-order identities (a^{N−1}, Φ_k(N), N+1−t) hold only when
the order is a polynomial in N. (Restricted: groups whose order is computable by
non-polynomial means, such as class numbers, are not covered.)

**F5. Every constant-count structure's points are factor witnesses.** If X is finite
étale over Z, split at every p (so |X(F_p)| = c), then every non-diagonal point of
X(Z/N) gives a non-trivial idempotent, hence a factor. So "count c^ω" means
"count points without exhibiting one". There *is* a model of a counting/finding
gap: over F_p, deg gcd(f, X^p−X) counts roots of f deterministically, while
deterministic root-finding is open. The over-Z/N analogue fails by F1, because the
gcd degree is the per-component count, not the product.

**What a positive result must therefore look like (algebra lens).** One of:
(a) a *cardinality* computed without sampling points (the counting/finding gap over
Z/N; C3, C4, C5);
(b) a **char-0 rank** in which per-prime contributions *add*, e.g.
rank Z[1/N]^× = ω, presented without the primes (C6);
(c) an (E)-mode identity powered by a cross-characteristic primality test (C1, C2);
(d) an (I)-mode integer construction that aggregates components *additively*.
AKS's integers C(N,k) aggregate by divisibility (∧ over components), which reads only
"all components agree". That is the one-prime shell.

## 2. Candidates (drafted blind)

Each candidate gives: **Mechanism**, **Why poly might work**, **Obstruction**
(marked *[info]* if the information is absent from the stated object, or *[extract]*
if it's present but extraction is the problem), **Cheapest decisive test**, and a
**Verdict**. The verdicts are LIVE, SPEC (describes what a solution must look like),
REFORM (a reformulation worth recording), and CLOSED-MECH (this mechanism is closed;
the direction is not).

### C1. Twisted ("cross-characteristic") AKS identities — CLOSED-MECH, at least factoring-strength

*Mechanism.* In R = Z/N[X]/(X^r−1) the automorphisms σ_m : X ↦ X^m (m ∈ (Z/r)^×)
are computable. For N = pq, F2 gives (X+a)^N ≡ σ_p((X+a)^q) mod p. Guess m (there
are only φ(r) = poly guesses). When m ≡ p (mod r), E_m(a) := σ_m^{-1}((X+a)^N) equals
(X+a)^q at component p, i.e. the Frobenius is "untwisted". Then look for an identity on
E_m(a) that holds iff the untwisted exponent is prime.

*Why poly might work.* It costs φ(r)·(AKS cost) for r = poly(log N).

*Obstruction.* (i) **Commutation lemma:** σ_m commutes with ring operations and with every
power map, so any identity built from {σ_m, (·)^N, ring ops} is either a consequence of
the ring axioms or a disguised AKS identity. "Being at the right twist" isn't
expressible without a component-local operation, i.e. a CRT idempotent, i.e. a factor.
*[extract]* (ii) **F3:** suppose some extra ingredient made the identity hold iff
m ≡ p (mod r) (or iff m ≡ p ≡ q). Then running it for O(log N/log log N) primes r leaks
p mod ∏r, and Coppersmith factors N. So any working twisted identity is at least as
strong as factoring. (iii) After untwisting, what remains is C2.

*Test.* A half-page proof of the commutation lemma, handed to the parallel
semiprime-identity worker as a pre-emption. Optional numerics: match Ω=2 and Ω=3 pairs on
N mod r·lcm(1..16) and bit length, and compare statistics of E_m(a) over all m (weight,
binomial-shape). Prediction: no separation.

*Verdict.* CLOSED-MECH. Its value is that it pins the AKS question to C2.

### C2. The cross-characteristic primality problem (XCP) — LIVE (foundational)

*Mechanism / question.* At component p, an AKS-type computation sees the cofactor
q = N/p only through f ↦ f^q in a finite F_p-algebra A_p (F2). A semiprime identity of
AKS type exists only if there is a **primality test for q that runs in characteristic
p ≠ q, with q entering only as an exponent**. In addition it has to run *blindly*: the
same computation is performed at every component at once, without knowing p.

*Why it might be possible.* *[info present]*: A_p^× ≅ ∏ F_{p^{d_i}}^×, and f ↦ f^q
determines q mod (p^{d_i}−1), which is all of q once p^{d_i} > q. So the cofactor is fully
encoded. Nothing information-theoretic forbids it.

*Obstruction.* *[extract]* In a generic-group model (Shoup/Maurer), deciding a
non-homomorphic predicate of a hidden exponent needs ~√(largest prime factor of the
group order) operations. Primality is maximally non-homomorphic. F_{p^d}^× is *not*
generic (index calculus), so this is a restricted-model statement only. Every known
primality test of q lives either mod q (Fermat, AKS, Miller–Rabin) or in a group whose
order is a polynomial in q (Pocklington, Lucas), and by F4 such groups don't exist
"blindly" over Z/N.

*Test.* (a) Prove the generic-exponent lower bound: in the model with ring ops on
Z/N[X]/(g), automorphisms σ_m, and power maps with exponents that are integer
polynomials in N, no poly-size identity separates Ω=2 from Ω=3 on the hard core. This is
the clean, *restricted* closure of the "AKS for semiprimes" family. *Checklist C15
caveat:* this model computes N mod r (via X^N = X^{N mod r}) but probably not the top
bit of N. So a lower bound there is in-model hardness and says nothing specific about ω
outside the model. (b) The live
residue: list every **non-generic** structure of F_{p^d}^× that is available blindly over
Z/N (Frobenius = σ_p only at its own component, norms and traces to subfields, the
Jacobi/Legendre character), and check whether any of them evaluates a non-homomorphic
predicate of an exponent.

*Broadening (added after reading the audit).* The test need not ask "is the cofactor
prime?". It can be any per-component cofactor predicate Π(p, N/p) whose conjunction over
components, or whose uniform value (F1), separates Ω = 2 from Ω ≥ 3. **Korselt is an
existence proof** that such conjunctions carry count information: Π = [p−1 | N/p − 1]
is unsatisfiable for ω = 2 (it would force p−1 | q−1 and q−1 | p−1) but satisfiable for
ω ≥ 3. The open problem is **coverage**. Korselt-type predicates hold on sparse sets
(C16), and `rerun-fourier.md` F10 shows that no fixed polynomial exponent works for all
semiprimes. So the precise question is whether some cofactor predicate, computable blindly
by exponentiation over Z/N, is unsatisfiable at Ω=2 and holds on a *dense* set at Ω=3
(or the reverse).

*Verdict.* LIVE. This is the precise form of Sera's "generalize the AKS insight"
question in mode (E). A positive answer would be a new kind of primality test. A negative
answer in the generic model is a clean theorem that stays within its model.

### C3. The function-field mirror: why SEMIPRIME is easy over F_q[T] — REFORM (explanatory)

*Mechanism.* Over F_q[T], SEMIPRIME for a squarefree f is in P in two independent ways.
(i) **Distinct-degree factorization:** gcd(f, T^{q^k}−T) is the product of the irreducible
factors of degree dividing k, and it's computable because T^{q^k}−T is *sparse*
(computed mod f by repeated squaring). (ii) **Stickelberger/Swan:** the parity of the
number r of irreducible factors is read from the discriminant: (−1)^{deg f − r} = χ_q(disc f).
That's a *count without factoring*.

*Z-analogues.* (i) needs, for each size bucket k, an integer M_k with a
poly(k)-size straight-line program, divisible exactly by the primes in (2^{k−1}, 2^k].
Given that, gcd(M_k mod N, N) yields the size profile and in fact factors N (Lipton-style
"short SLP ⇒ factoring"; Pollard–Strassen is the √-size version). (ii) needs an
"arithmetic discriminant" of N. The natural candidate, the arithmetic derivative
N' = N·Σ 1/p_i, gives p+q for semiprimes, which factors N.

*Obstruction.* *[extract]* Both mirrors land on factoring-strength objects. The mirror
does isolate exactly what Z lacks: a sparse Frobenius surrogate, and a discriminant whose
square class sees the "Frobenius sign" of N.

*Test.* Literature check (Lipton 1994 on SLPs and factoring; the τ-conjecture) plus a
one-page writeup of the mirror. No experiment needed.

*Verdict.* REFORM. It tells future ideators which object to hunt for: a sign or
discriminant for N that needs no p_i. C4 hunts it.

### C4. Parity of ω via Zolotarev signs and Hilbert reciprocity — REFORM with a reduction

*Mechanism.* Three faces of one fact, for squarefree N:
* **Zolotarev–Frobenius:** sign(x ↦ bx on Z/N) = (b/N). So for any **total non-residue**
  b (one with (b/p) = −1 for every p | N), (b/N) = (−1)^ω = μ(N).
* **Hilbert reciprocity:** an indefinite quaternion algebra over Q ramified exactly at
  {p | N} exists iff ω is even; a definite one (also ramified at ∞) exists iff ω is odd.
  (N, b)_Q is ramified at p | N iff (b/p) = −1, so its discriminant is N·(known)
  iff b is a total non-residue.
* **Sign products:** a permutation of Z/N acting componentwise has sign ∏_p sign(π_p),
  because |Z/q| is odd. So μ(N) = sign(π) for any computable π with sign(π_p) ≡ −1.

*Why poly might work.* Jacobi symbols *are* poly-time (that's Zolotarev plus
reciprocity), so the only missing piece is a b in the all-(−1) coset of (Z/N)^×/□. In
special cases it's free: if every p ≡ 3 mod 4 then b = −1 works.

*Obstruction.* *[extract]* Finding an element of a *prescribed* coset of the squares is a
quadratic-residuosity-type problem. Conjecture, worth proving as a lemma: for any fixed
algebraic permutation family (affine maps, power maps, Dickson polynomials), sign(π_p)
is a Dirichlet character of p, because sign is a homomorphism to ±1, so CFT makes it
abelian. Then the global sign is χ(N), a congruence function of fixed small modulus,
which can't vary across a size window while N mod M is held fixed. That holds *for a
fixed family*. A growing family of such signs is a function of N mod D with D possibly
above N (checklist C13), which is no obstruction at all, and the question reverts to
extraction. P8 in §4 supports the lemma for x ↦ x^k: the sign depends only on p mod 4k
for k = 3, 5, 7, with no exceptions among 1,634 primes.
**[REFUTED 2026-11-30: see `rerun-wildcard.md` W1 and `rerun-merged.md` §5.]** The lemma is false for
power maps. For odd squarefree N and k coprime to λ(N), sgn(x ↦ x^k on Z/N) = (−1)^{ω₁(N)(k−1)/2}, where
ω₁(N) counts the p | N with p ≡ 1 (mod 4). So for k ≡ 3 (mod 4) the local sign is −χ₋₄(p), which is
periodic in p but not a character, and the global sign is μ(N)·(−1/N), which is not a congruence
function of N. P8 tested periodicity, which is weaker than being a character. (For k = 3 the domain,
all p ≡ 2 mod 3, makes the sign χ₁₂(N), a genuine character; for k ≡ 1 (mod 4) it is +1.) The reduction
in test (a) below is unaffected.

*Test.* (a) Write the reduction **μ(N) ≤_P "sample a total non-residue"**, and ask
whether a μ-oracle yields total non-residues (I suspect not, so it is one-way). (b) Prove
the "signs are Dirichlet characters" lemma for polynomial-permutation families, plus a
numeric check over primes < 10^5.

*Verdict.* REFORM. It unifies the quaternion, Zolotarev and Stickelberger views of μ(N).
Useful because μ(N) parity for squarefree N is a natural sub-target of SEMIPRIME
(it separates ω=2 from ω=3).

### C5. Characteristic-0 additive ranks: S-units and vcd SL_2(Z[1/N]) — LIVE (exotic)

*Mechanism.* F1 says ranks over Z/N are per-component. **In characteristic 0, per-prime
contributions add**:
* rank Z[1/N]^× = ω (Dirichlet S-unit theorem);
* ord_{s=0} ζ_{Z[1/N]}(s) = ω (each Euler factor 1−p^{−s} vanishes simply);
* **vcd SL_2(Z[1/N]) = 1 + ω**, since the group acts on the symmetric space ℍ times the
  product of the ω Bruhat–Tits trees T_p (Borel–Serre).

The group SL_2(Z[1/N]) is defined from N alone. Plausibly it is generated by
SL_2(Z) ∪ {diag(N, N^{-1})} (this needs checking: it holds for N = p by Serre's *Trees*).
So ω is a **group-theoretic invariant of an object we can write down without factors.**

*Why poly might work.* The word problem is poly. Linear algebra over Q is poly. If some
efficiently computable invariant of an explicitly generated S-arithmetic group (or of
Z[1/N]-modules) sees the vcd or the S-unit rank, it reads ω additively, without
multiplying through cardinalities.

*Obstruction.* *[extract]* Writing down a rank-ω piece of Z[1/N]^× means exhibiting ω
independent S-units, i.e. a factorization. The Euler characteristic
χ(SL_2(Z[1/N])) = −(1/12)∏(1−p) is factoring-hard (it gives φ). The profinite
completion ∏_{ℓ∤N} SL_2(Z_ℓ) (congruence subgroup property) only "sees" the primes dividing
N by their absence, which amounts to trial division. vcd is the pure count, and every
known computation of it goes through the local trees.

*Settled after drafting [sketch].* Γ_N := ⟨S, T, D⟩ with D = diag(N, N^{-1}) **equals
SL_2(Z[1/N])**. The reason: D^{-j} E_12(x) D^{j} = E_12(x/N^{2j}), so Γ_N contains
E_12(Z[1/N]) (for odd powers use 1/N^{2j+1} = N/N^{2j+2}), likewise E_21(Z[1/N]), and
SL_2(Z[1/N]) is generated by elementary matrices because Z[1/N]^× is infinite
(Vaserstein). In particular E_12(1/p) = D^{-1}T^{pq²}D. Unipotents are exponentially
distorted in this higher-rank S-arithmetic group (Lubotzky–Mozes–Raghunathan), so
diag(p, p^{-1}) has a word of length O(log N). The factors are present as **short words**
in a three-generator group written down from N alone. That is NP-style information.
Finding the word is factoring.

*Test (remaining).* (a) ω = rank of the centralizer of D in Γ_N (the diagonal torus,
≅ ±Z[1/N]^×) = maximal quasi-flat dimension − 1. Is there any *global* statistic of Γ_N
that detects flat rank without exhibiting a flat? (b) A heuristic negative to check
numerically: random words in S, T, D see each prime only through the branching p+1 of
the tree T_p. The p-adic escape rate per D-step is c + O(1/p), so drift, Lyapunov sums
and denominator growth equal (c·log N)·k + O(Σ_{p|N} log p / p). That correction is
exponentially small on the hard core, so the information is present but invisible to
poly samples.

*Verdict.* LIVE but long-shot. It is the only algebraic setting I found where ω is a
*rank* rather than a log-cardinality. If it fails, it fails for a new reason.

### C6. Counting ring automorphisms (Agrawal–Saxena / Kayal–Saxena framing) — REFORM

*Mechanism.* |Aut_{Z/N}(Z/N[Y]/(Y²−1))| = 2^ω: Y must map to vY with v² = 1 (P3 in §4).
With f = Y(Y−1)⋯(Y−k+1) the count is (k!)^ω. So SEMIPRIME reduces to approximate
automorphism counting within a factor of 2. Literature anchor (to verify): Kayal–Saxena,
*Complexity of ring morphism problems* (2006). As I recall it, factoring reduces to
*counting* automorphisms and to *finding* a nontrivial one, both problems are in
AM ∩ coAM, and deciding whether a ring has a nontrivial automorphism is in P.

*Why poly might work.* Rigidity is decidable in P. If we could build R_N from N whose
rigidity tracks Ω, Kayal–Saxena would decide SEMIPRIME.

*Obstruction.* **Product lemma:** a finite ring splits as ∏_p R_(p) with pairwise coprime
characteristics, so Aut(R) = ∏_p Aut(R_(p)). There are no cross-component isomorphisms.
Every *existential* property ("has a nontrivial automorphism") is therefore an OR over
components, and rigidity is an AND. If R is built with fixed data (R_(p) depends only on p),
these are prime-symmetric predicates and can't count. If R is built with exponent-N data,
R_(p) depends on the cofactor, and a conjunction can count (Korselt). That is C2's
territory. Only *quantitative* invariants (log|Aut|, rank of Aut[2]) add up across
components, and those are cardinalities, which puts us back at F1/F5. *[extract]*

*Test.* Read Kayal–Saxena's rigidity algorithm and confirm the product lemma kills every
Boolean encoding. Then ask the novelty checker whether *approximate* counting of
|μ_2(Z/N)| (factor 2) is known to be equivalent to anything (QR? factoring?).

*Verdict.* REFORM. It gives a clean literature anchor and explains why Boolean
ring-structure tests can't count primes.

### C7. Index-of-squares unification and collision counting — SPEC; closed for algebraic groups

*Mechanism.* A single number, 2^ω (up to a known factor of 2), shows up as each of:
[(Z/N)^× : □], |μ_2(Z/N)|, [Cl(−4N) : Cl²] (genus theory), the Brauer classes
{(N,b)}, the centre of SL_2(Z/N), the Atkin–Lehner group W(N), the cusps of X_0(N), and
the idempotents of Z/N. **The collision principle:** if G_N is sampleable and has an
equality test, and there's a computable surjection π : G_N → T_N with |T_N| = c·2^ω,
then two samples collide with probability 1/|T_N|. That separates 4 from 8 with O(1)
samples, putting SEMIPRIME in BPP.

*Why poly might work.* Sampling is easy in every case. For Cl(−4N): pick a small prime a
with (−N/a) = 1, take b = √(−N) mod a (a is prime, so that's easy), and form
(a, b, (b²+N)/a)-type forms. Equality tests are easy too (reduced forms; residues).

*Obstruction.* *[extract]* π is always the problem. For a quotient G/G² you need a square
test, which means genus characters, which means the QR problem modulo each p. For a
projection onto the 2-Sylow subgroup (x ↦ x^{odd part of |G|}) you need |G|, i.e. φ(N)
or h(−4N), and either one factors N. By **F4**, no algebraic G has an order that is a
known polynomial in N unless it is unipotent, and then its 2-part is trivial.

*Test.* None. This is a specification. Any future idea of the form "sample, project, and
count collisions" has to name its π and explain why π doesn't need |G| or a square test.

*Verdict.* SPEC. It closes every algebraic-group instance (with the restrictions in F4)
and leaves non-algebraic sampleable groups formally open, with no candidate known.

### C8. Integer presentations and Smith normal form — CLOSED-MECH

*Mechanism.* Find a poly-size integer matrix M_N, computable from N, whose cokernel has
2-rank ω or a known-size part of order c^ω. Smith normal form is poly-time over Z.

*Obstruction (mechanism-level, two scoped cases).* (i) If M_N's entries are fixed
integer polynomials in N, its invariant factors are h(N)·(a divisor of a fixed resultant).
SNF then adds nothing beyond evaluating fixed polynomials at N, so this mechanism gives
no new power. (ii) If the lattice contains N·Z^k (residue data reduced mod N), then
Hermite form is Howell form over Z/N and **F1** applies, with its Korselt caveat.
**Not covered:** raw integer invariants of a *canonically lifted* matrix with no N·Z^k
adjoined (determinant, SNF, or reduced basis of the [0, N) lift). By checklist C9 the lift
convention can carry information, and SYNTHESIS §6.5 keeps these open. I don't close
them here.

*Verdict.* CLOSED-MECH for (i) and (ii) only. Exponentiation (mode E) or canonical lifts
are where anything new must come from.

### C9. "Degree-p visibility": Witt vectors, λ- and δ-rings, formal groups, divided powers — CLOSED-MECH

*Mechanism.* These structures detect primes through integrality failures. Examples are
ghost-map denominators, Frobenius lifts ψ^p ≡ (·)^p mod p, Honda types of formal groups,
and binomial rings. The hope was that they'd "see" the factors of N without naming them.

*Obstruction.* *[info, correctly scoped]* For a truncation set S = {1..k} with every prime
factor of N bigger than k, the ghost map W_S(Z/N) → (Z/N)^k is a *computable ring
isomorphism*, since 1..k are invertible mod N. Likewise, every truncated formal group law
over Z/N of degree ≤ k is isomorphic to Ĝ_a via its logarithm. **A prime p becomes visible
only at truncation or degree ≥ p**, which is exponential in the hard core. (δ-rings are
worse still: none exist with p nilpotent, since δ(p) = 1 − p^{p−1} forces 1 = 0.) The
necklace/Dold congruences Σ_{d|N} μ(d) f(X^d)^{N/d} ≡ 0 (mod N) hold for *every* N, and
using them requires the divisors of N. Only exponentiation by N reaches degree p in poly
time, which again sends us to mode (E) and C2.

*Verdict.* CLOSED-MECH. This is an information statement about these poly-truncated
objects. It does **not** close λ-ring ideas that use exponent-N operations; those reduce
to C1 and C2.

### C10. Ω ≤ 2 certificates: Brillhart–Lehmer–Selfridge N^{1/3} and ECPP-style — known; CLOSED-MECH

*Mechanism.* If some poly-time-checkable statement implies that every prime p | N
satisfies p > N^{1/3}, then Ω ≤ 2. Examples: Pocklington with a factored F | N−1,
F ≥ N^{1/3} (all p ≡ 1 mod F); or a Goldwasser–Kilian point P on E/Z/N with [m]P = O
and [m/ℓ]P ≠ O mod every p, where ℓ > (N^{1/6}+1)². BLS 1975 then decides prime vs.
semiprime. **In fact BLS factors the semiprime:** p = 1+uF and q = 1+vF give
N = 1 + (u+v)F + uvF², and uv < F, so N's base-F digits give u+v and uv (P5 in §4).

*Obstruction.* *[extract]* These certificates exist (SEMIPRIME ∈ NP ∩ coNP), but
*finding* them needs a multiple of ord_p(P) for each p, i.e. an order, which by Miller
and Shor-style arguments means factoring. For random N, gcd(N−1, p−1) = gcd(q−1, p−1)
is tiny, so Pocklington-type data almost never exists. And by F3, any certificate saying
"all p lie in few classes mod s > N^{1/4}" factors N anyway.

*Verdict.* CLOSED-MECH (known). Certificate *verification* is easy; *finding* one is
order-finding.

### C11. Divisors in residue classes and the APR-CL lemma — known; closed by F3

*Mechanism.* Lenstra (1984): for s > N^{1/3} there are at most 11 divisors d ≡ r mod s,
and they're found in poly time. Coppersmith–Howgrave-Graham–Nagaraj extend this to
s > N^{1/4}. The Jacobi-sum test (APR-CL, Lenstra's Bourbaki account) shows that a
*passing* N has every divisor ≡ N^i (mod s(t)) for some i < t. The hope: a test that
semiprimes pass, confining p and q to poly(log N) classes mod s > N^{1/4}.

*Obstruction.* Then we'd find p and q, so the test is a factoring algorithm (F3).
Composites fail the Jacobi-sum tests precisely because those tests are N-th-power
identities, which brings us back to F2 and C2.

*Verdict.* CLOSED-MECH. Recorded so nobody proposes "semiprime-passing Jacobi-sum tests"
as a decision-only route.

### C12. The Fermat-liar group: perfect-square counts for semiprimes — observation; CLOSED-MECH

*Mechanism.* K_N = ker(x ↦ x^{N−1}) on (Z/N)^× is ≅ ∏_p Z/gcd(N−1, p−1) (Monier;
Baillie–Wagstaff). For N = pq we have gcd(N−1, p−1) = gcd(q−1, p−1) =: g, so
**K_N ≅ (Z/g)² and #liars = g², a perfect square**. The same goes for the fixed points
of x ↦ x^N on Z/N: (1+g)² (P4 in §4). A triprime gives a generic product.

*Obstruction.* *[extract]* |K_N| = φ(N)/|image|. That's an index again, and membership in
the image means (N−1)-th-power residuosity. Sampling K_N needs the group order.
(Squareness of a count is a lovely Ω=2 signature, but it's still a cardinality: F1, F5.)

*Verdict.* CLOSED-MECH. It's a cute invariant, possibly useful as an *auxiliary*
consistency check if some other route ever estimates liar counts.

### C13. Sparse polynomials: Wedderburn components and decompositions — pre-emption

*Mechanism.* Q[C_N] ≅ ∏_{d|N} Q(ζ_d), so it has **τ(N) simple components**, which are the
cyclotomic factors of the 2-term polynomial X^N − 1. The decompositions of X^N + c as
(X^a + c)∘X^b correspond one-to-one with factorizations N = ab. Sparse-polynomial
algorithms with poly(log deg) cost might count these: Filaseta–Granville–Schinzel gcd and
irreducibility for few-term polynomials, and Giesbrecht–Roche lacunary perfect powers.

*Obstruction.* FGS explicitly set aside **cyclotomic parts**, because that's where divisor
structure lives. Plaisted showed sparse-polynomial gcd and common-root questions are
NP-hard via cyclotomic encodings. Counting cyclotomic factors of X^N − 1 *is* τ(N).
*[extract]*

*Verdict.* Pre-emption with literature pointers. "Use lacunary-polynomial algorithms"
lands precisely on their known blind spot.

### C14. N-adic lifting and rings with N as an element — CLOSED-MECH

*Mechanism.* (a) Lift to Z/N²: a^N mod N² is Teichmüller at every p, and the Paillier
subgroup 1+NZ is a known-order group. (b) Work in Z[√−N], Z[√N] or Q(N^{1/k}), where N
is an element and ramification sees the p_i.

*Obstruction.* (a) (Z/N²)^×/(N-th powers) ≅ Z/N is cyclic of *known* order N. Its subgroup
lattice is the divisor lattice of N, which is circular. This is the F4 consequence:
known-order groups are unipotent-like, and their structure is exactly the divisor
lattice. (b) Ambiguous classes in Z[√−N] are factorizations, and the 2-rank is genus
theory (C7). The norm-form Jacobi symbol (α/𝔫) in O_K collapses to the Jacobi symbol of an
integer once 𝔫 is fixed, because O_K/𝔫 ≅ Z/N. Pell periods and regulators are
exponential, and their poly-size pieces are functions of √N (magnitude). *[extract]*

*Verdict.* CLOSED-MECH.

### C15. Weil representation and Howe duality: commutant dimension = τ(N) — REFORM

*Mechanism.* The Weil representation of SL_2(Z/N) on C[Z/N] is ⊗_p(ω_p⁺ ⊕ ω_p⁻), with
2^ω constituents. Its commutant dimension equals the number of SL_2(Z/N)-orbits on
(Z/N)², which is τ(N) (orbits are classified by gcd(v, N); P6 in §4). Burnside gives
#orbits = E_g[#Fix(g)], and since |χ_ω(g)|² = #ker(g−1), each sample is computable via
gcd(2 − tr g, N)-type data.

*Obstruction.* *[extract]* The estimator is **heavy-tailed**. Its mass sits on the rare g
with p | 2 − tr g, which have probability ~1/p, and those are exactly the factor-revealing
events. The commutant is generated by "partial reflections" (−1 at component p, +1
elsewhere), which are CRT idempotents in disguise. The full DFT's eigenvalue
multiplicities depend only on N mod 4.

*Verdict.* REFORM. It's a clean illustration that "orbit counting = rare-event
sampling = factoring" in this lens.

### C16. Korselt-type subgroup fullness, testable by Lagrange — LIVE (narrow); added after reading the audit

*Mechanism.* Take a subgroup H_N ⊆ G(Z/N) with a poly-time membership test, for
example H_N = {x : x^{E(N)} = 1}. Then "H_N = G(Z/N)" is a ∀-statement over an
exponential set, and it is **efficiently testable by Lagrange**: a proper subgroup misses
at least half of G, so k random samples decide fullness with error 2^{−k}. For
G = (Z/N)^× it is deterministic under GRH for Dirichlet L-functions, because Bach's bound
says a proper subgroup misses some a ≤ 2 ln² N. Fullness is a conjunction over components
of a *cofactor-dependent* condition, here |G(F_p)| divides E(N). Korselt
(E = N−1, G = G_m) is unsatisfiable for squarefree pq and is never passed by p²q, so
**"N is Carmichael" is decidable in co-RP (in P under GRH), and it certifies Ω ≥ 3.**
The "pure p+1" torus version (Lucas–Carmichael: p+1 | N+1 for all p) is likewise
impossible for pq: it forces p+1 | q−1 and q+1 | p−1.

*Caveat found while checking (P9).* **Mixed** tori are *not* safe. In the norm-1 torus of
Z/N[√d], with d inert at q and split at q+2, every twin-prime product N = q(q+2) passes
x^{N+1} = 1. That's because q+1 and (q+2)−1 both divide (q+1)² = N+1. P9 found 25 of 25
twin-prime semiprimes passing, against 0 of 25 random semiprimes. So "Korselt-type ⇒ Ω ≥ 3"
has to be proved family by family.

*Why it matters.* It is the one mechanism in this file that is **correct, poly-time, and
reads count information**, on a sparse set. It also refutes a sentence in SYNTHESIS §6.1:
"Such properties are not testable with poly(n) bases in general" is wrong for Korselt
itself, which is testable; the real limitation is *coverage*.

*Obstruction.* Coverage. Fullness needs |G(F_p)| | E(N) at every p. For random triprimes,
p−1 has a prime factor of size p^{Θ(1)}, so this almost never happens. `rerun-fourier.md`
F10 shows that no fixed polynomial E works across all primes. Power-map subgroups
certify only sparse sets. That's the pass-rate dichotomy of `semiprime-aks.md` seen from
the ∀ side. *[extract/coverage]*

*Test.* (a) Count, up to 10^9, the Ω=3 integers certified by the union of the pure
families (G_m with N−1; the inert torus with N+1; Φ_k-tori; CM elliptic curves at
supersingular primes, i.e. elliptic Korselt in the sense of Silverman and
Ekstrom–Pomerance–Thakur). Prove that each family never fires on Ω=2, p²q included.
Prediction: the density goes to 0 quickly. (b) Search for **non-power-map** subgroups,
such as AKS-type subgroups of (Z/N[X]/(X^r−1))^× defined by introspection, whose
per-component fullness depends on the cofactor in a less divisibility-like way. This is
the most concrete constructive search the algebra lens produced, and it slots into
SYNTHESIS §7 item 1 (exhaustive small-N identity search).

*Verdict.* LIVE, narrow. It's a real positive mechanism with a coverage problem, plus an
audit correction.

---

## 3. Overlap map (added after reading `ideas/*.md`, `SYNTHESIS.md`, the audit checklist)

| here | overlaps | what is new here |
|---|---|---|
| F1 rank vs cardinality | `frobenius.md` Prop 4 / Cor 4′ (Howell/Smith uniform-or-split); `rerun-fourier.md` F11 ("ring elements cannot count components") | the cardinality framing (c^ω), plus the **Korselt scope fix**: cofactor-dependent components escape the "uniform ⇒ blind" reading |
| F2 cross-characteristic exponent | `frobenius.md` Thm 3 (cofactor introspective mod p); SYNTHESIS §6.1 bullet 2; `rerun-fourier.md` F10 | the XCP formulation (C2) |
| F3 residue leakage ⇒ factoring | not in repo (folklore) | makes guess-indexed identities factoring-strength (C1); **directly constrains the F10 search** |
| F4 known-order lemma | related in spirit to F10's "no fixed E with p−1 \| E(pq)" | the group-order version: only unipotent-like groups have known order over Z/N |
| F5 constant-count structures | `algebraic.md` A1–A3; `semiprime-aks.md` (pass rate c^ω); `classgroup.md` | — |
| C1 twisted AKS | **heavy:** `rerun-fourier.md` F10 (known-exponent wall, "guess p mod r" escape); `algebraic.md` A4 | commutation lemma, plus F3: an identity whose passing set depends on (p mod r, q mod r) leaks p+q mod r, which factors N |
| C2 XCP | parallels F10's "what is left" | the framing; generic-exponent theorem target with C15 caveat; Korselt broadening |
| C3 function-field mirror | `rerun-fourier.md` F11 (Berlekamp); `integer-rank.md` (Stickelberger determinant as a class function); SYNTHESIS §3.1 (N′ leak) | DDF ↔ short SLPs for prime-bucket products; Stickelberger parity ↔ N′ |
| C4 μ(N) parity | `rerun-fourier.md` F1 (μ(N) as a Jacobi autocorrelation; "outputs are Dirichlet characters in p" lemma) | Zolotarev, Hilbert and quaternion faces; μ(N) ≤ total-non-residue sampling; P8 numerics |
| C5 S-units / vcd | none in repo | Γ_N = ⟨S,T,diag(N,N^{-1})⟩ = SL_2(Z[1/N]); short words for diag(p,p^{-1}); random walks see p only at O(1/p) |
| C6 automorphism counting | `known.md` cites AKS only | Kayal–Saxena anchor; product lemma with Korselt scope |
| C7 index of squares | `algebraic.md` A2, A3, A5; `classgroup.md`; `semiprime-aks.md`; SYNTHESIS §3.1 (r₂ Cl(−4N)) | the π-specification together with F4 |
| C8 SNF | `integer-rank.md` (nulls); SYNTHESIS §6.5 keeps canonical lifts open | scoped to N-polynomial data and N·Z^k lattices; **lifts explicitly not closed** (C9) |
| C9 degree-p visibility | none | Witt/λ/δ/formal groups are isomorphic to trivial objects at poly truncation |
| C10 BLS / ECPP | SYNTHESIS §1, §6.1 (N^{1/3} reformulation) | BLS factors the certified semiprime; finding a certificate means finding an order |
| C11 residue classes | `round7-hatch4` C1 and `lattice-hatch4.md` (LLL *shape*, a different use) | Lenstra/CHN plus APR lemma, closed by F3 |
| C12 Fermat liars | `semiprime-aks.md` (Monier, pass rates) | K_N ≅ (Z/g)², liar count g², fixed points (1+g)² |
| C13 sparse polynomials | none | τ(N) = number of Wedderburn components of Q[C_N]; FGS's cyclotomic blind spot |
| C14 N-adic, number rings | `classgroup.md`; `round7-hatch4` C2 (Pell); `higher-reciprocity.md` | Teichmüller/Paillier; collapse of Jacobi symbols in O_K |
| C15 Weil representation | none | commutant = τ(N); Burnside estimator is heavy-tailed |
| C16 Korselt/Lagrange | SYNTHESIS §6.1 (Korselt bullet, audit C14) | testability (co-RP, P under GRH); mixed-torus twin-prime counterexample; coverage search |

**`ideas/semiprime-round.md` (PR #43) merged while I was writing**, so it's mapped here
separately. Its framing states F2 as a heuristic ("the cofactor shows up only as an
integer exponent"). Its S6 (generic-ring calibration plus a grammar search for uniform
identities) overlaps C1 and C2. F3 does not bind S6's *uniform* identities; it binds
guess-indexed ones such as F10's. Its screen-outs "conic/quaternion solvability" (→ S3/S8)
and "Witt vectors / Z/N² cross terms" (the cofactor seen as a multiplier mod p) overlap
C4 and C9/C14. Those agree with mine and are complementary: C4 adds the Zolotarev face and
the total-non-residue reduction, and C9 adds poly-truncation triviality. Its S3
(h(−4N) mod 2^k) is a concrete extraction route for C7's index-of-squares hub. The
parallel worker's `work/semiprime-identity.md` was not on main when I read the repo, so I
couldn't check overlap with it. C1, C2 and C16 are the parts it should see.

---

## 4. Sanity probes (`ideas/rerun-algebraic/probes.py`, pure Python, seeded per probe, about 3 s)

| probe | claim | result |
|---|---|---|
| P1 | (X+a)^N ≡ σ_p((X+a)^{N/p}) in F_p[X]/(X^r−1) (F2) | 36/36 (4 semiprimes × r ∈ {7,11,13} × 3 values of a) |
| P3 | \|Aut_{Z/N}(Z/N[Y]/(Y²−1))\| = 2^ω (C6) | equal for N = 15, 21, 35, 105, 165, 1155 |
| P4 | N = pq: liars = g², fixed points of x^N = (1+g)² (C12) | 300/300; triprime liar counts are squares only 53/300 times (seeded run); Monier checked by brute force on 91, 561, 255, 1001 |
| P5 | BLS: p ≡ q ≡ 1 mod F, F³ > N ⇒ the base-F digits of N factor it (C10) | 200/200 |
| P6 | #orbits of SL_2(Z/N) on (Z/N)² = τ(N) (C15) | equal for N = 15, 21, 35, 45, 105 |
| P7 | sign(x ↦ bx on Z/N) = (b/N); total non-residues give (−1)^ω (C4) | all four N pass (ω = 2, 3, 4) |
| P8 | sign(x ↦ x^k on F_p) depends only on p mod 4k (periodicity only; the C4 lemma itself is refuted, see C4) | k = 3, 5, 7: 1,634 primes, 0 clashes |
| P9 | mixed-character torus Korselt test accepts twin-prime semiprimes (C16) | 25/25 twin products pass; 0/25 random semiprimes |

There is no P2: the commutation lemma (C1) is a proof, not a probe. These are checks of
my own algebra, not evidence about ω.

---

## 5. Ranking and top 5

**Top 5 (worth a worker):**
1. **C2 + C16: cofactor predicates, i.e. the AKS question made precise.** An AKS-type
   identity over Z/N sees the cofactor only as an exponent in the other characteristic. A
   semiprime identity therefore needs a per-component cofactor predicate that is
   unsatisfiable at Ω=2 and dense at Ω≥3. Korselt shows such predicates exist and are
   Lagrange-testable, but only on sparse sets. *Work:* (a) a generic-exponent lower bound,
   labelled in-model per C15; (b) a coverage census of the pure Korselt families up to
   10^9, plus a search over non-power-map (introspective) subgroups.
2. **F3 + C1: a one-page lemma for the identity searchers.** Any identity whose passing set
   depends on (p mod r, q mod r) reveals p+q mod r, and CRT over r ≤ O(n log n) then
   factors N. So F10-style guess-indexed identities are factoring algorithms unless the
   passing set is guess-independent. This changes the prior and the stopping rule of the
   SEMIPRIME identity search. It's cheap, and it should go to that worker now.
3. **C5: ω as a rank.** Γ_N = ⟨S, T, diag(N,N^{-1})⟩ = SL_2(Z[1/N]) has vcd 1+ω and
   flat rank 1+ω, and diag(p, p^{-1}) has a word of length O(log N). It's exotic, but it's
   the only setting found where per-prime contributions add rather than multiply. *Work:*
   test the O(1/p) random-walk heuristic numerically, and survey global invariants that
   detect flat rank without exhibiting a flat.
4. **C4: μ(N) parity via Zolotarev, Hilbert and quaternions.** **[2026-11-30: the lemma below is
   refuted by `rerun-wildcard.md` W1; see C4 and `rerun-merged.md` §5.]** Prove the
   "signs are Dirichlet characters" lemma (P8 supports it) and the reduction
   μ(N) ≤ sampling a total non-residue. Together with `rerun-fourier.md` F1 this gives two
   independent faces of the same missing primitive: a uniform local factor ∏_{p|N} ψ(p)
   with ψ not a character.
5. **C3: the function-field mirror.** This is explanatory, not algorithmic. It names
   exactly what Z lacks relative to F_q[T]: a sparse Frobenius surrogate (giving DDF) and
   a Frobenius-sign discriminant (giving Stickelberger). Both Z-analogues are
   factoring-strength (short SLPs for prime buckets; N′). It's a half-day writeup that
   saves future ideators a week.

**Recorded as specs, reformulations or closed mechanisms** (directions not closed): C6
(automorphism counting), C7 (index of squares and the π-spec), C8 (SNF, scoped; lifts
open), C9 (degree-p visibility), C10 (BLS/ECPP certificates), C11 (residue classes), C12
(liar groups), C13 (sparse polynomials), C14 (N-adic and number rings), C15 (Weil
representation).

## 6. Flags for the audit thread and the novelty checker

* **SYNTHESIS §6.1** says Korselt-type properties are "not testable with poly(n) bases in
  general". For Korselt itself that's false: it's Lagrange-testable, in co-RP, and in P
  under GRH via Bach. Suggested wording: "testable, but satisfied only on sparse sets".
  Also, mixed-character torus analogues accept twin-prime semiprimes (P9).
* Citations for the novelty checker to verify (from memory, unchecked):
  Kayal–Saxena 2006 (ring automorphism counting; the rigidity decision in P);
  Agrawal–Saxena 2005 (automorphisms of finite rings); Brillhart–Lehmer–Selfridge 1975;
  Lenstra 1984 (divisors in residue classes); Coppersmith–Howgrave-Graham–Nagaraj 2008;
  Monier 1980 and Baillie–Wagstaff 1980; Vaserstein 1972 (elementary generation of
  SL_2(O_S)); Lubotzky–Mozes–Raghunathan 2000 (distortion); Silverman 2012 and
  Ekstrom–Pomerance–Thakur 2012 (elliptic Korselt/Carmichael); Plaisted 1977/1984;
  Filaseta–Granville–Schinzel 2008; Giesbrecht–Roche 2011; Lipton 1994 (SLPs and
  factoring); Shoup 1997; Bach 1990.
