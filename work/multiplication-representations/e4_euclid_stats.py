"""E4. Multiplication seen through Euclid's algorithm: where the factor signal in an average lives.

For a modulus n, let T(a, n) be the number of division steps of Euclid's algorithm on (n, a).
Porter (1975) gives the mean over a in [1, n] with gcd(a, n) = 1 as A ln n + C + O(n^(-1/6+eps)),
A = 12 ln 2 / pi^2, C = Porter's constant - 1 = 0.46708.  A tempting reading (used in
ideas/rerun-wildcard.md W4) is that this unit average carries a factor-dependent term of size
sum_{d|n} Lambda(d)/d ~ (ln p)/p.  This script checks that reading on exact means.

Result: the mean over units shows no such term; the term appears in the mean over ALL a in [1, n),
and it is carried entirely by the non-units a (gcd(a, n) > 1), each of which hands over a factor of
n by a single gcd.  Since T(a, n) = T(a/g, n/g) for g = gcd(a, n), the all-a mean is
    (1/(n-1)) sum_{d | n, d < n} phi(n/d) * unitmean(n/d)
exactly (unitmean(1) := 0), which the script verifies.

Usage: python3 e4_euclid_stats.py     (about two minutes)
"""
import math
import random

from mrlib import factorize_small, is_probable_prime, random_prime

A = 12 * math.log(2) / math.pi ** 2


def steps(n, a):
    s = 0
    while a:
        n, a = a, n % a
        s += 1
    return s


def exact_mean_var(n):
    """Mean and variance of T over units, and mean over all a in [1, n)."""
    tot = tot2 = cnt = 0
    tot_all = 0
    for a in range(1, n):
        t = steps(n, a)
        tot_all += t
        if math.gcd(a, n) == 1:
            tot += t
            tot2 += t * t
            cnt += 1
    m = tot / cnt
    return m, tot2 / cnt - m * m, tot_all / (n - 1)


def unit_mean(n):
    if n == 1:
        return 0.0
    tot = cnt = 0
    for a in range(1, n):
        if math.gcd(a, n) == 1:
            tot += steps(n, a)
            cnt += 1
    return tot / cnt


def phi(n):
    r = n
    for p in factorize_small(n):
        r -= r // p
    return r


def lam_sum(n):
    return sum(e_log for e_log in (
        sum(math.log(p) / p ** k for k in range(1, e + 1)) for p, e in factorize_small(n).items()))


def main():
    rng = random.Random(20261130)
    target = 200_000
    rows = []
    for _ in range(12):
        rows.append(("prime", random_prime(18, rng)))
    for sp in [3, 5, 7, 11, 31, 101, 211, 307, 401]:
        q = target // sp
        while not is_probable_prime(q):
            q += 1
        rows.append((f"{sp}*q", sp * q))
    rows.append(("2^17", 2 ** 17))
    print(f"E4: Euclid steps T(a, n); A = 12 ln2/pi^2 = {A:.6f}; S = sum_(d|n) Lambda(d)/d")
    print(f"{'kind':>8} {'n':>8} {'unit mean - A ln n':>19} {'all-a mean - A ln n':>20} {'S':>8} {'sd(units)':>9}")
    data = []
    for kind, n in rows:
        m, v, m_all = exact_mean_var(n)
        S = lam_sum(n)
        data.append((kind, n, m, v, m_all, S))
        print(f"{kind:>8} {n:>8} {m - A*math.log(n):>19.5f} {m_all - A*math.log(n):>20.5f} {S:>8.5f} "
              f"{math.sqrt(v):>9.3f}", flush=True)
    C = sum(d[2] - A * math.log(d[1]) for d in data if d[0] == "prime") / 12
    spread = (max(d[2] - A * math.log(d[1]) for d in data if d[0] == "prime")
              - min(d[2] - A * math.log(d[1]) for d in data if d[0] == "prime"))
    print(f"\nC fitted on the 12 primes: {C:.5f} (Porter's constant - 1 = 0.46708); spread {spread:.5f}")
    print("Shift relative to A ln n + C.  'unit' = mean over gcd(a,n)=1;  'all' = mean over all a;")
    print("'-A*S' = the reading that the unit mean carries -A*sum Lambda(d)/d.")
    print(f"{'kind':>8} {'unit shift':>11} {'all shift':>10} {'-A*S':>9} {'all mean via divisor identity':>30}")
    for kind, n, m, v, m_all, S in data:
        if kind == "prime":
            continue
        divs = [d for d in range(1, n) if n % d == 0] if n < 10**6 else []
        recon = sum(phi(n // d) * unit_mean(n // d) for d in divs) / (n - 1)
        print(f"{kind:>8} {m - A*math.log(n) - C:>+11.5f} {m_all - A*math.log(n) - C:>+10.5f} {-A*S:>+9.5f} "
              f"{recon - m_all:>+30.2e}", flush=True)
    print("(last column: reconstructed all-a mean minus directly computed all-a mean; 0 means exact)")

    print("\nCost of reading the factor signal from Euclid lengths of random a, for n = pq balanced:")
    print("  the signal in the all-a mean comes from a with p | a or q | a (probability ~ 2/sqrt(n));")
    print("  one such a already gives gcd(a, n) = p.  Reading it through the mean instead needs")
    print("  (3 sd / delta)^2 samples with delta = A (ln p/p + ln q/q); the unit mean has no such delta.")
    sd = math.sqrt(sum(d[3] for d in data if d[0] == "prime") / 12)
    for bits in (20, 40, 64, 128):
        p = 2.0 ** (bits / 2)
        delta = A * 2 * math.log(p) / p
        sd_n = sd * math.sqrt(math.log(2.0 ** bits) / math.log(target))  # variance grows like ln n
        print(f"  {bits:>4}-bit n: delta = {delta:.2e}, samples for the mean ~ {(3*sd_n/delta)**2:.2e}, "
              f"samples to hit a witness ~ {p/2:.2e}")


if __name__ == "__main__":
    main()
