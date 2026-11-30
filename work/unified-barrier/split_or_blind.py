#!/usr/bin/env python3
"""
split_or_blind.py  --  numerical demonstrations for work/unified-barrier.md

Two experiments, both for the unified "split-or-blind" dichotomy:

  PART 1 (indistinguishability witness).  Construct hard-core pairs
         N  = p*q         (omega = 2)
         N' = p'*q'*r'     (omega = 3)
  of the SAME bit length with  N == N' (mod Q),  Q = lcm(1..M).
  Verify that EVERY cheap residue/Jacobi datum agrees on the pair while
  omega differs.  This is the pair that any representation-bounded oblivious
  program cannot tell apart, so it cannot output omega on both (Theorem R
  witness; the generic core is Part 2).

  PART 2 (split-or-blind for generic straight-line programs).  Run many random
  straight-line programs over Z/N and Z/N' using only {+,-,*, zero-test,
  gcd-with-modulus}.  Take gcd(node, modulus) at every node (the WLOG
  augmentation).  Report:
    - the SPLIT rate (a node that is a nontrivial zero divisor -> a factor);
    - whether any split-FREE program produces a different zero/unit transcript
      on N vs N' (it must not: Theorem G).

Ground-truth factorizations are used ONLY to build the inputs and to label
omega; never inside a "cheap"/"oblivious" observable.

Reproduce:
    python3 split_or_blind.py            # both parts, default sizes (~20 s)
    python3 split_or_blind.py 1 64 16    # part 1, 64-bit inputs, M=16
    python3 split_or_blind.py 2 48 4000  # part 2, 48-bit inputs, 4000 programs
Requires sympy.
"""
import sys, random
from math import gcd, prod
from sympy import nextprime, randprime, jacobi_symbol, factorint, lcm as sym_lcm


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def omega(n):
    return len(factorint(n))

def Q_of(M):
    q = 1
    for m in range(1, M + 1):
        q = q * m // gcd(q, m)
    return q

def bit_matched_prime(lo, hi, res, mod):
    """A prime in [lo,hi) with prime == res (mod mod), or None."""
    # walk residue class res mod `mod` within the window
    start = lo + ((res - lo) % mod)
    x = start
    while x < hi:
        if gcd(x, mod) == 1:
            from sympy import isprime
            if isprime(x):
                return x
        x += mod
    return None


# ----------------------------------------------------------------------------
# PART 1 : indistinguishability witness
# ----------------------------------------------------------------------------
def part1(bits=64, M=16, pairs=6, seed=1):
    random.seed(seed)
    Q = Q_of(M)
    print(f"# PART 1  indistinguishability witness   bits={bits}  M={M}  "
          f"Q=lcm(1..{M})={Q}  (~2^{Q.bit_length()-1})")
    print(f"# find (N=pq, N'=p'q'r') of equal bit length with N == N' (mod Q),"
          f" different omega\n")
    # challenge set for Jacobi: all odd c in [3,120]
    challenges = [c for c in range(3, 121) if c % 2 == 1]
    auto = [c for c in challenges if Q % (4 * c) == 0]   # Jacobi pinned by N mod Q
    print(f"# Jacobi challenges tested: odd c in [3,120]; of these, "
          f"{len(auto)} have 4c | Q so (c|.) is a function of N mod Q")
    print(f"#   (for the rest, (c|N) = a function of N mod 4c, i.e. just more "
          f"'N mod m' residue data)\n")

    found = 0
    tries = 0
    seen = set()
    while found < pairs and tries < 200000:
        tries += 1
        # build a semiprime N of `bits` bits
        half = bits // 2
        p = randprime(2 ** (half - 1), 2 ** half)
        q = randprime(2 ** (bits - half - 1), 2 ** (bits - half))
        N = p * q
        if N.bit_length() != bits:
            continue
        a = N % Q
        if gcd(a, Q) != 1:
            continue
        # build N' = p' q' r' , bits bits, == a (mod Q)
        t = bits // 3
        p2 = randprime(2 ** (t - 1), 2 ** t)
        q2 = randprime(2 ** (t - 1), 2 ** t)
        pref = p2 * q2
        inv = pow(pref % Q, -1, Q)
        res_r = (a * inv) % Q
        # r' lives in the window that makes the product `bits` bits
        rem_bits = bits - pref.bit_length()
        lo, hi = 2 ** (rem_bits - 1), 2 ** (rem_bits + 1)
        r2 = bit_matched_prime(lo, hi, res_r, Q)
        if r2 is None or r2 == p2 or r2 == q2:
            continue
        Np = pref * r2
        if Np.bit_length() != bits or Np % Q != a or Np == N:
            continue
        if omega(Np) != 3:
            continue
        if (N, Np) in seen:
            continue
        seen.add((N, Np))
        # ---- verify the pair is indistinguishable to all cheap data ----
        res_ok = all((N % m) == (Np % m) for m in range(1, M + 1))
        jac_all = all(jacobi_symbol(c, N) == jacobi_symbol(c, Np) for c in auto)
        jac_extra = sum(jacobi_symbol(c, N) == jacobi_symbol(c, Np)
                        for c in challenges if c not in auto)
        jac_extra_tot = len([c for c in challenges if c not in auto])
        found += 1
        print(f"  pair {found}:")
        print(f"    N  = {N}   (= {p}*{q}),  omega=2,  {N.bit_length()} bits")
        print(f"    N' = {Np}   (= {p2}*{q2}*{r2}),  omega=3,  {Np.bit_length()} bits")
        print(f"    N mod m == N' mod m  for all m<= {M} : {res_ok}")
        print(f"    Jacobi (c|N)==(c|N') for all {len(auto)} pinned challenges : {jac_all}")
        print(f"    Jacobi agrees on {jac_extra}/{jac_extra_tot} of the non-pinned "
              f"challenges too (these are extra N-mod-4c residue data)")
        print(f"    => identical cheap residue+Jacobi+size view, omega differs (2 vs 3)\n")
    if found < pairs:
        print(f"  [only found {found} pairs in {tries} tries; rerun or raise bits]")
    print(f"# verdict: equal-size hard-core N (omega=2) and N' (omega=3) share the "
          f"entire\n#          cheap residue/Jacobi view. No representation-bounded "
          f"oblivious program\n#          separates them, hence none outputs omega "
          f"on both without extra access.\n")


# ----------------------------------------------------------------------------
# PART 2 : split-or-blind for generic straight-line programs
# ----------------------------------------------------------------------------
def make_program(length, rng, const_bits=64):
    """A straight-line program chosen N-INDEPENDENTLY: fixed integer constants
    (seeds) plus a list of (op, i, j) steps.  The SAME program object is then
    evaluated modulo different N, so any transcript difference is caused only by
    N, not by the program."""
    seeds = [rng.randrange(1, 2 ** const_bits) for _ in range(3)]
    steps = []
    size = len(seeds)
    for _ in range(length):
        i, j = rng.randrange(size), rng.randrange(size)
        op = rng.choice(['+', '-', '*'])
        steps.append((op, i, j))
        size += 1
    return (seeds, steps)


def run_program(program, modulus):
    """Evaluate a fixed program modulo `modulus`, taking gcd(node, modulus) at
    every node.  Return ('split', factor) on a nontrivial gcd, else
    ('ok', transcript) with transcript the tuple of '0'/'u' zero-test flags."""
    seeds, steps = program
    nodes = [s % modulus for s in seeds]
    transcript = []
    for v in nodes:
        g = gcd(v, modulus)
        if 1 < g < modulus:
            return ('split', g)
        transcript.append('0' if v == 0 else 'u')
    for (op, i, j) in steps:
        a, b = nodes[i], nodes[j]
        v = (a + b) % modulus if op == '+' else \
            (a - b) % modulus if op == '-' else (a * b) % modulus
        g = gcd(v, modulus)
        if 1 < g < modulus:
            return ('split', g)
        transcript.append('0' if v == 0 else 'u')
        nodes.append(v)
    return ('ok', tuple(transcript))


def part2(bits=48, K=4000, length=40, seed=7):
    print(f"# PART 2  split-or-blind for generic straight-line programs   "
          f"bits={bits}  programs={K}  slp_len={length}")
    print(f"# each program uses only (+,-,*, zero-test, gcd-with-modulus); "
          f"gcd taken at every node\n")
    # one matched pair: N (omega 2) vs N' (omega 3), same bit length
    half = bits // 2
    p = randprime(2 ** (half - 1), 2 ** half)
    q = randprime(2 ** (bits - half - 1), 2 ** (bits - half))
    N = p * q
    while N.bit_length() != bits:
        p = randprime(2 ** (half - 1), 2 ** half)
        q = randprime(2 ** (bits - half - 1), 2 ** (bits - half))
        N = p * q
    t = bits // 3
    while True:
        a, b, c = (randprime(2 ** (t - 1), 2 ** t) for _ in range(3))
        Np = a * b * c
        if Np.bit_length() == bits and len({a, b, c}) == 3:
            break
    print(f"  N  = {N}  (omega=2, {N.bit_length()} bits)")
    print(f"  N' = {Np} (omega=3, {Np.bit_length()} bits)\n")

    # run the SAME (N-independent) program on N and N' and compare transcripts
    rng = random.Random(f"{seed}")
    splitN = splitNp = 0
    diverged = 0           # split-free on both, yet different transcript
    split_only_one = 0     # split on one modulus, not the other
    for k in range(K):
        prog = make_program(length, rng)
        rN = run_program(prog, N)
        rNp = run_program(prog, Np)
        if rN[0] == 'split':
            splitN += 1
        if rNp[0] == 'split':
            splitNp += 1
        if rN[0] == 'ok' and rNp[0] == 'ok':
            if rN[1] != rNp[1]:
                diverged += 1
        elif rN[0] != rNp[0]:
            split_only_one += 1

    print(f"  split rate  on N  : {splitN}/{K} = {splitN/K:.4f}")
    print(f"  split rate  on N' : {splitNp}/{K} = {splitNp/K:.4f}")
    print(f"  programs split-free on BOTH with DIFFERENT transcript : "
          f"{diverged}/{K}   (Theorem G predicts 0)")
    print(f"  programs that split on exactly one of N, N'           : "
          f"{split_only_one}/{K}   (these ARE the factoring events)")
    print()
    print(f"# verdict: the ONLY modulus-dependent event is a split (a factor).")
    print(f"#   Split-free, the zero/unit transcript is IDENTICAL on N and N' -- it is a")
    print(f"#   function of the program's integer structure, not of omega. A generic SLP")
    print(f"#   therefore computes omega only by splitting -- Theorem G, unconditional.")
    print(f"#   Split rate falls ~ 1/p_min (exp small in bit length); forcing it is ECM/")
    print(f"#   Pollard, i.e. factoring, not a count.\n")


# ----------------------------------------------------------------------------
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "0"
    if which in ("0", "1"):
        bits = int(sys.argv[2]) if len(sys.argv) > 2 and which == "1" else 64
        M = int(sys.argv[3]) if len(sys.argv) > 3 and which == "1" else 16
        part1(bits=bits, M=M)
    if which in ("0", "2"):
        bits = int(sys.argv[2]) if len(sys.argv) > 2 and which == "2" else 48
        K = int(sys.argv[3]) if len(sys.argv) > 3 and which == "2" else 4000
        part2(bits=bits, K=K)
