"""fixed_shape_pairs.py -- explicit (semiprime, 3-almost-prime) pairs that every
fixed-shape test answers identically.  Companion to semiprime-identity.md, Thm 1.

A *fixed-shape test* is any Boolean combination of
  * zero tests  [ Pi(N) == 0  in  A/NA ]
  * Jacobi symbols ( Pi_Z(N) / N )
  * congruence selectors  N mod M0
where A is a FIXED commutative ring of finite rank over Z (here Z, Z[X]/(X^r-1),
Z[X]/(X^2-PX+Q), Z[X]/(X^3-X-1), integer matrices) and Pi is a FIXED expression
in which N enters only as an exponent (g^{P(N)}, P a fixed polynomial).  Every
classical probable-prime test with fixed parameters is of this form.

Construction (proof of Thm 1 in the .md):
  t  : any large prime (generic)
  s  : large prime that splits completely in every algebra used (s = 1 mod the
       relevant conductors) -- then x^s = x in A/sA, so Pi(s*t) = Pi(t) mod s
  s' : prime with s' = 1 mod lcm(s-1, P_t, conductors, 2-power) and splitting
       completely; P_t = lcm(t^k - 1, k<=6) is a common period of every program
       mod t.  Then
         Pi(N') = Pi(N) mod s   and mod t        (periodicity, N' = N mod period)
         Pi(N') = Pi(N) mod s'                   (Fermat in a split algebra)
       so every zero-test bit and every Jacobi symbol agrees, provided the
       Legendre symbol of Pi_Z(N) mod s' is +1 (selected by trial; the theorem
       only needs existence, which Chebotarev/Dirichlet give).
N = s*t is a semiprime, N' = s*s'*t is a 3-almost-prime.

Run:  python3 fixed_shape_pairs.py [bits=32] [seed=1]
"""
import sys
import random
from math import gcd
import silib as S

# ------------------------------------------------------------------ algebras
H5 = S.cyc(5)
H3 = S.cyc(3)
H7 = S.cyc(7)
PERRIN = [-1, -1, 0, 1]                 # X^3 - X - 1   (disc -23)
LUCAS = [(1, -1), (3, 1), (1, 2)]       # X^2 - P X + Q, discs 5, 5, -7
MAT = [[1, 2], [3, 4]]                  # char poly x^2 - 5x - 2, disc 33


def matmul(A, B, n):
    return [[(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % n, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % n],
            [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % n, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % n]]


def matpow(A, e, n):
    R = [[1 % n, 0], [0, 1 % n]]
    B = [[x % n for x in row] for row in A]
    while e:
        if e & 1:
            R = matmul(R, B, n)
        e >>= 1
        if e:
            B = matmul(B, B, n)
    return R


def perrin_trace(c, n):
    # trace form on Z[X]/(X^3-X-1): tr(1)=3, tr(X)=0, tr(X^2)=2
    return (3 * c[0] + 2 * c[2]) % n


# ------------------------------------------------------------------ programs
# Each program: name -> function(N, mod) returning an element (list or int)
# computed modulo `mod`, with N used only as an exponent parameter, together
# with a 'kind': 'zero' (output bit = value == 0 mod N) or 'jac' (output =
# Jacobi symbol of the integer value mod N).  Selectors (a/N), eps=(D/N) are
# congruence functions of N; they are evaluated on N itself (N' = N mod M0).

def programs():
    P = {}
    for a in (2, 3, 5, 7):
        P[f"fermat[{a}]"] = ("zero", lambda N, m, a=a: (pow(a, N, m) - a) % m)
    for a in (2, 3, 5):
        P[f"euler[{a}]"] = ("zero", lambda N, m, a=a: (pow(a, (N - 1) // 2, m) - S.jacobi(a, N)) % m)
    # strong test (Miller-Rabin) for N = 3 mod 4 is a^{(N-1)/2} = +-1
    for a in (2, 3, 5):
        P[f"mr[{a}]+"] = ("zero", lambda N, m, a=a: (pow(a, (N - 1) // 2, m) - 1) % m)
        P[f"mr[{a}]-"] = ("zero", lambda N, m, a=a: (pow(a, (N - 1) // 2, m) + 1) % m)
    for (p, q) in LUCAS:
        h = [q, -p, 1]
        D = p * p - 4 * q

        def frob(N, m, h=h, p=p, D=D):
            e = S.jacobi(D % N, N)
            xN = S.powmod([0, 1], N, h, m)
            target = [0, 1] if e == 1 else [p, -1]
            return S.sub(xN, S.elem(target, h, m), m)
        P[f"frobenius[{p},{q}]"] = ("zero", frob)
    P["perrin"] = ("zero", lambda N, m: perrin_trace(S.powmod([0, 1], N, PERRIN, m), m))
    for r, H in ((3, H3), (5, H5), (7, H7)):
        for a in (1, 2, 3, -1):
            def aks(N, m, a=a, H=H, r=r):
                lhs = S.powmod([a, 1], N, H, m)
                rhs = S.powmod([0, 1], N, H, m)
                rhs = S.add(rhs, S.elem([a], H, m), m)
                return S.sub(lhs, rhs, m)
            P[f"aks[r={r},a={a}]"] = ("zero", aks)
    g = [1, 2, 3, 0, 0]

    def adams(N, m):
        lhs = S.powmod(g, N, H5, m)
        psi = [0] * 5
        for i, c in enumerate(g):
            psi[(i * N) % 5] += c
        return S.sub(lhs, S.elem(psi, H5, m), m)
    P["adams[Z[C5],1+2X+3X^2]"] = ("zero", adams)
    P["dold-trace[M2]"] = ("zero", lambda N, m: (sum(matpow(MAT, N, m)[i][i] for i in range(2)) - 5) % m)
    # ---- XOR aggregates: Jacobi symbols of computed quantities
    P["J(2^N+1)"] = ("jac", lambda N, m: (pow(2, N, m) + 1) % m)
    P["J(3^((N+1)/2)+2)"] = ("jac", lambda N, m: (pow(3, (N + 1) // 2, m) + 2) % m)
    P["J(5^N-2)"] = ("jac", lambda N, m: (pow(5, N, m) - 2) % m)
    P["J(LucasV_N+1)"] = ("jac", lambda N, m: (sum(matpow([[1, 1], [1, 0]], N, m)[i][i] for i in range(2)) + 1) % m)
    P["J(Perrin(N)+1)"] = ("jac", lambda N, m: (perrin_trace(S.powmod([0, 1], N, PERRIN, m), m) + 1) % m)
    P["J(coef0 (X+1)^N mod X^5-1 +1)"] = ("jac", lambda N, m: (S.powmod([1, 1], N, H5, m)[0] + 1) % m)
    return P


SELECTOR_MODS = 8 * 3 * 5 * 7 * 11 * 23   # covers (a/N), eps=(D/N), N mod 4
SPLIT_QUAD = (5, -7, 33, -23)


def splits_completely(p):
    """p splits completely in every algebra above (needed for s and s')."""
    if (p - 1) % (8 * 3 * 5 * 7 * 11 * 23) != 0:
        return False
    if any(S.jacobi(D % p, p) != 1 for D in SPLIT_QUAD):
        return False
    # Perrin cubic: X^p == X mod (p, X^3-X-1)  <=>  three roots in F_p
    return S.powmod([0, 1], p, PERRIN, p) == S.elem([0, 1], PERRIN, p)


def outputs(N, P):
    out = {}
    for name, (kind, f) in P.items():
        v = f(N, N)
        if kind == "zero":
            out[name] = int(S.is_zero(v if isinstance(v, list) else [v], N))
        else:
            out[name] = S.jacobi(v, N)
    return out


def build_pair(bits, rng, extra_factors=()):
    P = programs()
    # t: generic prime, t = 3 mod 4 so that N = 3 mod 4 (keeps Miller-Rabin = Euler form)
    t = S.random_prime(bits, cond=lambda x: x % 4 == 3, rng=rng)
    # s: splits completely everywhere; found by stepping through s = 1 mod SELECTOR_MODS
    while True:
        s = S.random_prime(bits, cond=lambda x: x % SELECTOR_MODS == 1 and splits_completely(x), rng=rng)
        if s != t:
            break
    base = [s, t] + list(extra_factors)
    N = 1
    for x in base:
        N *= x
    # common period of every program modulo each of the original primes
    L = SELECTOR_MODS * 16
    for x in base:
        if x == s:
            L = S.lcm(L, x - 1)          # split completely: orders | s-1
        else:
            for k in range(1, 7):        # residue degrees <= 6 for all algebras used
                L = S.lcm(L, x ** k - 1)
    # s' = 1 + k L, prime, split completely, Jacobi parts agree
    jac_names = [nm for nm, (kd, _) in P.items() if kd == "jac"]
    tries = 0
    k = rng.randrange(1, 1 << 16)
    while True:
        k += 1
        sp = 1 + k * L
        tries += 1
        if not S.is_probable_prime(sp, rounds=4):
            continue
        if not splits_completely(sp):
            continue
        ok = True
        for nm in jac_names:
            v = P[nm][1](N, sp)          # = Pi_Z(N) mod s'  (= Pi_Z(N') mod s' by Fermat)
            if v % sp == 0 or S.jacobi(v, sp) != 1:
                ok = False
                break
        if ok:
            break
    Np = N * sp
    return P, s, t, sp, N, Np, tries


def check_mechanism(P, N, Np, primes):
    """Pi(N') == Pi(N) modulo each prime factor (periodicity / Fermat)."""
    bad = []
    for name, (_, f) in P.items():
        for ell in primes:
            a, b = f(Np, ell), f(N, ell)
            a = a if isinstance(a, list) else [a]
            b = b if isinstance(b, list) else [b]
            if [x % ell for x in a] != [x % ell for x in b]:
                bad.append((name, ell))
    return bad


def main():
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = random.Random(seed)
    print(f"== Thm 1 demo: fixed-shape tests cannot separate Omega=2 from Omega=3 (bits={bits}, seed={seed})")
    P, s, t, sp, N, Np, tries = build_pair(bits, rng)
    print(f"s  = {s}\nt  = {t}\ns' = {sp}  ({sp.bit_length()} bits, found after {tries} candidates)")
    print(f"N  = s*t       = {N}   ({N.bit_length()} bits, Omega=2)")
    print(f"N' = s*s'*t    ({Np.bit_length()} bits, Omega=3)")
    oN, oNp = outputs(N, P), outputs(Np, P)
    width = max(len(k) for k in P)
    agree = 0
    for name in P:
        flag = "==" if oN[name] == oNp[name] else "!!"
        agree += oN[name] == oNp[name]
        print(f"  {name:<{width}}  N:{oN[name]:>3}   N':{oNp[name]:>3}   {flag}")
    print(f"agreement: {agree}/{len(P)} outputs identical")
    bad = check_mechanism(P, N, Np, [s, t, sp])
    print("mechanism  Pi(N') == Pi(N) mod s, t, s' for every program:", "OK" if not bad else f"FAILED {bad[:5]}")
    # also: k=3 vs k=4
    print("\n-- same construction one level up: Omega=3 vs Omega=4")
    rng2 = random.Random(seed + 1000)
    u = S.random_prime(bits, cond=lambda x: x % 4 == 1, rng=rng2)
    P, s, t, sp, N3, N4, tries = build_pair(bits, rng2, extra_factors=(u,))
    o3, o4 = outputs(N3, P), outputs(N4, P)
    agree = sum(o3[k] == o4[k] for k in P)
    print(f"N3 = s*t*u ({N3.bit_length()} bits), N4 = s*s'*t*u ({N4.bit_length()} bits): {agree}/{len(P)} outputs identical")
    bad = check_mechanism(P, N3, N4, [s, t, u, sp])
    print("mechanism:", "OK" if not bad else f"FAILED {bad[:5]}")


if __name__ == "__main__":
    main()
