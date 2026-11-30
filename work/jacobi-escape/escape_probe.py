#!/usr/bin/env python3
"""
escape_probe.py  --  What lets Jacobi (and AKS) escape generic-ring hardness,
                     and why the same primitives do NOT count prime factors.

Companion to work/jacobi-escape.md.  Three parts:

  [A] Reciprocal reduction (the Jacobi escape primitive).
      The standard quadratic-reciprocity Jacobi algorithm is instrumented so we
      can SEE how it touches the input N.  It touches the original N exactly
      once, as  N mod a  (plus the low bits N mod 8).  After that single
      reducible-modulus step N is gone; the rest is N-independent arithmetic on
      a small residue.  Hence (c|N) is a congruence function of N -- and on a
      barrier pair N == N' (mod L) with omega(N) != omega(N') every Jacobi
      transcript is identical.

  [B] Integer-divisibility test (the AKS escape primitive).
      AKS's freshman's-dream identity (X+a)^N == X^N + a in (Z/N)[X]/(X^r-1)
      is a zero-test over Z/N whose formal witness is a KNOWN NONZERO integer
      (a binomial coefficient).  It reads the divisibility fact "N | v", which
      is prime-SYMMETRIC: it certifies the omega=1 shell (N prime) or it splits
      (a witness coefficient c with 1 < gcd(c,N) < N is a FACTOR).  On the hard
      core (all composite) the predicate is constant; the pass-count of a's does
      not grade omega; the only omega-distinguishing event is a split.

  [C] Synthesis: the barrier pair sees identical congruence-view AND identical
      prime/perfect-power predicates, yet omega differs.  Both escape primitives
      are blind to omega together.

sympy is used ONLY to build inputs / label true omega / (in [B]) exhibit that a
gcd witness is a real factor -- never inside a "cheap observable".
"""
import sys, math, random
from sympy import randprime, factorint, isprime, nextprime

# --------------------------------------------------------------------------- #
#  input builders
# --------------------------------------------------------------------------- #
def omega(n):
    return len(factorint(n))

def Omega(n):
    return sum(factorint(n).values())

def rand_semiprime(bits):
    """N = p*q, distinct primes, ~bits total."""
    pb = bits // 2
    while True:
        p = randprime(2**(pb-1), 2**pb)
        q = randprime(2**(bits-pb-1), 2**(bits-pb))
        if p != q:
            return p*q

def rand_k_prime(bits, k):
    """N = product of k distinct primes, ~bits total (used for an omega-4 sample).
    First k-1 primes take bits//k bits each; the last fills the remainder."""
    for _ in range(2000):
        per = max(2, bits // k)
        ps = []
        acc = 1
        ok = True
        for i in range(k-1):
            p = randprime(2**(per-1), 2**per)
            if p in ps: ok = False; break
            ps.append(p); acc *= p
        if not ok: continue
        rem = bits - acc.bit_length()
        if rem < 2: continue
        p = randprime(2**(rem-1), 2**(rem+1))
        if p in ps: continue
        ps.append(p)
        N = 1
        for q in ps: N *= q
        if abs(N.bit_length()-bits) <= 2 and len(set(ps)) == k:
            return N, ps
    raise RuntimeError("rand_k_prime failed")

def prime_in_ap(a, m, lo):
    """Smallest prime p >= lo with p == a (mod m)  (a coprime to m)."""
    a %= m
    if a == 0:
        a = m
    # first candidate >= lo congruent to a mod m
    start = lo + ((a - lo) % m)
    p = start
    while True:
        if p > 1 and isprime(p):
            return p
        p += m

def barrier_pair(bits=64, B=16, seed=0):
    """
    N = p*q  (omega=2)  and  N' = p'*q'*r' (omega=3), equal bit length,
    with N == N' (mod L), L = lcm(1..B).  Built by CRT + AP-prime search:
    pick a target class t in (Z/L)^x, then force every factor's residues to
    multiply to t mod L.  Returns (N, N', L).
    """
    rng = random.Random(seed)
    L = 1
    for m in range(1, B+1):
        L = L*m // math.gcd(L, m)

    def units():
        return [u for u in range(1, L) if math.gcd(u, L) == 1]
    U = units()

    for _ in range(4000):
        t = rng.choice(U)                      # target residue class mod L
        # --- N = p*q  with p*q == t (mod L) ---
        pb = bits // 2
        ap = rng.choice(U)
        p = prime_in_ap(ap, L, 2**(pb-1))
        aq = (t * pow(p % L, -1, L)) % L
        q = prime_in_ap(aq, L, 2**(bits - p.bit_length() - 1))
        N = p*q
        if math.gcd(N, L) != 1:
            continue
        nb = N.bit_length()
        # --- N' = p'*q'*r' with product == t (mod L), same bit length ---
        tb = nb // 3
        a1 = rng.choice(U); a2 = rng.choice(U)
        p1 = prime_in_ap(a1, L, 2**(tb-1))
        p2 = prime_in_ap(a2, L, 2**(tb-1))
        a3 = (t * pow((p1*p2) % L, -1, L)) % L
        rem_bits = nb - p1.bit_length() - p2.bit_length()
        if rem_bits < 2:
            continue
        p3 = prime_in_ap(a3, L, 2**(rem_bits-1))
        Np = p1*p2*p3
        if (N % L == Np % L and Np.bit_length() == nb
                and len({p1,p2,p3}) == 3 and math.gcd(Np, L) == 1):
            return N, Np, L
    raise RuntimeError("no pair found; raise attempts / lower B")

# --------------------------------------------------------------------------- #
#  [A]  Reciprocal reduction = the Jacobi escape primitive
# --------------------------------------------------------------------------- #
def jacobi_traced(a, n, trace=None):
    """
    Standard reciprocity Jacobi symbol (a|n), n odd > 0.
    If `trace` is a list, append a human-readable record of every place the
    *current top modulus* n is read, so we can watch the original input N get
    reduced away in a single step.
    """
    assert n > 0 and n % 2 == 1
    a = a % n
    result = 1
    first = True
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
                if trace is not None:
                    trace.append(f"read n mod 8 (n has {n.bit_length()} bits)")
        # reciprocity swap: the big modulus moves to the top ...
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        # ... and is immediately reduced modulo the small argument:
        before_bits = a.bit_length()
        a = a % n
        if trace is not None:
            trace.append(
                f"SWAP+REDUCE: top({before_bits} bits) mod bot({n.bit_length()} bits)"
                f" -> {a.bit_length()} bits"
                + ("   <== original N enters here, as N mod a" if first else "")
            )
            first = False
    return result if n == 1 else 0

def part_A(bits=64, B=16, seed=0):
    print("="*74)
    print("[A] Reciprocal reduction: how the Jacobi algorithm touches N")
    print("="*74)
    N, Np, L = barrier_pair(bits=bits, B=B, seed=seed)
    print(f"  N  = {N}   omega={omega(N)}  ({N.bit_length()} bits)  factors={list(factorint(N))}")
    print(f"  N' = {Np}  omega={omega(Np)} ({Np.bit_length()} bits)  factors={list(factorint(Np))}")
    print(f"  L  = lcm(1..{B}),  N == N' (mod L): {N % L == Np % L}")
    print()
    # Trace ONE Jacobi computation to show N enters once, as N mod a.
    c = 7
    tr = []
    v = jacobi_traced(c, N, trace=tr)
    print(f"  trace of ({c}|N):   value={v}")
    for line in tr:
        print("     " + line)
    print("  => after the first SWAP+REDUCE the operand is < a; the original")
    print("     N survives only as the small residue N mod a (and N mod 8).")
    print("     This single step 'N |-> N mod a' is what the GENERIC RING model")
    print("     forbids (there N is only ever the fixed modulus) and is the")
    print("     whole Jacobi escape.  It is congruence data.")
    print()
    # Value-level blindness on the barrier pair: identical transcripts.
    # Use challenges whose conductor 4c divides L (so N==N' mod L pins them);
    # for B=16, L=720720, these are c in {2,3,5,7,9,11,13,15}.
    chals = [c for c in [2,3,5,7,9,11,13,15]
             if (4*c) % 1 == 0 and L % (4*c) == 0 and math.gcd(c, N) == 1]
    same = all(jacobi_traced(c, N) == jacobi_traced(c, Np) for c in chals)
    print(f"  (c|N) == (c|N') for all {len(chals)} pinned challenges c={chals}: {same}")
    print(f"  yet omega(N)={omega(N)} != omega(N')={omega(Np)}")
    print("  => reciprocal reduction yields only congruence functions of N;")
    print("     omega is provably NOT a congruence function (Dirichlet), so the")
    print("     escape primitive is omega-blind.")
    return N, Np, L

# --------------------------------------------------------------------------- #
#  [B]  Integer-divisibility test = the AKS escape primitive
# --------------------------------------------------------------------------- #
def polymod_mul(f, g, r, N):
    """Multiply polynomials f,g in (Z/N)[X]/(X^r - 1)."""
    out = [0]*r
    for i, fi in enumerate(f):
        if fi == 0: continue
        for j, gj in enumerate(g):
            if gj == 0: continue
            out[(i+j) % r] = (out[(i+j) % r] + fi*gj) % N
    return out

def polypow(base, e, r, N):
    """base^e in (Z/N)[X]/(X^r-1) by square-and-multiply."""
    result = [0]*r; result[0] = 1
    b = base[:]
    while e > 0:
        if e & 1:
            result = polymod_mul(result, b, r, N)
        e >>= 1
        if e:
            b = polymod_mul(b, b, r, N)
    return result

def aks_identity_residual(a, N, r):
    """
    Compute (X+a)^N - (X^N + a) in (Z/N)[X]/(X^r-1); return the coefficient list.
    All-zero  <=>  the freshman's-dream identity holds for this (a,r).
    """
    base = [a % N, 1] + [0]*(r-2) if r >= 2 else [ (a+1) % N ]
    lhs = polypow(base, N, r, N)
    # rhs = X^N + a  in the quotient:  X^N -> X^(N mod r)
    rhs = [0]*r
    rhs[N % r] = (rhs[N % r] + 1) % N
    rhs[0] = (rhs[0] + a) % N
    return [(lhs[i] - rhs[i]) % N for i in range(r)]

def aks_pass_count(N, r, A):
    """
    #{a in 1..A : (X+a)^N == X^N + a  in (Z/N)[X]/(X^r-1)}.
    For PRIME N this is A (identity always holds); the AKS theorem turns a
    bounded version of this into a primality test.
    """
    passes = 0
    for a in range(1, A+1):
        res = aks_identity_residual(a, N, r)
        if all(x == 0 for x in res):
            passes += 1
    return passes

def binomials_mod(N, ks):
    """
    The 'formal witnesses' of the freshman's-dream identity: the integer
    coefficients C(N,k) of (X+1)^N - X^N - 1.  Returns [(k, C(N,k)!=0, C(N,k)%N)].
    Theorem G divergence case (a): the identity holds in Z/N  <=>  N | C(N,k)
    for every 0<k<N, while each C(N,k) is a NONZERO integer.  That 'N | v, v!=0'
    event -- NOT a gcd split -- is what AKS reads, and it fires iff N is prime.
    """
    out = []
    for k in ks:
        c = math.comb(N, k)
        out.append((k, c != 0, c % N))
    return out

def part_B(N, Np, seed=0):
    print()
    print("="*74)
    print("[B] Integer-divisibility test: the AKS freshman's-dream primitive")
    print("="*74)
    print("  Identity  (X+a)^N == X^N + a  in (Z/N)[X]/(X^r-1).")
    print("  It is a zero-test over Z/N whose formal witness is a NONZERO integer")
    print("  (a binomial coefficient) -> it reads the divisibility fact 'N | v'.")
    print()
    # (i) the raw hatch: C(N,k) are nonzero integers, all == 0 mod N  <=>  N prime
    print("  (i) Theorem-G divergence case (a): 'N | v with v != 0 formally'.")
    print("      coefficients C(N,k) of (X+1)^N - X^N - 1 on small N:")
    for M in [7, 15, 105]:          # prime, omega=2, omega=3  (small, so C(M,k) is exact)
        bm = binomials_mod(M, list(range(1, M)))
        allnz = all(nz for _, nz, _ in bm)
        all0modM = all(r == 0 for _, _, r in bm)
        bad = [(k, r) for _, (k, nz, r) in zip(bm, bm) if r != 0][:3]
        tag = "PRIME: N | C(N,k) for ALL k  (identity holds)" if isprime(M) \
              else f"composite: some C(N,k) != 0 mod N  e.g. {bad} (identity fails)"
        print(f"      N={M:4d} omega={omega(M)}: all C nonzero integers={allnz}, "
              f"all==0 mod N={all0modM}  -> {tag}")
    print("      => the certificate is a DIVISIBILITY fact N|v, not a gcd split;")
    print("         it fires iff N is prime -- a prime-symmetric global predicate.")
    print()
    # (ii) efficient (quotient) version on the hard core: pass-count vs omega
    r, A = 7, 8
    print(f"  (ii) efficient version in (Z/N)[X]/(X^{r}-1), a in 1..{A}:")
    p = nextprime(N)                        # omega 1
    N4, _ = rand_k_prime(N.bit_length(), 4) # omega 4
    for M in [p, N, Np, N4]:
        pc = aks_pass_count(M, r, A)
        tag = "PRIME (passes all a)" if isprime(M) else "composite (fails)"
        print(f"      omega={omega(M)}  passes={pc}/{A}   {tag}")
    print("      => passes=A iff prime (omega=1 shell); for every composite the")
    print("         pass-count is identical (0) -- NO grading of omega>=2.")
    print()
    # (iii) perfect-power predicate: constant False on the distinct-prime hard core
    def is_perfect_power(n):
        for k in range(2, n.bit_length()+1):
            r_ = round(n ** (1.0/k))
            for cand in (r_-1, r_, r_+1):
                if cand >= 2 and cand**k == n:
                    return True
        return False
    print(f"  (iii) perfect-power(N)={is_perfect_power(N)}  "
          f"perfect-power(N')={is_perfect_power(Np)}")
    print("      -> Bernstein's other non-generic predicate is also constant on")
    print("         the hard core: a prime-symmetric global property, not a count.")

# --------------------------------------------------------------------------- #
#  [C]  Synthesis
# --------------------------------------------------------------------------- #
def part_C(N, Np, L):
    print()
    print("="*74)
    print("[C] Synthesis: both escape primitives are blind to omega together")
    print("="*74)
    chals = [c for c in [2,3,5,7,9,11,13,15] if L % (4*c) == 0]
    cong_same = all(jacobi_traced(c, N) == jacobi_traced(c, Np)
                    for c in chals if math.gcd(c, N)==1 and math.gcd(c, Np)==1)
    prime_same = (isprime(N) == isprime(Np))       # both False
    print(f"  congruence view (Jacobi + N mod L) identical:  {cong_same and (N%L==Np%L)}")
    print(f"  prime-predicate identical (both composite):     {prime_same}")
    print(f"  same bit length:                                {N.bit_length()==Np.bit_length()}")
    print(f"  omega(N)={omega(N)}  omega(N')={omega(Np)}   Omega: {Omega(N)} vs {Omega(Np)}")
    print()
    print("  VERDICT: generic ring + reciprocal reduction + integer-divisibility")
    print("  test makes Jacobi AND primality easy, yet leaves omega/Omega/semiprime")
    print("  HARD on the hard core.  Reciprocal reduction = congruence functions")
    print("  (omega not one); divisibility test = prime-symmetric shell (omega")
    print("  grading not one); the only per-prime reader is a split (a factor).")

# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    random.seed(seed)
    N, Np, L = part_A(bits=bits, seed=seed)
    part_B(N, Np, seed=seed)
    part_C(N, Np, L)
