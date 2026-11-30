"""
Rank/operator route for omega(N): is omega = 2-rank of (Z/N)* readable from a
poly(log N)-size matrix WITHOUT factoring?

Two experiments:
(1) hidden vs observable character-rank: the F_2 quadratic-character group of
    (Z/N)* is omega-dimensional (Legendre components a basis), but the only
    poly-computable element is the Jacobi symbol = the all-ones functional =>
    observable rank 1.
(2) battery of cheaply-constructible k x k matrices from N (no factoring);
    does any rank / eigenvalue-count track omega?
Factorization (sympy) is used ONLY to (a) build the hidden matrix for the demo
and (b) label omega. Never inside an 'observable' quantity.
"""
import math, numpy as np
from sympy import factorint, jacobi_symbol, primerange
from numpy.linalg import matrix_rank, eigvals

def omega(n): return len(factorint(n))

def f2_rank(M):  # rank over F_2 of 0/1 matrix
    M = (np.array(M) & 1).astype(np.int8).copy()
    r = 0; rows, cols = M.shape
    pr = 0
    for c in range(cols):
        piv = None
        for i in range(pr, rows):
            if M[i, c]: piv = i; break
        if piv is None: continue
        M[[pr, piv]] = M[[piv, pr]]
        for i in range(rows):
            if i != pr and M[i, c]: M[i] ^= M[pr]
        pr += 1; r += 1
        if pr == rows: break
    return r

print("=== (1) Hidden omega-dim character rank vs observable (Jacobi-only) rank ===")
rng = np.random.default_rng(0)
squarefree = [15, 105, 1155, 15015, 255255]  # omega = 2,3,4,5,6
for N in squarefree:
    primes = sorted(factorint(N).keys())
    w = len(primes)
    # sample a's coprime to N
    A = []
    while len(A) < 40:
        a = int(rng.integers(2, N))
        if math.gcd(a, N) == 1: A.append(a)
    # HIDDEN: bit b_i(a) = [ (a|p_i) == -1 ]  -> omega-wide matrix
    hidden = [[0 if jacobi_symbol(a, p) == 1 else 1 for p in primes] for a in A]
    # OBSERVABLE: only Jacobi(a|N) computable w/o factoring -> single column
    obs = [[0 if jacobi_symbol(a, N) == 1 else 1] for a in A]
    print(f"  N={N:<7} omega={w}  hidden char-rank(F2)={f2_rank(hidden):<2} "
          f"observable rank(F2)={f2_rank(obs):<2}  (Jacobi = sum of all {w} Legendre coords)")

print("\n=== (2) Do ranks of cheap poly(log N)-size matrices track omega? ===")
k = 24
cs = list(range(1, k+1))
def build(N):
    J = lambda t: (0 if math.gcd(t, N) != 1 else int(jacobi_symbol(t % N, N)))
    # A: Jacobi(c_i + c_j | N) as +-1 (0 if not coprime)
    A = np.array([[J(cs[i] + cs[j]) for j in range(k)] for i in range(k)], float)
    # B: Jacobi(c_i * c_j | N)  (expected rank 1)
    B = np.array([[J(cs[i] * cs[j]) for j in range(k)] for i in range(k)], float)
    # C: cos(2 pi c_i c_j / N)  (DFT-type Gram)
    C = np.array([[math.cos(2*math.pi*cs[i]*cs[j]/N) for j in range(k)] for i in range(k)], float)
    return A, B, C

rowsout = []
Ns = [n for n in range(1001, 1400) if n % 2 == 1]
for N in Ns:
    w = omega(N)
    A, B, C = build(N)
    rA = matrix_rank(A, tol=1e-9)
    rB = matrix_rank(B, tol=1e-9)
    # F_2 rank of sign pattern of A (map +1->0, -1->1, 0->0)
    Asign = ((A < 0).astype(int))
    rA2 = f2_rank(Asign)
    # number of distinct eigenvalue magnitudes of C (rounded)
    eigC = sorted(set(np.round(np.abs(eigvals(C)), 3)))
    rowsout.append((N, w, rA, rA2, rB, len(eigC)))

arr = np.array(rowsout, float)
w = arr[:,1]
for name, j in [("rank(A=Jacobi(ci+cj))",2), ("F2rank(sign A)",3),
                ("rank(B=Jacobi(ci*cj))",4), ("#distinct|eig(C)|",5)]:
    corr = np.corrcoef(w, arr[:,j])[0,1]
    print(f"  corr(omega, {name:<24}) = {corr:+.3f}   mean={arr[:,j].mean():.2f} range=[{arr[:,j].min():.0f},{arr[:,j].max():.0f}]")
print("  sample (N, omega, rankA, F2rankSignA, rankB, #eigC):")
for r in rowsout[:6]:
    print("    ", tuple(int(x) for x in r))
