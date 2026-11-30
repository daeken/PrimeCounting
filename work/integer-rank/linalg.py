"""Exact linear algebra for the integer/division-free rank probe.
- Faddeev-LeVerrier char-poly over Z/N (division-free: divides only by 1..r,
  which are units mod N when r < smallest prime of N).
- Char-poly / det / fraction-free rank over Z (integer lift), exact via Bareiss.
All pure stdlib bigints.
"""
from fractions import Fraction
import math

# ---------- modular ----------
def mat_mul_mod(A, B, N):
    r = len(A); c = len(B[0]); k = len(B)
    out = [[0] * c for _ in range(r)]
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(c):
                    oi[j] = (oi[j] + a * Bt[j]) % N
    return out

def faddeev_leverrier_mod(M, N):
    """Return char-poly coeffs [c_0,...,c_{r-1}, 1] of det(T I - M) over Z/N,
    computed DIVISION-FREE (only divisions by k=1..r, inverted mod N).
    Requires gcd(k, N)=1 for k<=r (true when smallest prime of N > r)."""
    r = len(M)
    I = [[1 if i == j else 0 for j in range(r)] for i in range(r)]
    Mk = [row[:] for row in I]   # M_0 = I
    coeffs = [0] * (r + 1)
    coeffs[r] = 1  # monic leading (T^r)
    for k in range(1, r + 1):
        AMk = mat_mul_mod(M, Mk, N)       # A * M_{k-1}
        tr = sum(AMk[i][i] for i in range(r)) % N
        inv_k = pow(k, -1, N)
        c = (-tr * inv_k) % N
        coeffs[r - k] = c
        # M_k = A*M_{k-1} + c I
        Mk = [[(AMk[i][j] + (c if i == j else 0)) % N for j in range(r)] for i in range(r)]
    return coeffs  # index i = coeff of T^i

def trailing_zero_count_mod(coeffs, N):
    """# of trailing (low-order) char-poly coeffs that are 0 mod N.
    Over a field this is the algebraic multiplicity of eigenvalue 0 = nullity."""
    z = 0
    for c in coeffs:
        if c % N == 0:
            z += 1
        else:
            break
    return z

# ---------- exact over Z (integer lift) ----------
def bareiss_det(M):
    """Exact integer determinant via Bareiss fraction-free elimination."""
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i; break
            if swap is None:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]

def frac_free_rank_Q(M):
    """Rank over Q via fraction-free Gaussian elimination (Bareiss-style)."""
    A = [[Fraction(x) for x in row] for row in M]
    rows = len(A); cols = len(A[0]) if rows else 0
    rank = 0
    pr = 0
    for c in range(cols):
        piv = None
        for i in range(pr, rows):
            if A[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        A[pr], A[piv] = A[piv], A[pr]
        for i in range(rows):
            if i != pr and A[i][c] != 0:
                f = A[i][c] / A[pr][c]
                for j in range(c, cols):
                    A[i][j] -= f * A[pr][j]
        pr += 1
        rank += 1
        if pr == rows:
            break
    return rank

def charpoly_Z(M):
    """Integer char-poly coeffs of det(T I - M) over Z via Faddeev-LeVerrier
    with exact Fraction divisions (result is integer). index i = coeff of T^i."""
    r = len(M)
    I = [[Fraction(1 if i == j else 0) for j in range(r)] for i in range(r)]
    A = [[Fraction(x) for x in row] for row in M]
    Mk = [row[:] for row in I]
    coeffs = [Fraction(0)] * (r + 1)
    coeffs[r] = Fraction(1)
    for k in range(1, r + 1):
        AMk = [[sum(A[i][t] * Mk[t][j] for t in range(r)) for j in range(r)] for i in range(r)]
        tr = sum(AMk[i][i] for i in range(r))
        c = -tr / k
        coeffs[r - k] = c
        Mk = [[AMk[i][j] + (c if i == j else 0) for j in range(r)] for i in range(r)]
    return [int(c) for c in coeffs]

def gauss_elim_sideexit(M, N):
    """Attempt Gaussian elimination over Z/N choosing pivots; return a proper
    factor of N if a zero-divisor pivot candidate is met, else None.
    This is Lenstra's 'pretend N is prime' side-exit = the factoring branch."""
    n = len(M)
    A = [[x % N for x in row] for row in M]
    for k in range(n):
        # find pivot in column k at/below row k
        piv_row = None
        for i in range(k, n):
            e = A[i][k] % N
            if e != 0:
                g = math.gcd(e, N)
                if 1 < g < N:
                    return g  # zero-divisor -> factor
                if g == 1:
                    piv_row = i
                    break
        if piv_row is None:
            continue
        A[k], A[piv_row] = A[piv_row], A[k]
        inv = pow(A[k][k] % N, -1, N)
        for i in range(n):
            if i != k and A[i][k] % N != 0:
                f = (A[i][k] * inv) % N
                for j in range(k, n):
                    A[i][j] = (A[i][j] - f * A[k][j]) % N
    return None
