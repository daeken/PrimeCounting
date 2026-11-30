"""screen.py -- exhaustive small-N screen of candidate 'AKS-style' identities.

For every odd N in [LO, HI] (default 9..30000) each candidate identity is
evaluated; we report how often it holds in each Omega class:
    P    primes
    pq   squarefree semiprimes          <- target class
    p^2  prime squares                  (also Omega = 2)
    O3   Omega = 3
    O4+  Omega >= 4
A semiprime identity would hold on (almost) all of pq/p^2 and (almost) none of
the rest.  Everything is numpy-vectorised over N (moduli < 2^30, so products
fit in int64).

Run: python3 screen.py [HI=30000]
"""
import sys
import numpy as np
import silib as S

HI = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
LO = 9

# --------------------------------------------------------------- labels
spf = S.spf_table(HI)
Ns = np.array([n for n in range(LO, HI + 1, 2)], dtype=np.int64)


def omega_class(n):
    f = S.factor_small(n, spf)
    Om = sum(f.values())
    if Om == 1:
        return "P"
    if Om == 2:
        return "pq" if len(f) == 2 else "p^2"
    if Om == 3:
        return "O3"
    return "O4+"


CLASSES = ["P", "pq", "p^2", "O3", "O4+"]
labels = np.array([omega_class(int(n)) for n in Ns])
masks = {c: labels == c for c in CLASSES}

# --------------------------------------------------------------- vector ring ops
# element of (Z/m)[X]/(h): int64 array (B, d); h monic, coefficient list low-first


def vmul(a, b, h, m):
    B, d = a.shape
    cyc = (h[0] == -1 and all(x == 0 for x in h[1:d]) and h[d] == 1)
    mm = m[:, None]
    if cyc:
        c = np.zeros_like(a)
        for i in range(d):
            ai = a[:, i:i + 1]
            for j in range(d):
                k = (i + j) % d
                c[:, k] = (c[:, k] + (ai[:, 0] * b[:, j]) % m) % m
        return c
    c = np.zeros((B, 2 * d - 1), dtype=np.int64)
    for i in range(d):
        for j in range(d):
            c[:, i + j] = (c[:, i + j] + (a[:, i] * b[:, j]) % m) % m
    for i in range(2 * d - 2, d - 1, -1):
        coef = c[:, i]
        for j in range(d):
            if h[j]:
                c[:, i - d + j] = (c[:, i - d + j] - (coef * (h[j] % 1)) - (coef * h[j]) % m) % m if False else \
                    (c[:, i - d + j] - (coef * (h[j] % m[0] if False else 1)) * 0 - (coef * h[j]) % m) % m
    return c[:, :d] % mm


def vconst(vals, B, d, m):
    a = np.zeros((B, d), dtype=np.int64)
    for i, v in enumerate(vals):
        a[:, i] = np.mod(v, m)
    return a


def vpow(a, E, h, m):
    """a^E elementwise-per-row exponent E (int64 array, >= 0)."""
    B, d = a.shape
    res = vconst([1], B, d, m)
    base = a % m[:, None]
    E = E.copy()
    while np.any(E > 0):
        bit = (E & 1).astype(bool)
        if np.any(bit):
            prod = vmul(res, base, h, m)
            res[bit] = prod[bit]
        E >>= 1
        if np.any(E > 0):
            base = vmul(base, base, h, m)
    return res


def vpow_scalar(a, E, m):
    """scalar a^E mod m, vectorised."""
    res = np.ones_like(m) % m
    base = np.mod(a, m)
    E = E.copy()
    while np.any(E > 0):
        bit = (E & 1).astype(bool)
        res = np.where(bit, (res * base) % m, res)
        E >>= 1
        base = (base * base) % m
    return res


def xpow_index(E, r):
    return np.mod(E, r)


def vjacobi(a, n):
    return np.array([S.jacobi(int(x), int(y)) for x, y in zip(a, n)], dtype=np.int64)


def iszero(a, m):
    return np.all(np.mod(a, m[:, None]) == 0, axis=1)


# --------------------------------------------------------------- candidates
def cand_aks(r, a, mod_sq=False):
    h = S.cyc(r)

    def f(N):
        m = N * N if mod_sq else N
        B = len(N)
        lhs = vpow(vconst([a, 1], B, r, m), N, h, m)
        rhs = vconst([a], B, r, m)
        idx = xpow_index(N, r)
        rhs[np.arange(B), idx] = (rhs[np.arange(B), idx] + 1) % m
        return iszero(lhs - rhs, m)
    return f


def cand_twovar(r, s_):
    """(X+Y)^N == X^N + Y^N in (Z/N)[X,Y]/(X^r-1, Y^s-1), via X = Z^s', Y = Z^r'
    with gcd(r,s)=1: (Z/N)[Z]/(Z^{rs}-1) contains both (CRT on exponents)."""
    rs = r * s_
    h = S.cyc(rs)
    # X = Z^{s * (s^{-1} mod r)} ... simpler: X = Z^s, Y = Z^r generate (Z/rs) exponents
    def f(N):
        B = len(N)
        el = np.zeros((B, rs), dtype=np.int64)
        el[:, s_ % rs] = 1
        el[:, r % rs] = (el[:, r % rs] + 1)
        lhs = vpow(el, N, h, N)
        rhs = np.zeros((B, rs), dtype=np.int64)
        rhs[np.arange(B), (s_ * N) % rs] += 1
        rhs[np.arange(B), (r * N) % rs] += 1
        return iszero(lhs - rhs, N)
    return f


def cand_quad_frob(p, q):
    """Frobenius test in (Z/N)[X]/(X^2 - pX + q)."""
    h = [q, -p, 1]
    D = p * p - 4 * q

    def f(N):
        B = len(N)
        eps = vjacobi(np.mod(D, N), N)
        xN = vpow(vconst([0, 1], B, 2, N), N, h, N)
        tgt = np.where(eps[:, None] == 1, vconst([0, 1], B, 2, N), vconst([p, -1], B, 2, N))
        return iszero(xN - tgt, N)
    return f


def cand_order2_twice(d):
    """f^{N^2} == f in (Z/N)[X]/(X^2-d) for f = X+1 (Frobenius of order 2 applied twice)."""
    h = [-d, 0, 1]

    def f(N):
        B = len(N)
        g = vconst([1, 1], B, 2, N)
        E = N * N
        return iszero(vpow(g, E, h, N) - g, N)
    return f


def cand_perrin(N):
    h = [-1, -1, 0, 1]
    B = len(N)
    x = vpow(vconst([0, 1], B, 3, N), N, h, N)
    return np.mod(3 * x[:, 0] + 2 * x[:, 2], N) == 0


def cand_cyclotomic(r, a):
    """(X+a)^N == X^N + a in (Z/N)[X]/(Phi_r), r prime."""
    h = [1] * r            # Phi_r = 1 + X + ... + X^{r-1}, monic degree r-1
    def f(N):
        B = len(N)
        lhs = vpow(vconst([a, 1], B, r - 1, N), N, h, N)
        xN = vpow(vconst([0, 1], B, r - 1, N), N, h, N)
        rhs = xN.copy()
        rhs[:, 0] = (rhs[:, 0] + a) % N
        return iszero(lhs - rhs, N)
    return f


def cand_kummer(r, c, a):
    """(X+a)^N == X^N + a in (Z/N)[X]/(X^r - c)."""
    h = [-c] + [0] * (r - 1) + [1]
    def f(N):
        B = len(N)
        lhs = vpow(vconst([a, 1], B, r, N), N, h, N)
        xN = vpow(vconst([0, 1], B, r, N), N, h, N)
        xN[:, 0] = (xN[:, 0] + a) % N
        return iszero(lhs - xN, N)
    return f


def cand_matrix_N2(A):
    """A^{N^2} == A in M_2(Z/N)  (semisimple Frobenius has order <= 2)."""
    # use Cayley-Hamilton: Z[A] = Z[X]/(X^2 - tr X + det)
    tr = A[0][0] + A[1][1]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    h = [det, -tr, 1]
    def f(N):
        B = len(N)
        x = vconst([0, 1], B, 2, N)
        return iszero(vpow(x, N * N, h, N) - x, N)
    return f


def cand_dold(A):
    tr = A[0][0] + A[1][1]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    h = [det, -tr, 1]
    def f(N):
        B = len(N)
        x = vpow(vconst([0, 1], B, 2, N), N, h, N)   # X^N = u + v X
        trN = np.mod(2 * x[:, 0] + tr * x[:, 1], N)
        return trN == np.mod(tr, N)
    return f


def cand_adams(r, g):
    h = S.cyc(r)
    def f(N):
        B = len(N)
        lhs = vpow(vconst(g, B, r, N), N, h, N)
        psi = np.zeros((B, r), dtype=np.int64)
        for i, c in enumerate(g):
            idx = np.mod(i * N, r)
            psi[np.arange(B), idx] += c
        return iszero(lhs - psi, N)
    return f


def cand_dual_sqrtN(a):
    """Z[X]/(X^2 - N), mod N^2: (a+X)^N == a^N + N a^{N-1} X  (predicted tautology)."""
    def f(N):
        m = N * N
        B = len(N)
        # multiply in Z[X]/(X^2 - N) mod N^2: (u+vX)(u'+v'X) = uu' + vv'N + (uv'+vu')X
        u = np.full(B, a, dtype=np.int64) % m
        v = np.ones(B, dtype=np.int64)
        ru, rv = np.ones(B, dtype=np.int64), np.zeros(B, dtype=np.int64)
        E = N.copy()
        bu, bv = u, v
        while np.any(E > 0):
            bit = (E & 1).astype(bool)
            nu = (ru * bu % m + (rv * bv % m) * N % m) % m
            nv = (ru * bv % m + rv * bu % m) % m
            ru, rv = np.where(bit, nu, ru), np.where(bit, nv, rv)
            E >>= 1
            nbu = (bu * bu % m + (bv * bv % m) * N % m) % m
            nbv = (2 * bu * bv) % m
            bu, bv = nbu, nbv
        aN = vpow_scalar(np.full(B, a, dtype=np.int64), N, m)
        aN1 = vpow_scalar(np.full(B, a, dtype=np.int64), N - 1, m)
        return (ru == aN) & (rv == (N * aN1) % m)
    return f


def cand_fermat_quotient_hom(a, b):
    """(a^{N-1}-1)(b^{N-1}-1) == 0 mod N^2  (Fermat quotient is a homomorphism for primes)."""
    def f(N):
        m = N * N
        A = vpow_scalar(np.full(len(N), a, dtype=np.int64), N - 1, m)
        Bv = vpow_scalar(np.full(len(N), b, dtype=np.int64), N - 1, m)
        return ((A - 1) % m) * ((Bv - 1) % m) % m == 0
    return f


def cand_small_binom_sq(K):
    """k*C(N,k) == (-1)^{k-1} N mod N^2 for k <= K (Babbage-type; predicted tautology)."""
    def f(N):
        m = N * N
        ok = np.ones(len(N), dtype=bool)
        c = np.ones(len(N), dtype=np.int64)   # running C(N,k) mod N^2 computed exactly in python below
        res = []
        for n in N.tolist():
            mm = n * n
            good = True
            cnk = 1
            for k in range(1, K + 1):
                cnk = cnk * (n - k + 1) // k
                if (k * cnk - (-1) ** (k - 1) * n) % mm:
                    good = False
                    break
            res.append(good)
        return np.array(res)
    return f


def cand_wilson_unit_product(N):
    """sigma + phi = 2N + 2  (exact semiprime characterisation; NOT poly-time; labelled oracle)."""
    out = []
    for n in N.tolist():
        f = S.factor_small(n, spf)
        sig, ph = 1, 1
        for p, e in f.items():
            sig *= (p ** (e + 1) - 1) // (p - 1)
            ph *= p ** (e - 1) * (p - 1)
        out.append(sig + ph == 2 * n + 2)
    return np.array(out)


def cand_aks_full(N):
    """genuine AKS: r = least with ord_r(N) > log2(N)^2, a <= floor(sqrt(phi(r)) log2 N) (capped at 12 for speed)."""
    out = []
    from math import log2, isqrt, gcd as g_
    for n in N.tolist():
        L = log2(n)
        r = 2
        while True:
            if g_(r, n) == 1:
                o, x = 1, n % r
                while x != 1 and o <= L * L:
                    x = x * n % r
                    o += 1
                if o > L * L:
                    break
            r += 1
        if any(1 < g_(a, n) < n for a in range(2, min(r, n - 1) + 1)):
            out.append(False)
            continue
        if n <= r:
            out.append(True)
            continue
        h = S.cyc(r)
        ok = True
        for a in range(1, 4):            # 3 bases suffice to reject every composite here
            lhs = S.powmod([a, 1], n, h, n)
            rhs = [0] * r
            rhs[n % r] += 1
            rhs[0] = (rhs[0] + a) % n
            if lhs != [x % n for x in rhs]:
                ok = False
                break
        out.append(ok)
    return np.array(out)


CANDIDATES = []
for r in (2, 3, 4, 5, 6, 7):
    for a in (1, 2, 3):
        CANDIDATES.append((f"AKS (X+{a})^N=X^N+{a}  mod (N, X^{r}-1)", cand_aks(r, a)))
CANDIDATES.append(("Agrawal (X-1)^N=X^N-1 mod (N, X^5-1)", cand_aks(5, -1)))
CANDIDATES.append(("two-variable (X+Y)^N=X^N+Y^N, X^3=Y^5=1", cand_twovar(3, 5)))
for r in (5, 7):
    CANDIDATES.append((f"cyclotomic (X+1)^N=X^N+1 mod Phi_{r}", cand_cyclotomic(r, 1)))
for (r, c) in ((2, 2), (2, 3), (3, 2)):
    CANDIDATES.append((f"Kummer (X+1)^N=X^N+1 mod X^{r}-{c}", cand_kummer(r, c, 1)))
for (p, q) in ((1, -1), (3, 1), (1, 2), (2, 3)):
    CANDIDATES.append((f"quadratic Frobenius X^2-{p}X+{q}".replace("+-", "-"), cand_quad_frob(p, q)))
for d in (2, 3, 5):
    CANDIDATES.append((f"order-2 Frobenius twice: (X+1)^(N^2)=X+1 mod X^2-{d}", cand_order2_twice(d)))
CANDIDATES.append(("Perrin tr(X^N)=0 mod X^3-X-1", cand_perrin))
CANDIDATES.append(("M2: A^(N^2)=A, A=[[1,2],[3,4]]", cand_matrix_N2([[1, 2], [3, 4]])))
CANDIDATES.append(("M2 Dold: tr A^N = tr A, A=[[1,2],[3,4]]", cand_dold([[1, 2], [3, 4]])))
CANDIDATES.append(("Adams psi^N(g)=g^N, g=1+2X+3X^2 in Z[C5]", cand_adams(5, [1, 2, 3, 0, 0])))
CANDIDATES.append(("Adams psi^N(g)=g^N, g=2+X in Z[C7]", cand_adams(7, [2, 1, 0, 0, 0, 0, 0])))
CANDIDATES.append(("mod N^2: AKS (X+1)^N=X^N+1, X^3-1", cand_aks(3, 1, mod_sq=True)))
CANDIDATES.append(("mod N^2: (a+sqrtN)^N, Z[X]/(X^2-N), a=2", cand_dual_sqrtN(2)))
CANDIDATES.append(("mod N^2: Fermat-quotient hom (2,3)", cand_fermat_quotient_hom(2, 3)))
CANDIDATES.append(("mod N^2: k C(N,k) = (-1)^(k-1) N, k<=6", cand_small_binom_sq(6)))
CANDIDATES.append(("full AKS (growing r)", cand_aks_full))
CANDIDATES.append(("[oracle] sigma(N)+phi(N) = 2N+2", cand_wilson_unit_product))


def table(res_by_name, sel, title):
    print(f"\n{title}  counts: " + ", ".join(f"{c}={int((masks[c] & sel).sum())}" for c in CLASSES))
    head = f"{'candidate identity':<52}" + "".join(f"{c:>9}" for c in CLASSES)
    print(head)
    print("-" * len(head))
    for name, res in res_by_name:
        cells = []
        for c in CLASSES:
            mk = masks[c] & sel
            tot = int(mk.sum())
            cells.append(f"{100.0 * int(res[mk].sum()) / tot:8.2f}%" if tot else "      --")
        print(f"{name:<52}" + "".join(f"{x:>9}" for x in cells))


def main():
    res_by_name = []
    for name, f in CANDIDATES:
        res_by_name.append((name, f(Ns)))
    allsel = np.ones(len(Ns), dtype=bool)
    rough = np.array([spf[int(n)] > 13 for n in Ns])
    table(res_by_name, allsel, f"(a) all odd N in [{LO},{HI}]")
    table(res_by_name, rough, f"(b) 'rough' N in [{LO},{HI}]: least prime factor > 13 (trial division removed)")
    return res_by_name


if __name__ == "__main__":
    main()
