"""growing_screen.py -- exact truth tables for growing-shape AKS-style identities.

Every family below is evaluated as a zero test mod N in R_N = (Z/N)[X]/(X^r - 1),
with the SHAPE r = r(N) chosen from N by the AKS rule

    r_B(N) = least prime r, r not dividing N, with ord_r(N) > B(N),

in two regimes:  "mod"  B = floor(log2 N)      (r ~ log N)
                 "aks"  B = floor(log2(N)^2)   (r ~ log^2 N, AKS's own size)

Families (zero tests; "holds" = every coefficient is 0 mod N):
  INTRO1      (X+1)^N = X^N + 1                     introspection, a = 1
  INTRO123    (X+a)^N = X^N + a for a = 1, 2, 3       introspection conjunction
  FROBCYC     (X+1)^(N^d) = X + 1,  d = ord_r(N)     introspection of m^d ("mod" only)
  TWIST2      (X+1)^N = X^(2N) + 1                   sigma_2-twisted introspection
  TRACE       const. coeff of (X+1)^N = that of X^N + 1   (one F_p-linear condition)
  NORMFERMAT  c^(N-1) = 1 mod N, c = 2^r + 1 = norm of X + 2   (base grows with r)
  FERMATB     a^(N-1) = 1 mod N for every a <= log2 N        (growing base set)
  LUCASTORUS  x^(N+1) = 1 for x = (2+sqrt d)/(2-sqrt d) in the norm-one torus of
              (Z/N)[sqrt d], d = least d >= 3 with (d/N) = -1  (Lucas-type)
Controls (they use the factorisation; labelled as such):
  KORSELT     N squarefree composite and p-1 | N-1 for all p | N (Carmichael)
  ORACLE      sigma(N) + phi(N) = 2N + 2  (exactly the squarefree semiprimes)
Composites that pass INTRO123 in the "aks" regime are re-run through full AKS
(a = 1..floor(sqrt(r-1) log2 N)) to show they are rejected.

Part E (exhaustive): all odd N in [lo, hi]; counts by class for all N, for rough N
(least prime factor > 13) and for N whose every cofactor N/p is at least r (below
that size the reduction mod X^r - 1 does nothing to (X+1)^(N/p), a small-N artefact).
Part R (random): balanced pq vs pqr at 48 and 62 bits (same window), "mod" regime,
plus a smaller "aks"-regime run at 48 bits.

Run:  python3 growing_screen.py E [lo hi]      (default 1001 100001, ~2 min)
      python3 growing_screen.py R [samples]    (default 1000, ~2.5 min)
"""
import sys
import time
import random
from math import gcd, isqrt, log2, floor

import glib as G

FAMILIES = ["INTRO1", "INTRO123", "FROBCYC", "TWIST2", "TRACE", "NORMFERMAT",
            "FERMATB", "LUCASTORUS", "KORSELT", "ORACLE"]


# ---------------------------------------------------------------- torus arithmetic
def _qmul(a, b, d, N):
    """(a0 + a1 sqrt d)(b0 + b1 sqrt d) mod N."""
    return ((a[0] * b[0] + d * a[1] * b[1]) % N, (a[0] * b[1] + a[1] * b[0]) % N)


def _qpow(a, e, d, N):
    res = (1, 0)
    while e:
        if e & 1:
            res = _qmul(res, a, d, N)
        e >>= 1
        if e:
            a = _qmul(a, a, d, N)
    return res


def lucas_torus(N):
    d = 3
    while G.jacobi(d, N) != -1:
        d += 1
        if d > 1000:
            return None
    # x = (2 + sqrt d)/(2 - sqrt d) = (2 + sqrt d)^2 / (4 - d)
    den = (4 - d) % N
    if gcd(den, N) != 1:
        return False  # a factor would be exposed; count as reject
    inv = pow(den, -1, N)
    y = _qmul((2, 1), (2, 1), d, N)
    x = (y[0] * inv % N, y[1] * inv % N)
    return _qpow(x, N + 1, d, N) == (1, 0)


# ---------------------------------------------------------------- one input
def evaluate(N, B, regime, fac=None, with_frobcyc=True):
    """returns (r, dict family -> bool) for input N under shape bound B."""
    r = G.aks_shape(N, B)
    R = G.Ring(N, r)
    out = {}
    one = R.elem([1, 1])
    g1 = R.pow(one, N)                       # (X+1)^N
    XN = R.X_pow(N)                          # X^N
    rhs1 = XN + R.elem([1])
    out["INTRO1"] = (g1 - rhs1).is_zero()
    ok = out["INTRO1"]
    if ok:
        for a in (2, 3):
            ga = R.pow(R.elem([a, 1]), N)
            if not (ga - (XN + R.elem([a]))).is_zero():
                ok = False
                break
    out["INTRO123"] = ok
    if with_frobcyc:
        d = G.ord_mod(N % r, r)
        h = one
        for _ in range(d):
            h = R.pow(h, N)
        out["FROBCYC"] = (h - one).is_zero()
    out["TWIST2"] = (g1 - (R.X_pow(2 * N) + R.elem([1]))).is_zero()
    out["TRACE"] = (R.coeff0(g1) - R.coeff0(rhs1)) % N == 0
    c = pow(2, r, N) + 1
    out["NORMFERMAT"] = gcd(c, N) == 1 and pow(c, N - 1, N) == 1
    L = max(2, floor(log2(N)))
    out["FERMATB"] = all(gcd(a, N) == 1 and pow(a, N - 1, N) == 1 for a in range(2, L + 1))
    lt = lucas_torus(N)
    out["LUCASTORUS"] = bool(lt)
    if fac is not None:
        sqf = all(e == 1 for e in fac.values())
        out["KORSELT"] = (len(fac) >= 2 and sqf and all((N - 1) % (p - 1) == 0 for p in fac))
        sig = 1
        ph = 1
        for p, e in fac.items():
            sig *= (p ** (e + 1) - 1) // (p - 1)
            ph *= (p - 1) * p ** (e - 1)
        out["ORACLE"] = sig + ph == 2 * N + 2
    return r, out


def full_aks(N, r):
    """AKS identity for a = 1..floor(sqrt(phi(r)) log2 N) (control)."""
    R = G.Ring(N, r)
    ell = floor(((r - 1) ** 0.5) * log2(N))
    XN = R.X_pow(N)
    for a in range(1, ell + 1):
        if gcd(a, N) != 1:
            return False
        if not (R.pow(R.elem([a, 1]), N) - (XN + R.elem([a]))).is_zero():
            return False
    return True


# ---------------------------------------------------------------- Part E
def part_e(lo, hi):
    print(f"== Part E: exhaustive, odd N in [{lo}, {hi}]")
    spf = G.spf_sieve(hi + 1)
    for regime in ("mod", "aks"):
        t0 = time.time()
        acc = {f: {c: 0 for c in G.CLASSES} for f in FAMILIES}
        acc_rough = {f: {c: 0 for c in G.CLASSES} for f in FAMILIES}
        acc_big = {f: {c: 0 for c in G.CLASSES} for f in FAMILIES}
        tot = {c: 0 for c in G.CLASSES}
        tot_rough = {c: 0 for c in G.CLASSES}
        tot_big = {c: 0 for c in G.CLASSES}
        examples = {}
        aks_rerun = []
        rs = []
        for N in range(lo | 1, hi + 1, 2):
            fac = G.factorize(N, spf)
            cls = G.omega_class(fac)
            B = floor(log2(N)) if regime == "mod" else floor(log2(N) ** 2)
            r, out = evaluate(N, B, regime, fac, with_frobcyc=(regime == "mod"))
            rs.append(r)
            rough = min(fac) > 13
            big = N // max(fac) >= r          # every cofactor N/p is at least the shape r
            tot[cls] += 1
            if rough:
                tot_rough[cls] += 1
            if big:
                tot_big[cls] += 1
            for f, v in out.items():
                if v:
                    acc[f][cls] += 1
                    if rough:
                        acc_rough[f][cls] += 1
                    if big:
                        acc_big[f][cls] += 1
                    if cls not in ("prime",) and (f, cls) not in examples:
                        examples[(f, cls)] = (N, fac, r)
            if regime == "aks" and cls != "prime" and out["INTRO123"]:
                aks_rerun.append((N, cls, r, full_aks(N, r)))
        dt = time.time() - t0
        print(f"\n-- regime '{regime}': shapes r in [{min(rs)}, {max(rs)}], {dt:.0f} s")
        for label, A, T in (("all odd N", acc, tot), ("rough N (least prime factor > 13)", acc_rough, tot_rough),
                            ("N whose every cofactor N/p is >= r", acc_big, tot_big)):
            print(f"   {label}; class sizes: " + ", ".join(f"{c}={T[c]}" for c in G.CLASSES))
            print("   " + f"{'family':<11}" + "".join(f"{c:>17}" for c in G.CLASSES))
            for f in FAMILIES:
                if regime == "aks" and f == "FROBCYC":
                    continue
                row = ""
                for c in G.CLASSES:
                    n, a = T[c], A[f][c]
                    pct = f"{100 * a / n:5.1f}%" if n else "   - "
                    row += f"{a:>8} {pct:>7} "
                print("   " + f"{f:<11}" + row)
        print("   first non-prime example per (family, class):")
        for (f, c), (N, fac, r) in sorted(examples.items()):
            if f in ("KORSELT", "ORACLE"):
                continue
            print(f"     {f:<11} {c:<10} N={N} = {'*'.join(f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(fac.items()))}  r={r}")
        if regime == "aks":
            print(f"   composites passing INTRO123 in 'aks' regime: {len(aks_rerun)}; "
                  f"passing full AKS: {sum(1 for x in aks_rerun if x[3])}")
            for N, cls, r, ok in aks_rerun[:12]:
                print(f"     N={N} ({cls}) r={r} full AKS {'PASS' if ok else 'reject'}")


# ---------------------------------------------------------------- Part R
def part_r(samples):
    print(f"== Part R: random balanced inputs, {samples} per class")
    rng = random.Random(20261130)
    for bits, regimes in ((48, ("mod", "aks")), (62, ("mod",))):
        lo, hi = 1 << (bits - 1), 1 << bits
        for regime in regimes:
            ns = samples if regime == "mod" else max(100, samples // 5)
            t0 = time.time()
            res = {}
            for cls, k in (("pq", 2), ("pqr", 3)):
                cnt = {f: 0 for f in FAMILIES if f not in ("KORSELT", "ORACLE")}
                got = 0
                while got < ns:
                    ps = [G.random_prime(bits // k + (1 if i < bits % k else 0), rng) for i in range(k)]
                    N = 1
                    for p in ps:
                        N *= p
                    if not (lo <= N < hi) or len(set(ps)) < k:
                        continue
                    B = floor(log2(N)) if regime == "mod" else floor(log2(N) ** 2)
                    r, out = evaluate(N, B, regime, None, with_frobcyc=(regime == "mod"))
                    for f, v in out.items():
                        cnt[f] += bool(v)
                    got += 1
                res[cls] = cnt
            dt = time.time() - t0
            print(f"\n-- {bits}-bit, regime '{regime}', {ns} pq and {ns} pqr ({dt:.0f} s)")
            print(f"   {'family':<11}{'pq':>10}{'pqr':>10}")
            for f in res["pq"]:
                if regime == "aks" and f == "FROBCYC":
                    continue
                print(f"   {f:<11}{res['pq'][f]:>10}{res['pqr'][f]:>10}")


if __name__ == "__main__":
    args = sys.argv[1:] or ["E", "R"]
    if args[0] == "E":
        lo = int(args[1]) if len(args) > 1 else 1001
        hi = int(args[2]) if len(args) > 2 else 100001
        part_e(lo, hi)
    elif args[0] == "R":
        part_r(int(args[1]) if len(args) > 1 else 1000)
    else:
        part_e(1001, 100001)
        part_r(1000)
