"""Brute-force check of the counting theorems for small N, r."""
import sys
from itertools import product
from math import gcd
from sympy import factorint
from ringlib import *

def brute(N, r):
    nfix = nidem = nintro = 0
    for f in product(range(N), repeat=r):
        f = list(f)
        fN = ppow(f, N, N, r)
        if fN == f: nfix += 1
        if pmul(f, f, N, r) == f: nidem += 1
        if fN == subst(f, N, N, r): nintro += 1
    return nfix, nidem, nintro

def intro_pred_sqfree(N, r):
    t = 1
    for p in factorint(N): t *= introspective_count_modp(p, N // p, r)
    return t

bad = 0; rows = []
for r, lim in ((1, 1500), (2, 120), (3, 34), (4, 15), (5, 9)):
    for N in range(2, lim + 1):
        if gcd(N, r) != 1: continue
        fx, idm, intro = brute(N, r)
        fac = factorint(N)
        sqfree = all(e == 1 for e in fac.values())
        ok1 = fx == fix_power_count(N, r)
        ok2 = idm == idempotent_count(N, r)
        ok3 = (intro == intro_pred_sqfree(N, r)) if sqfree else None
        if not (ok1 and ok2 and ok3 in (True, None)): bad += 1; print("MISMATCH", r, N, fx, fix_power_count(N, r), idm, intro, intro_pred_sqfree(N, r) if sqfree else None)
        rows.append((r, N, len(fac), sum(fac.values()), fx, idm, intro, sqfree))
print("checked", len(rows), "pairs; mismatches:", bad)
import json; json.dump(rows, open(sys.argv[1], "w"))
