"""How often does linear algebra on AKS/Fermat defects 'side-exit' (split N)?  N = p*q, p,q of b bits."""
import random, sys
from math import gcd
from sympy import randprime
from ringlib import *
random.seed(2)
def euclid_exit(h, N, r):
    """gcd(h, X^r-1) over Z/N pretending N is prime; return a proper factor of N if a pivot is a zero divisor."""
    a = [(-1) % N] + [0]*(r-1) + [1]; b = list(h)
    while True:
        while b and b[-1] == 0: b.pop()
        if not b: return None
        g = gcd(b[-1], N)
        if 1 < g < N: return g
        inv = pow(b[-1], -1, N)
        b = [c * inv % N for c in b]
        # a mod b
        a = list(a)
        while len(a) >= len(b):
            c = a[-1]
            if c:
                s = len(a) - len(b)
                for i, bc in enumerate(b): a[s+i] = (a[s+i] - c*bc) % N
            a.pop()
        a, b = b, a
print("b  r  kind     exits/trials   rate*2^b")
for r in (1, 2, 3, 4, 6):
    for b in (6, 8, 10, 12, 14, 16):
        T = 4000
        for kind in ("fermat", "aks"):
            ex = 0
            for _ in range(T):
                p = randprime(2**(b-1), 2**b); q = randprime(2**(b-1), 2**b)
                if p == q or gcd(p*q, r) > 1: continue
                N = p*q
                f = [random.randrange(N) for _ in range(r)]
                fN = ppow(f, N, N, r)
                tgt = f if kind == "fermat" else subst(f, N, N, r)
                h = [(x-y) % N for x, y in zip(fN, tgt)]
                if euclid_exit(h, N, r): ex += 1
            print(b, r, kind.ljust(7), f"{ex}/{T}".rjust(10), round(ex/T*2**b, 2))
