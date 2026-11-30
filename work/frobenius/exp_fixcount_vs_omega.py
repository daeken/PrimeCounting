"""How well does log #Fix(f -> f^N) (exact formula, Theorem 2) track omega(N)?  Odd N in [10^6, 10^6+40000), gcd(N,r)=1."""
from math import log, gcd
from sympy import factorint
from ringlib import fix_power_count, idempotent_count
def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v); i = 0
        while i < len(o):
            j = i
            while j < len(o) and v[o[j]] == v[o[i]]: j += 1
            for t in range(i, j): r[o[t]] = (i + j - 1) / 2
            i = j
        return r
    a, b = rk(x), rk(y); n = len(a); ma = sum(a)/n; mb = sum(b)/n
    return sum((p-ma)*(q-mb) for p, q in zip(a, b)) / (sum((p-ma)**2 for p in a) * sum((q-mb)**2 for q in b))**.5
for r in (1, 3, 5):
    om, lf, li, share = [], [], [], []
    for N in range(10**6 + 1, 10**6 + 40000, 2):
        if gcd(N, r) > 1: continue
        w = len(factorint(N))
        F = log(fix_power_count(N, r), 2); I = log(idempotent_count(N, r), 2)
        om.append(w); lf.append(F); li.append(I); share.append(F / (r * log(N, 2)))
    by = {}
    for w, F in zip(om, lf): by.setdefault(w, []).append(F)
    print(f"r={r}: spearman(log2#Fix, omega)={spearman(lf, om):.3f}  spearman(log2#idempotents, omega)={spearman(li, om):.3f}  "
          f"median density exponent log#Fix/log|R|={sorted(share)[len(share)//2]:.3f}")
    print("   log2#Fix by omega (min / median / max):", {w: (round(min(v), 1), round(sorted(v)[len(v)//2], 1), round(max(v), 1)) for w, v in sorted(by.items())})
