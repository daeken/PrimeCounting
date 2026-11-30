"""escape_routes.py -- numerics for the routes that Theorem 1 of
semiprime-identity.md leaves open (or closes only conditionally).

Part A  Growing families carry one-sided count information (Korselt).
        A FIXED finite set of Fermat bases is fooled by semiprimes; the growing
        family "all bases coprime to N" accepts exactly primes and Carmichael
        numbers, and every Carmichael number has Omega >= 3.  This is the
        checklist item C14 example: a conjunction whose length grows with N
        can carry count information that no fixed conjunction carries.

Part B  Random inputs.  Theorem 1 is a worst-case statement (fooling pairs).
        Here: acceptance / sign rates of the 37-test battery of
        fixed_shape_pairs.py on random balanced pq and pqr drawn from the same
        narrow window [2^40, 2^40.5) (size control, see frobenius-probe notes).

Part C  Elliptic curves.  The proof of Theorem 1 uses x^{s'} = x in A/s'A.  The
        elliptic analogue needs auxiliary primes s with #E(F_s) = s - 1
        (trace a_s = 2).  Infinitely many such primes is a Lang-Trotter /
        Bunyakovsky-type statement (open), so the EC version of Thm 1 is
        conditional.  For the CM curve E: y^2 = x^3 + 2 (Q = (-1, 1) of
        infinite order) the primes s = 1 + 3y^2 have a_s in {+-2, +-(1+-3y)},
        so a_s = 2 is easy to hit, and the construction produces explicit
        fooling pairs.  Arithmetic is x-only (Montgomery-style ladder over
        Z/N, no inversions), so it runs unchanged on composite N.

Run:  python3 escape_routes.py [A|B|C ...]      (default: all; ~2 min total)
"""
import sys
import random
from math import gcd, isqrt
import silib as S


# ====================================================================== Part A
def part_a(limit=1_000_000):
    print(f"== Part A: Fermat bases, fixed vs growing family (odd composite N <= {limit})")
    spf = S.spf_table(limit)
    bases = [2, 3, 5, 7, 11, 13]
    classes = ["pq", "p^2", "Omega=3", "Omega>=4"]
    # pass[k][cls] = #N in cls passing Fermat a^{N-1}=1 for the first k bases
    passed = [{c: 0 for c in classes} for _ in range(len(bases) + 1)]
    carm = {c: 0 for c in classes}
    examples = {}
    total = {c: 0 for c in classes}
    for n in range(9, limit + 1, 2):
        if spf[n] == n:
            continue
        f = S.factor_small(n, spf)
        Om = sum(f.values())
        if Om == 2:
            cls = "pq" if len(f) == 2 else "p^2"
        elif Om == 3:
            cls = "Omega=3"
        else:
            cls = "Omega>=4"
        total[cls] += 1
        k = 0
        for a in bases:
            if pow(a, n - 1, n) != 1:
                break
            k += 1
        for j in range(k + 1):
            passed[j][cls] += 1
        if cls == "pq" and k >= 2 and ("pq", k) not in examples:
            examples[("pq", k)] = n
        # Korselt: squarefree and p-1 | n-1 for every p | n  (labelling only)
        if all(e == 1 for e in f.values()) and all((n - 1) % (p - 1) == 0 for p in f):
            carm[cls] += 1
    print(f"   totals: " + ", ".join(f"{c}={total[c]}" for c in classes))
    print(f"   {'Fermat bases':<26}" + "".join(f"{c:>11}" for c in classes))
    for j in range(1, len(bases) + 1):
        lab = "{" + ",".join(map(str, bases[:j])) + "}"
        print(f"   {lab:<26}" + "".join(f"{passed[j][c]:>11}" for c in classes))
    print(f"   {'ALL a coprime (Carmichael)':<26}" + "".join(f"{carm[c]:>11}" for c in classes))
    ex = ", ".join(f"{v} = {'*'.join(map(str, sorted(S.factor_small(v, spf))))} (passes {k} bases)"
                   for (_, k), v in sorted(examples.items()))
    print(f"   semiprime examples passing several fixed bases: {ex}")
    print("   Korselt: a Carmichael number is squarefree with p-1 | N-1 for all p | N; for N = pq this")
    print("   forces p-1 | q-1 and q-1 | p-1, i.e. p = q.  So the growing family accepts only primes and")
    print("   numbers with Omega >= 3 (one-sided count information), while for every FIXED finite base set")
    print("   Theorem 1 supplies Omega=2 / Omega=3 pairs that it answers identically.\n")


# ====================================================================== Part B
def balanced_sample(k_primes, lo_bits, hi_bits, count, rng):
    lo, hi = 1 << lo_bits, int(2 ** hi_bits)
    per = (lo_bits + hi_bits) / 2 / k_primes
    out = []
    seen = set()
    while len(out) < count:
        ps = []
        for _ in range(k_primes):
            b = per + rng.uniform(-0.6, 0.6)
            ps.append(_prime_near(2 ** b, rng))
        if len(set(ps)) < k_primes:
            continue
        n = 1
        for p in ps:
            n *= p
        if lo <= n < hi and n not in seen and n % 2 == 1:
            seen.add(n)
            out.append(n)
    return out


def _prime_near(x, rng):
    n = int(x) | 1
    n += 2 * rng.randrange(0, 50)
    while not S.is_probable_prime(n, rounds=4):
        n += 2
    return n


def part_b(count=5000, seed=11):
    import fixed_shape_pairs as F
    print(f"== Part B: the fixed-shape battery on random balanced inputs in [2^40, 2^40.5), {count} per class")
    rng = random.Random(seed)
    P = F.programs()
    pq = balanced_sample(2, 40, 40.5, count, rng)
    pqr = balanced_sample(3, 40, 40.5, count, rng)
    res = {}
    for lab, Ns in (("pq", pq), ("pqr", pqr)):
        acc = {nm: 0 for nm in P}
        for n in Ns:
            o = F.outputs(n, P)
            for nm, (kd, _) in P.items():
                if kd == "zero":
                    acc[nm] += o[nm]
                else:
                    acc[nm] += (o[nm] == 1)
        res[lab] = acc
    zero = [nm for nm, (kd, _) in P.items() if kd == "zero"]
    jac = [nm for nm, (kd, _) in P.items() if kd == "jac"]
    zp = sum(res["pq"][nm] for nm in zero)
    zr = sum(res["pqr"][nm] for nm in zero)
    print(f"   zero tests ({len(zero)}): total acceptances  pq: {zp}   pqr: {zr}   (out of {len(zero) * count} each)")
    w = max(len(x) for x in jac)
    print(f"   Jacobi outputs, fraction of +1 (sd ~ {0.5 / count ** 0.5:.3f}):")
    for nm in jac:
        a, b = res["pq"][nm] / count, res["pqr"][nm] / count
        print(f"     {nm:<{w}}   pq {a:.3f}   pqr {b:.3f}   diff {a - b:+.3f}")
    m8p = [sum(1 for n in pq if n % 8 == r) / count for r in (1, 3, 5, 7)]
    m8r = [sum(1 for n in pqr if n % 8 == r) / count for r in (1, 3, 5, 7)]
    print("   selector N mod 8 (1,3,5,7):  pq " + " ".join(f"{x:.3f}" for x in m8p)
          + "   pqr " + " ".join(f"{x:.3f}" for x in m8r) + "\n")


# ====================================================================== Part C
EC_B = 2                 # E: y^2 = x^3 + 2  (j = 0, CM by Z[zeta_3]); a = 0
QX = -1                  # Q = (-1, 1), infinite order


def xdbl(P, n):
    X, Z = P
    X2, Z2 = X * X % n, Z * Z % n
    Z3 = Z2 * Z % n
    return ((X2 * X2 - 8 * EC_B * X * Z3) % n, 4 * Z * (X2 * X + EC_B * Z3) % n)


def xadd(P1, P2, D, n):
    X1, Z1 = P1
    X2, Z2 = P2
    XD, ZD = D
    t1 = X1 * X2 % n
    zz = Z1 * Z2 % n
    s = (X1 * Z2 + X2 * Z1) % n
    d = (X1 * Z2 - X2 * Z1) % n
    return (ZD * ((t1 * t1 - 4 * EC_B * zz * s) % n) % n, XD * d % n * d % n)


def xmul(k, n):
    """x-only ladder for [k]Q over Z/n; returns projective (X : Z)."""
    Q = (QX % n, 1 % n)
    if k == 0:
        return (1 % n, 0)
    if k < 0:
        k = -k                      # x([-k]Q) = x([k]Q)
    R0, R1 = Q, xdbl(Q, n)
    for bit in bin(k)[3:]:
        if bit == "1":
            R0, R1 = xadd(R0, R1, Q, n), xdbl(R1, n)
        else:
            R1, R0 = xadd(R0, R1, Q, n), xdbl(R0, n)
    return R0


def ec_programs():
    P = {}
    for name, e in (("[N+1]Q=O", lambda N: N + 1), ("[N-1]Q=O", lambda N: N - 1),
                    ("[N^2-1]Q=O", lambda N: N * N - 1), ("[2N+1]Q=O", lambda N: 2 * N + 1)):
        P[name] = ("zero", lambda N, m, e=e: xmul(e(N), m)[1] % m)
    for name, e in (("[N]Q=+-Q", lambda N: N), ("[N^2]Q=+-Q", lambda N: N * N),
                    ("[N+2]Q=+-[3]Q", lambda N: N + 2)):
        def f(N, m, e=e, name=name):
            X, Z = xmul(e(N), m)
            X0, Z0 = xmul(3 if "[3]" in name else 1, m)
            return (X * Z0 - X0 * Z) % m
        P[name] = ("zero", f)
    for name, e in (("J(x([N]Q))", lambda N: N), ("J(x([N+1]Q))", lambda N: N + 1),
                    ("J(x([N^2]Q))", lambda N: N * N)):
        P[name] = ("jac", lambda N, m, e=e: (lambda XZ: XZ[0] * XZ[1] % m)(xmul(e(N), m)))
    return P


def ec_outputs(N, P):
    out = {}
    for nm, (kd, f) in P.items():
        v = f(N, N)
        out[nm] = int(v % N == 0) if kd == "zero" else S.jacobi(v, N)
    out["selector N mod 12"] = N % 12
    return out


def part_c(bits=32, seed=3):
    print(f"== Part C: elliptic-curve fooling pair on E: y^2 = x^3 + 2, Q = (-1,1)  (bits={bits}, seed={seed})")
    rng = random.Random(seed)
    P = ec_programs()
    # t: generic prime, t = 2 mod 3 -> E supersingular at t, #E(F_t) = t + 1
    t = S.random_prime(bits, cond=lambda x: x % 3 == 2, rng=rng)
    # s: prime of the form 1 + 3y^2 (y = 0 mod 4) with [s-1]Q = O mod s, i.e. a_s = 2
    tries_s = 0
    while True:
        y = 4 * rng.randrange(1 << (bits // 2 - 3), 1 << (bits // 2 - 2))
        s = 1 + 3 * y * y
        tries_s += 1
        if S.is_probable_prime(s, rounds=8) and xmul(s - 1, s)[1] % s == 0 and s != t:
            break
    N = s * t
    L = S.lcm(S.lcm(s - 1, t + 1), 24)
    jac = [nm for nm, (kd, _) in P.items() if kd == "jac"]
    k = rng.randrange(1, 1 << 8)
    tries = 0
    while True:
        k += 1
        tries += 1
        sp = 1 + 3 * (k * L) ** 2          # = 1 mod L^2, so N' = N mod (s-1) and mod (t+1)
        if not S.is_probable_prime(sp, rounds=4):
            continue
        if xmul(sp - 1, sp)[1] % sp:        # need a_{s'} = 2
            continue
        # Jacobi outputs: (value at exponent N, reduced mod s') must be a nonzero square
        if all((lambda v: v % sp and S.jacobi(v, sp) == 1)(P[nm][1](N, sp)) for nm in jac):
            break
    Np = N * sp
    print(f"s  = {s}  (= 1 + 3*{y}^2, a_s = 2, found after {tries_s} tries)")
    print(f"t  = {t}  (= 2 mod 3, supersingular)")
    print(f"s' = 1 + 3*(k*L)^2, k = {k}: {sp.bit_length()} bits, found after {tries} candidates")
    print(f"N  = s*t = {N}  ({N.bit_length()} bits, Omega=2);  N' = s*s'*t  ({Np.bit_length()} bits, Omega=3)")
    oN, oNp = ec_outputs(N, P), ec_outputs(Np, P)
    agree = 0
    w = max(len(x) for x in oN)
    for nm in oN:
        flag = "==" if oN[nm] == oNp[nm] else "!!"
        agree += oN[nm] == oNp[nm]
        print(f"  {nm:<{w}}  N:{oN[nm]:>3}   N':{oNp[nm]:>3}   {flag}")
    print(f"agreement: {agree}/{len(oN)} outputs identical")
    # mechanism: the point [e(N')]Q equals [e(N)]Q mod s and t, and [e(s t)]Q mod s'
    bad = []
    for nm, e in (("N+1", lambda n: n + 1), ("N^2-1", lambda n: n * n - 1), ("N", lambda n: n)):
        for ell, ref in ((s, N), (t, N), (sp, N)):
            X1, Z1 = xmul(e(Np), ell)
            X2, Z2 = xmul(e(ref), ell)
            if (X1 * Z2 - X2 * Z1) % ell or (Z1 % ell == 0) != (Z2 % ell == 0):
                bad.append((nm, ell))
    print("mechanism  x([e(N')]Q) == x([e(N)]Q) mod s, t, s':", "OK" if not bad else f"FAILED {bad}")
    print("   (mod s' this uses #E(F_s') = s'-1, so [s' m]Q = [m]Q there; the EC analogue of x^{s'} = x)\n")


def selftest_ec():
    """x-only ladder vs affine arithmetic modulo a few primes."""
    for p in (10007, 1000003, 998244353):
        def add(P1, P2):
            if P1 is None:
                return P2
            if P2 is None:
                return P1
            (x1, y1), (x2, y2) = P1, P2
            if x1 == x2 and (y1 + y2) % p == 0:
                return None
            lam = (3 * x1 * x1 * pow(2 * y1, -1, p) if P1 == P2 else (y2 - y1) * pow(x2 - x1, -1, p)) % p
            x3 = (lam * lam - x1 - x2) % p
            return (x3, (lam * (x1 - x3) - y1) % p)
        Q = (QX % p, 1)
        R = None
        for k in range(1, 60):
            R = add(R, Q)
            X, Z = xmul(k, p)
            if R is None:
                assert Z % p == 0, (p, k)
            else:
                assert Z % p and X * pow(Z, -1, p) % p == R[0], (p, k)
    return True


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "C"]
    if "C" in which:
        selftest_ec()
    if "A" in which:
        part_a()
    if "B" in which:
        part_b()
    if "C" in which:
        part_c()
