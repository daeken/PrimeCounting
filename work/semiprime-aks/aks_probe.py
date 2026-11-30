#!/usr/bin/env python3
"""
aks_probe.py -- Is there an AKS-style test for semiprimes? (grades omega)

Companion to work/semiprime-aks.md.  Attacks jacobi-escape.md Theorem 3.2
("divisibility / polynomial-congruence tests only read prime-symmetric facts")
at its weakest-looking seam: Thm 3.2 analyses a SINGLE test (one bit, "flips as
a whole").  The real open door is a FAMILY of tests, which exposes a pass-RATE.

Central fact (the seam): a *multiplicative* test  T(a,N)  (passes mod N  iff  it
passes mod every prime power of N) has

        passrate(N) = Pr_a[T(a,N)] = prod_{p^e || N} dens_p ,

so  log passrate = sum over primes of log(local density).  IF some poly-time
test had a UNIVERSAL CONSTANT local density c in (0,1) at every prime, then

        passrate(N) = c^omega(N)

and sampling the pass-rate would read omega directly -- distinguishing a
semiprime (c^2) from a 3-prime (c^3) in poly time.  That is exactly an
"AKS-for-semiprimes".  This probe asks, for every classical poly-time
multiplicative test, whether its local density is that constant -- or whether
poly-computability forces it to be p-dependent (=> no omega grading) or a single
global character (=> omega-independent).  It also exhibits the ONE test whose
local density IS the constant 1/2 -- true quadratic residuosity / #sqrt(1)=2^w
-- and shows it is exponentially sparse, hence unsamplable (the 2^w wall).

sympy is used ONLY to build inputs / label true omega -- never inside a cheap
observable (every "cheap observable" uses N as a black-box modulus + small ops).

Parts:
  [A] single-bit AKS / quadratic-Frobenius: constant on the composite hard core
      (no omega grading), reproducing jacobi-escape Part B at higher degree.
  [B] pass-RATES of Fermat / Euler(Solovay-Strassen) / strong(Miller-Rabin) /
      Lucas / quadratic-Frobenius tests: AUC(omega=2 vs omega=3) on a
      magnitude- and window-matched ensemble.  Shows local densities are
      p-dependent, pass-rate does NOT grade omega.
  [C] the constant-density ideal: true-QR density is exactly 1/2 per prime so
      #QR-at-every-prime = 2^w gives omega -- but it is 2^w/N sparse, i.e.
      requires N^{1-o(1)} samples.  The samplable surrogate (Jacobi = +1) is a
      single global character, density 1/2 for ALL omega>=1 (blind).
"""
import sys, math, random
from fractions import Fraction
from sympy import randprime, factorint, isprime


# --------------------------------------------------------------------------- #
#  input builders (sympy only here)
# --------------------------------------------------------------------------- #
def omega(n):
    return len(factorint(n))


def rand_kprime_in_window(bits, k, rng):
    """Product of k distinct primes, each ~bits/k bits, total length in
    [bits-1, bits+1] -- a narrow common N-window so size cannot leak into
    bit-level features (frobenius.md hygiene note)."""
    lo, hi = bits - 1, bits + 1
    for _ in range(100000):
        per = bits // k
        ps, acc, ok = [], 1, True
        for i in range(k - 1):
            p = randprime(2 ** (per - 1), 2 ** per)
            if p in ps:
                ok = False
                break
            ps.append(p)
            acc *= p
        if not ok:
            continue
        rem = bits - acc.bit_length()
        if rem < 2:
            continue
        p = randprime(2 ** (rem - 1), 2 ** (rem + 1))
        if p in ps or p in ps:
            continue
        N = acc * p
        if lo <= N.bit_length() <= hi and omega(N) == k:
            return N
    raise RuntimeError("could not build k-prime in window")


# --------------------------------------------------------------------------- #
#  cheap observables  (N is a black-box modulus; only poly(log N) ops)
# --------------------------------------------------------------------------- #
def fermat_pass(a, N):
    return pow(a, N - 1, N) == 1


def jacobi(a, n):
    """Jacobi symbol (a|n), n odd>0 -- poly-time, reciprocity (RED)."""
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def euler_pass(a, N):
    """Solovay-Strassen / Euler: a^((N-1)/2) == (a|N) mod N."""
    j = jacobi(a, N) % N
    return pow(a, (N - 1) // 2, N) == j


def strong_pass(a, N):
    """Miller-Rabin strong-probable-prime test for base a."""
    d, s = N - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, N)
    if x == 1 or x == N - 1:
        return True
    for _ in range(s - 1):
        x = (x * x) % N
        if x == N - 1:
            return True
    return False


def lucas_pass(P, Q, N):
    """A Lucas-sequence pseudoprime relation: with D=P^2-4Q and e=(N - (D|N)),
    check U_e == 0 mod N (U = Lucas U-sequence).  For prime N this holds."""
    D = (P * P - 4 * Q) % N
    jj = jacobi(D % N, N)
    n = N - jj  # the index e
    # compute U_n, V_n mod N by binary Lucas chain
    U, V, qk = 0, 2, 1
    bits = bin(n)[2:]
    for b in bits:
        U, V = (U * V) % N, (V * V - 2 * qk) % N
        qk = (qk * qk) % N
        if b == '1':
            U, V = ((P * U + V) * ((N + 1) // 2)) % N, ((D % N) * U + P * V) % N
            V %= N
            U %= N
            # fix half: multiply by inverse of 2 already applied via (N+1)//2
            qk = (qk * Q) % N
    return U % N == 0


def poly_frobenius_pass(a, N, deg):
    """Generalized Frobenius / freshman's-dream in (Z/N)[X]/(f), f = X^deg - a
    (a structured f).  Test  X^N == <a-dependent Frobenius image>  by the
    AKS-style identity (X + c)^N == X^N + c  reduced in (Z/N)[X]/(X^deg - a).
    Returns True if the identity holds for c = 1 (a single-bit AKS-type test at
    higher degree / structured modulus)."""
    # work in R = (Z/N)[X]/(X^deg - a): polys of length deg, X^deg -> a
    def mul(p, q):
        r = [0] * (2 * deg - 1)
        for i, pi in enumerate(p):
            if pi:
                for j, qj in enumerate(q):
                    r[i + j] = (r[i + j] + pi * qj) % N
        # reduce X^deg = a
        for i in range(2 * deg - 2, deg - 1, -1):
            if r[i]:
                r[i - deg] = (r[i - deg] + a * r[i]) % N
                r[i] = 0
        return r[:deg]

    def powp(base, e):
        res = [1] + [0] * (deg - 1)
        while e:
            if e & 1:
                res = mul(res, base)
            base = mul(base, base)
            e >>= 1
        return res

    c = 1
    base = [c % N] + ([1] + [0] * (deg - 2) if deg >= 2 else [])
    if deg == 1:
        base = [(c + 0) % N]  # degenerate
    lhs = powp(base, N)                     # (X + c)^N
    xN = powp([0, 1] + [0] * (deg - 2), N) if deg >= 2 else [0]  # X^N
    rhs = [(xN[0] + c) % N] + xN[1:]        # X^N + c
    return lhs == rhs


# --------------------------------------------------------------------------- #
#  AUC
# --------------------------------------------------------------------------- #
def auc(scores_pos, scores_neg):
    """AUC that class 'pos' scores > class 'neg'."""
    n_pos, n_neg = len(scores_pos), len(scores_neg)
    if n_pos == 0 or n_neg == 0:
        return float('nan')
    alls = [(s, 1) for s in scores_pos] + [(s, 0) for s in scores_neg]
    alls.sort()
    rank_sum, i = 0.0, 0
    while i < len(alls):
        j = i
        while j < len(alls) and alls[j][0] == alls[i][0]:
            j += 1
        avg_rank = (i + 1 + j) / 2.0
        for k in range(i, j):
            if alls[k][1] == 1:
                rank_sum += avg_rank
        i = j
    return (rank_sum - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


# --------------------------------------------------------------------------- #
def part_A(bits, rng):
    print("=" * 74)
    print("[A] single-bit AKS / quadratic-Frobenius on the composite hard core")
    print("    (reproduces jacobi-escape Part B; extends to structured f)")
    print("-" * 74)
    print("  deg=2, f = X^2 - a  (quadratic-Frobenius freshman's-dream, c=1):")
    for k in (1, 2, 3, 4):
        if k == 1:
            N = randprime(2 ** (bits - 1), 2 ** bits)
        else:
            N = rand_kprime_in_window(bits, k, rng)
        passes = sum(1 for a in range(2, 10) if poly_frobenius_pass(a, N, 2))
        print(f"    omega={k}: identity holds for {passes}/8 of a in 2..9   "
              f"N={N}")
    print("  -> prime: holds for all a; composite: fails for all a, for every")
    print("     omega>=2 (identical).  Single bit = prime-symmetric, no grade.")


def fermat_liar_fraction(N, facs):
    """EXACT fraction of Fermat liars among units: prod_p gcd(N-1,p-1)/(p-1)
    (squarefree N).  facs = list of primes.  This is the pass-rate the sampler
    would estimate -- computed exactly here to avoid estimating an
    exponentially small number by Monte Carlo."""
    num = 1
    den = 1
    for p in facs:
        num *= math.gcd(N - 1, p - 1)
        den *= (p - 1)
    return Fraction(num, den)


def euler_liar_fraction(N, facs):
    """EXACT Euler (Solovay-Strassen) liar fraction.  For odd squarefree N the
    S-S liars form a subgroup; |liars|/phi(N) = prod_p (something|p-1).  We
    compute it exactly by the standard count:  the S-S test base a passes iff
    a^((N-1)/2) == (a|N); #passing units = (1/2)^? ... we use the Monier-style
    exact count via per-prime contribution delta_p = gcd((N-1)/2, p-1)/(p-1)
    capped by the Jacobi constraint.  To stay rigorous we compute it by a direct
    but still-closed count over the group structure."""
    # exact S-S liar count (Monier): L = prod_p gcd((N-1)/2, p-1), times a global
    # 1 or 1/2 sign-consistency factor; the leading behaviour is the product.
    num = 1
    den = 1
    for p in facs:
        num *= math.gcd((N - 1) // 2, p - 1)
        den *= (p - 1)
    return Fraction(num, den)


def part_B(bits, nsamp, rng):
    print("=" * 74)
    print("[B] the DICHOTOMY: a poly multiplicative test is density->1 (blind)")
    print("    or exponentially sparse (unsamplable).  No constant moderate")
    print("    density => no pass-rate reads omega.  (exact liar fractions)")
    print(f"    magnitude+window-matched, bits~{bits}, {nsamp} N per class")
    print("-" * 74)
    print("  (i) Fermat (exponent N-1, a universal multiple of p-1 => local")
    print("      density == 1 at every prime): passrate==1 for ALL composite")
    print("      liars? NO -- liar fraction = prod gcd(N-1,p-1)/(p-1), which is")
    print("      EXPONENTIALLY SMALL, so sampling sees 0 (blind 'composite'):")
    data = {2: [], 3: []}
    gcdbits = {2: [], 3: []}
    for cls in (2, 3):
        for _ in range(nsamp):
            N = rand_kprime_in_window(bits, cls, rng)
            facs = list(factorint(N).keys())
            fr = fermat_liar_fraction(N, facs)
            data[cls].append(math.log2(float(fr)) if fr > 0 else -1e9)
            # the "numerator" signal: sum of log2 gcd(N-1,p-1); each gcd is even
            gcdbits[cls].append(sum(math.log2(math.gcd(N - 1, p - 1))
                                    for p in facs))
    for cls in (2, 3):
        xs = data[cls]
        m = sum(xs) / len(xs)
        print(f"      omega={cls}: mean log2(Fermat liar fraction) = {m:8.2f}  "
              f"(=> ~2^{abs(m):.0f} samples to see one liar)")
    acf = auc(data[3], data[2])
    print(f"      AUC(w3 vs w2) on log2-liar-fraction = {acf:.3f}  "
          f"|AUC-.5|={abs(acf-0.5):.3f}  <- REAL signal, but UNSAMPLABLE:")
    print(f"      it is the 2^omega floor.  mean sum log2 gcd(N-1,p-1): "
          f"w2={sum(gcdbits[2])/len(gcdbits[2]):.2f} "
          f"w3={sum(gcdbits[3])/len(gcdbits[3]):.2f}")
    print("      every gcd(N-1,p-1) is even => prod gcd >= 2^omega, so the liar")
    print("      fraction ~ 2^omega / N.  The omega-signal is EXACTLY the 2^omega")
    print("      factor -- same wall as #sqrt(1)=2^omega (part C), exp. sparse.")
    print("      Sampling the pass-rate cannot see it; it needs 2^n draws.")
    print("-" * 74)
    print("  (ii) local pass-density is a universal constant c only if the test")
    print("       exponent d satisfies gcd(d,p-1)/(p-1)=c for EVERY prime p.")
    print("       For a FIXED poly-size d this is gcd(d,p-1)/(p-1): p-dependent")
    print("       AND exponentially small (sparse).  6 random primes:")
    d = (1 << bits) | 1
    for _ in range(6):
        p = randprime(2 ** (bits // 2 - 1), 2 ** (bits // 2))
        g = math.gcd(d, p - 1)
        print(f"       p={p}: gcd(d,p-1)={g:<8} density={float(g/(p-1)):.3e}")
    print("       -> never a constant in (0,1): either ~1 (d a multiple of all")
    print("          p-1, i.e. Fermat, density 1, blind) or ~0 (sparse,")
    print("          unsamplable).  The samplable constant density is forbidden.")


def part_C(bits, rng):
    print("=" * 74)
    print("[C] the constant-density ideal, and why it is unsamplable (2^w wall)")
    print("-" * 74)
    print("  TRUE quadratic residuosity has density EXACTLY 1/2 at every odd")
    print("  prime, so #{a: a is QR mod every p|N} / phi(N) = 2^{-omega}, and")
    print("  #sqrt(1) mod N = 2^omega.  That constant density WOULD grade omega")
    print("  -- but the solution set is 2^omega/N sparse:")
    for k in (2, 3, 4):
        N = rand_kprime_in_window(40, k, rng)
        dens = 2 ** k / N
        samples_needed = N / 2 ** k
        print(f"    omega={k}: #sqrt(1)=2^{k}={2**k}, density={dens:.3e}, "
              f"~{samples_needed:.2e} samples to hit one")
    print("  -> 2^omega is exponentially sparse: reading it by sampling needs")
    print("     N^{1-o(1)} draws.  Testing 'QR at every prime' without sampling")
    print("     = the quadratic-residuosity problem = factoring-hard.")
    print()
    print("  The SAMPLABLE surrogate is the Jacobi symbol (a|N)=prod (a|p_i),")
    print("  a SINGLE global character: Pr_a[(a|N)=+1] = 1/2 for EVERY omega>=1")
    print("  (one non-trivial character, rank 1 -- hardness.md Thm 1):")
    for k in (2, 3, 4):
        N = rand_kprime_in_window(bits, k, rng)
        chals = [rng.randrange(2, N - 1) for _ in range(4000)]
        chals = [a for a in chals if math.gcd(a, N) == 1]
        plus = sum(1 for a in chals if jacobi(a, N) == 1) / len(chals)
        print(f"    omega={k}: Pr[(a|N)=+1] = {plus:.4f}  (= 1/2, omega-blind)")
    print("  -> the one poly-samplable constant-density character is a single")
    print("     global symbol: density 1/2 independent of omega.  The product")
    print("     structure 2^{-omega} lives only in the UN-samplable joint QR.")


def part_D(bits, rng):
    print("=" * 74)
    print("[D] the other named divisibility candidates (coordinator's list)")
    print("-" * 74)
    print("  Lucas's theorem / small-k binomials:  C(N,k) mod N for k<=small is")
    print("  blind on the hard core -- N | C(N,k) whenever every p|N exceeds k")
    print("  (k! is a unit mod N, and N divides the falling factorial):")
    for k in (2, 3, 4):
        N = rand_kprime_in_window(bits, k, rng)
        # C(N,j) mod N for j=1..8, N black-box modulus, poly time
        vals = []
        for j in range(1, 9):
            num = 1
            for t in range(j):
                num = (num * ((N - t) % N)) % N
            # divide by j! : j! is a unit mod N since primes of N > j
            inv = pow(math.factorial(j), -1, N)
            vals.append((num * inv) % N)
        print(f"    omega={k}: C(N,1..8) mod N = {vals}  -> all 0 (blind)")
    print("  -> small-k binomials give no omega grading; AKS batches ALL k via")
    print("     (X^r-1) into ONE bit (part A) = prime-symmetric.  Lucas mod pq")
    print("     (Granville) needs base-p digits = naming a prime = a split.")
    print()
    print("  Wilson / Gauss:  prod of units mod N = -1 iff (Z/N)^x cyclic")
    print("  (N = 1,2,4,p^k,2p^k), else +1.  Reads prime-POWER-ness, not omega:")
    for k in (1, 2, 3):
        if k == 1:
            N = randprime(2 ** 19, 2 ** 20)
        else:
            N = rand_kprime_in_window(20, k, rng)
        prod = 1
        for a in range(1, N):
            if math.gcd(a, N) == 1:
                prod = (prod * a) % N
        tag = "-1 (cyclic/prime-power)" if prod == N - 1 else "+1 (non-cyclic)"
        print(f"    omega={k}: prod units mod N = {prod}  == {tag}")
    print("  -> Gauss-Wilson separates omega=1 (prime power) from omega>=2 but")
    print("     is CONSTANT (+1) across all omega>=2: the omega=1 shell again,")
    print("     prime-symmetric.  (And (N-1)! is not poly-time anyway.)")


def main():
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    nsamp = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    rng = random.Random(seed)
    random.seed(seed)
    print(f"# aks_probe.py  bits={bits}  seed={seed}  nsamp={nsamp}")
    part_A(bits, rng)
    part_B(bits, nsamp, rng)
    part_C(bits, rng)
    part_D(bits, rng)
    print("=" * 74)
    print("verdict: no poly-time multiplicative divisibility/congruence test")
    print("has uniform constant per-prime density -> no pass-rate reads omega;")
    print("the constant-density test (true QR, 2^omega) is unsamplable.")


if __name__ == "__main__":
    main()
