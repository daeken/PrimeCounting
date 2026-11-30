"""Do poly(log N)-computable AKS/Frobenius invariants separate omega=2 / 3 / 4 on the hard core?
Classes: N in [2^46, 2^46.5) as a product of k primes of equal bit-length (k=2,3,4).
The common window matters: without it, size-of-N differences leak into bit-level features."""
import random, json, sys
from math import gcd
from sympy import randprime, jacobi_symbol
from ringlib import *
random.seed(1)
RS = (5, 7, 8, 9)
def sample(k, bits=48):
    b = bits // k
    while True:
        ps = [randprime(2**(b-1), 2**b) for _ in range(k)]
        if len(set(ps)) == k and all(p > 9 for p in ps):
            N = 1
            for p in ps: N *= p
            if 2**46 <= N < int(2**46.5): return N   # same N-window for every class
def feats(N):
    F = {}
    u = pow(2, N - 1, N)
    F["2^(N-1)/N"] = u / N
    F["jac(2^(N-1)-1)"] = jacobi_symbol((u - 1) % N, N)
    exits = 0
    for r in RS:
        F[f"orbits r={r}"] = int(orbits_count(N, r))
        for a in (1, 2):
            h = aks_defect([a, 1] + [0]*(r-2), N, r)
            g = 0
            for c in h: g = gcd(g, c)
            g = gcd(g, N)
            if 1 < g < N: exits += 1
            t = f"r={r},a={a}"
            F["mean coeff/N " + t] = sum(h) / (N * r)
            F["c0/N " + t] = h[0] / N
            F["sum jacobi " + t] = sum(int(jacobi_symbol(c, N)) for c in h)
            F["#zero coeffs " + t] = sum(c == 0 for c in h)
            F["popcount(c1*2^32/N) " + t] = bin((h[1] << 32) // N).count("1")
            F["sum coeffs mod N /N " + t] = (sum(h) % N) / N
    F["side exits"] = exits
    return F
def auc(xs, ys):
    # P(x<y)+0.5P(x=y)
    allv = sorted([(v, 0) for v in xs] + [(v, 1) for v in ys])
    # rank-sum with ties
    i = 0; rs = 0.0; n = len(allv)
    while i < n:
        j = i
        while j < n and allv[j][0] == allv[i][0]: j += 1
        avg = (i + j + 1) / 2
        rs += avg * sum(1 for t in range(i, j) if allv[t][1] == 1)
        i = j
    ny, nx = len(ys), len(xs)
    return (rs - ny * (ny + 1) / 2) / (nx * ny)
M = int(sys.argv[1])
data = {k: [feats(sample(k)) for _ in range(M)] for k in (2, 3, 4)}
names = list(data[2][0])
out = []
for nm in names:
    a23 = auc([d[nm] for d in data[2]], [d[nm] for d in data[3]])
    a24 = auc([d[nm] for d in data[2]], [d[nm] for d in data[4]])
    out.append((nm, round(a23, 3), round(a24, 3)))
out.sort(key=lambda t: -abs(t[1] - .5))
print("samples/class", M, " AUC noise sd ~", round((1/(6*M))**.5 * 1.0, 3))
for t in out[:12]: print(t)
print("...  max |AUC-.5| over", len(out), "features:", max(abs(t[1]-.5) for t in out), max(abs(t[2]-.5) for t in out))
print("side-exit totals per class:", {k: sum(d["side exits"] for d in data[k]) for k in data})
json.dump(out, open(sys.argv[2], "w"))
