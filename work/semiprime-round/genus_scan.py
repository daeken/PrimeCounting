"""S3 genus test: accept iff some auxiliary D has v2(h(D)) equal to the 2-rank predicted under omega(N)=2."""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from checks import factor, classno, v2
from collections import Counter
primes = [l for l in range(3, 400) if all(l % d for d in range(2, int(l**.5)+1))]
def discs(N):
    out = []
    if N % 4 == 3: out.append((-N, 1))                       # 2-rank if omega(N)=2: 1
    for l in primes[:40]:
        if N % l and (l*N) % 4 == 3: out.append((-l*N, 2))   # 2-rank if omega(N)=2: 2
    for l in [1] + primes[:20]:
        if N % l: 
            n = l*N; r = 2 + (l > 1)
            mu_ = r if n % 4 == 3 else r + 1
            out.append((-4*n, mu_ - 1))
    return out
def test(N):
    for k, (D, r2semi) in enumerate(discs(N)):
        v = v2(classno(D))
        if v < r2semi: return ('BUG', k)
        if v == r2semi: return ('accept', k + 1)
    return ('reject', None)
res = Counter(); need = Counter()
for N in range(15, 1500, 2):
    f = factor(N); Om = sum(f.values()); w = len(f)
    if Om == 2 and w == 2: kind = 'pq'
    elif Om == 3 and w == 3: kind = 'pqr'
    elif Om == 3 and w == 2: kind = 'p2q'
    else: continue
    out, k = test(N); res[(kind, out)] += 1
    if out == 'accept' and kind == 'pq': need[k] += 1
print(sorted(res.items()))
print("discriminants needed for pq (k: count):", sorted(need.items())[:12])
