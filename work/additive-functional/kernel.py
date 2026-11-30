"""
C. Finite-state (k-regular) placement of omega, Omega.
A sequence a(n) is k-REGULAR iff the Q-vector space spanned by its k-kernel
  K = { n -> a(k^e n + r) : e>=0, 0<=r<k^e }
is finite-dimensional (Allouche-Shallit). We estimate dim by exact rank (mod a
large prime) of the matrix whose rows are kernel subsequences sampled on n=0..M-1,
as we add kernel levels e=0,1,2,...  For a k-regular sequence the rank STABILIZES;
if it keeps climbing, the sequence is not k-regular.
Control: binary digit sum s_2(n) is 2-regular with kernel dim 2.
"""
import numpy as np
from sympy import factorint

def omega(n):  return 0 if n<2 else len(factorint(n))
def Omega(n):  return 0 if n<2 else sum(factorint(n).values())
def s2(n):     return bin(n).count("1")

P = (1<<61) - 1  # large prime for exact rank over F_P

def kernel_rank_curve(a, k=2, M=96, Emax=6):
    N = k**Emax * (M-1) + (k**Emax - 1) + 1
    vals = [a(n) for n in range(N+1)]
    rows, curve = [], []
    for e in range(Emax+1):
        for r in range(k**e):
            rows.append([vals[k**e * n + r] % P for n in range(M)])
        mat = np.array(rows, dtype=object)
        # exact rank over F_P via fraction-free Gaussian elimination
        curve.append((e, len(rows), rank_modp(mat, P)))
    return curve

def rank_modp(mat, p):
    A = [[int(x) % p for x in row] for row in mat.tolist()]
    rows, cols = len(A), len(A[0]); rank = 0; pivot_col = 0
    for c in range(cols):
        piv = None
        for r in range(rank, rows):
            if A[r][c] % p != 0: piv = r; break
        if piv is None: continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][c], p-2, p)
        A[rank] = [(x*inv) % p for x in A[rank]]
        for r in range(rows):
            if r != rank and A[r][c] % p != 0:
                f = A[r][c]
                A[r] = [(A[r][i] - f*A[rank][i]) % p for i in range(cols)]
        rank += 1
        if rank == rows: break
    return rank

for name, a in [("s_2 (CONTROL, 2-regular)", s2), ("omega", omega), ("Omega", Omega)]:
    print(f"=== k-kernel rank growth (k=2): {name} ===")
    print("   e  #kernel_rows  rank(spanned subspace)")
    for e, nrows, rk in kernel_rank_curve(a):
        print(f"  {e:2d}   {nrows:4d}        {rk}")
    print()
