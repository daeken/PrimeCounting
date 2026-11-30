"""E2. Multiplication as quaternion norm: efficient conversion, Euclidean gcd, birthday-bound inverse.

Rabin-Shallit (1986) writes N = a^2 + b^2 + c^2 + d^2 in randomized polynomial time, giving a
quaternion alpha = a + bi + cj + dk with nrd(alpha) = N. Hurwitz quaternions have unique
factorisation (Conway-Smith), so alpha = (norm-p factor)(norm-q factor) for N = pq, but finding
the factor needs p. Reduced mod p, alpha is a rank-1 matrix in M_2(F_p); its kernel is a point
of P^1(F_p) (p + 1 points). Two quaternions alpha, beta of norm N have the same kernel mod p iff
alpha * conj(beta) = 0 mod p, so gcd(content(alpha * conj(beta)), N) exposes p exactly when the
kernels collide. If kernels are uniform, a pair collides with probability 1/(p+1) + 1/(q+1).

This script measures (1) the pairwise collision rate for several sampling strategies and
(2) the uniformity of the kernel point on P^1(F_p) (chi-square, using p as a diagnostic only).

Usage: python3 e2_quaternions.py      (a few minutes)
"""
import math
import random

from mrlib import is_probable_prime, random_prime


def sqrt_minus_one(M, rng):
    """x with x^2 = -1 mod M for prime M = 1 mod 4."""
    while True:
        u = rng.randrange(2, M - 1)
        x = pow(u, (M - 1) // 4, M)
        if x * x % M == M - 1:
            return x


def two_squares_prime(M, rng):
    """Cornacchia/Hermite-Serret: M = c^2 + d^2 for prime M = 1 mod 4 (or M in {1, 2})."""
    if M == 1:
        return 1, 0
    if M == 2:
        return 1, 1
    x = sqrt_minus_one(M, rng)
    a, b = M, x
    r = math.isqrt(M)
    while b > r:
        a, b = b, a % b
    c = b
    d = math.isqrt(M - c * c)
    assert c * c + d * d == M
    return c, d


def rabin_shallit(N, rng, mode="uniform", K=60):
    """Random quaternion of norm N. Modes:
       uniform : a, b random, N - a^2 - b^2 = P or 2P with P prime = 1 mod 4 -> (c, d)
       pure    : a = 0 (sums of three squares)
       smallw  : the j-part w = c + d i has |c|, |d| <= K (K = 60); z = a + b i from Cornacchia
    """
    r = math.isqrt(N)
    while True:
        if mode == "smallw":
            c, d = rng.randint(-K, K), rng.randint(-K, K)
            M = N - c * c - d * d
            if M > 2 and M % 4 == 1 and is_probable_prime(M):
                a, b = two_squares_prime(M, rng)
                return (a * rng.choice((1, -1)), b * rng.choice((1, -1)), c, d)
            if M > 2 and M % 4 == 2 and (M // 2) % 4 == 1 and is_probable_prime(M // 2):
                e, f = two_squares_prime(M // 2, rng)
                return ((e + f) * rng.choice((1, -1)), (e - f) * rng.choice((1, -1)), c, d)
            continue
        a = 0 if mode == "pure" else rng.randrange(-r, r + 1)
        rem = N - a * a
        if rem < 0:
            continue
        b = rng.randrange(-math.isqrt(rem), math.isqrt(rem) + 1)
        M = rem - b * b
        if M in (1, 2) or (M % 4 == 1 and is_probable_prime(M)):
            c, d = two_squares_prime(M, rng)
            return (a, b, c * rng.choice((1, -1)), d * rng.choice((1, -1)))
        if M > 2 and M % 4 == 2 and (M // 2) % 4 == 1 and is_probable_prime(M // 2):
            e, f = two_squares_prime(M // 2, rng)  # 2(e^2 + f^2) = (e + f)^2 + (e - f)^2
            return (a, b, (e + f) * rng.choice((1, -1)), (e - f) * rng.choice((1, -1)))


def qmul(x, y):
    a1, b1, c1, d1 = x
    a2, b2, c2, d2 = y
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
            a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
            a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def conj(x):
    return (x[0], -x[1], -x[2], -x[3])


def content(x):
    g = 0
    for t in x:
        g = math.gcd(g, t)
    return g


def collision_rates(N, p, q, qs):
    """Pairwise tests without knowing p: g1 = gcd(content(alpha conj(beta)), N) detects equal kernels
    mod p or q; g2 = gcd(content(conj(alpha) beta), N) detects equal images. Pairs are unordered and
    the list holds one quaternion per sign class {alpha, -alpha}."""
    hits = {"kp": 0, "kq": 0, "kN": 0, "ip": 0, "iq": 0, "iN": 0}
    pairs = 0
    for i in range(len(qs)):
        ai, aic = qs[i], conj(qs[i])
        for j in range(i + 1, len(qs)):
            pairs += 1
            for tag, prod in (("k", qmul(ai, conj(qs[j]))), ("i", qmul(aic, qs[j]))):
                g = math.gcd(content(prod), N)
                if g == p:
                    hits[tag + "p"] += 1
                elif g == q:
                    hits[tag + "q"] += 1
                elif g == N:
                    hits[tag + "N"] += 1
    return pairs, hits


def kernel_point(x, p, xy):
    """Kernel of the image of x in M_2(F_p) as an index in 0..p (p means infinity)."""
    a, b, c, d = x
    X, Y = xy
    # i -> [[0,1],[-1,0]], j -> [[X,Y],[Y,-X]], k = ij -> [[Y,-X],[-X,-Y]]
    m00 = (a + c * X + d * Y) % p
    m01 = (b + c * Y - d * X) % p
    m10 = (-b + c * Y - d * X) % p
    m11 = (a - c * X - d * Y) % p
    r0, r1 = (m00, m01) if (m00 or m01) else (m10, m11)
    # kernel vector (r1, -r0)
    u, v = r1, (-r0) % p
    if v == 0:
        return p
    return u * pow(v, -1, p) % p


def find_xy(p):
    for X in range(p):
        t = (-1 - X * X) % p
        Y = math.isqrt(t)
        if Y * Y == t:
            return X, Y
        # search square roots mod p by brute force for small p
    for X in range(p):
        for Y in range(p):
            if (X * X + Y * Y + 1) % p == 0:
                return X, Y


def sample_family(N, rng, mode, k=400, max_attempts=4000):
    """Up to k distinct quaternions of norm N, one per sign class {alpha, -alpha}."""
    if mode == "pure" and N % 8 == 7:
        return []  # Legendre: N = 7 mod 8 is not a sum of three squares
    qs, seen, attempts = [], set(), 0
    while len(qs) < k and attempts < max_attempts:
        attempts += 1
        x = rabin_shallit(N, rng, mode)
        key = max(x, tuple(-t for t in x))
        if key in seen:
            continue
        seen.add(key)
        qs.append(x)
    return qs


def main():
    rng = random.Random(20261130)
    print("E2a: pairwise collision counts among distinct quaternions of norm N = pq (one per sign class)")
    print("     kernel test gcd(content(a*conj(b)), N); image test gcd(content(conj(a)*b), N).")
    print("     If kernels are uniform on P^1(F_p), each test hits p on pairs/(p+1) pairs on average.")
    print(f"{'p':>6} {'q':>6} {'mode':>8} {'#quats':>7} {'pairs':>7} {'ker p':>6} {'img p':>6} {'pred p':>7} "
          f"{'ker q':>6} {'img q':>6} {'pred q':>7} {'both':>5}")
    totals = {}
    for pb in (10, 10, 10, 10, 11, 11, 11, 11):
        p, q = random_prime(pb, rng), random_prime(pb, rng)
        while q == p:
            q = random_prime(pb, rng)
        p, q = min(p, q), max(p, q)
        N = p * q
        for mode in ("uniform", "pure", "smallw"):
            qs = sample_family(N, rng, mode)
            if not qs:
                print(f"{p:>6} {q:>6} {mode:>8}   (N = 7 mod 8: no sums of three squares)")
                continue
            pairs, h = collision_rates(N, p, q, qs)
            print(f"{p:>6} {q:>6} {mode:>8} {len(qs):>7} {pairs:>7} {h['kp']:>6} {h['ip']:>6} {pairs/(p+1):>7.1f} "
                  f"{h['kq']:>6} {h['iq']:>6} {pairs/(q+1):>7.1f} {h['kN']+h['iN']:>5}", flush=True)
            t = totals.setdefault(mode, [0, 0.0, 0])
            t[0] += h['kp'] + h['kq']           # kernel test only (for pure, image = kernel)
            t[1] += pairs / (p + 1) + pairs / (q + 1)
            t[2] += 1
    print("Totals, kernel test (observed / expected under uniform kernels):")
    for mode, (obs, exp, cnt) in totals.items():
        print(f"  {mode:>8}: {obs} / {exp:.1f} = {obs/exp:.3f} over {cnt} moduli")
    print("For pure quaternions conj(alpha) = -alpha, so the kernel and image tests coincide.")

    print("\nE2b: kernel point on P^1(F_p) over up to 6000 DISTINCT quaternions (one per sign class) per family;")
    print("     p is used only as a diagnostic.  With counts c_i over n distinct elements, the number of colliding")
    print("     pairs is sum C(c_i, 2) = rho * n(n-1)/(2(p+1)) with rho = 1 + (chi2 - p)/(n - 1) exactly, so rho is")
    print("     the pair-collision rate relative to uniform kernels (rho = 1 + O(sqrt(p)/n) by chance).")
    print("     q is redrawn until N != 7 mod 8, so that the pure family exists.")
    print(f"{'p':>5} {'q':>7} {'mode':>8} {'n':>6} {'chi2':>8} {'dof':>5} {'z':>7} {'max/mean':>9} {'rho':>7}")
    for pb, qb in [(7, 20), (8, 20), (9, 20)]:
        p, q = random_prime(pb, rng), random_prime(qb, rng)
        while (p * q) % 8 == 7 or q == p:
            q = random_prime(qb, rng)
        N = p * q
        xy = find_xy(p)
        for mode in ("uniform", "pure", "smallw"):
            if mode == "pure" and N % 8 == 7:
                print(f"{p:>5} {q:>7} {mode:>8}   (N = 7 mod 8: no sums of three squares)")
                continue
            counts = [0] * (p + 1)
            qs = sample_family(N, rng, mode, k=6000, max_attempts=60000)
            n = len(qs)
            for x in qs:
                counts[kernel_point(x, p, xy)] += 1
            e = n / (p + 1)
            chi2 = sum((c - e) ** 2 / e for c in counts)
            dof = p
            z = (chi2 - dof) / math.sqrt(2 * dof)
            rho = 1 + (chi2 - dof) / (n - 1)
            print(f"{p:>5} {q:>7} {mode:>8} {n:>6} {chi2:>8.1f} {dof:>5} {z:>7.2f} {max(counts)/e:>9.2f} {rho:>7.3f}",
                  flush=True)


def e2c(rng):
    """Aggregate test at p in [2^10, 2^12), q ~ 2^20, 16 moduli per family. The small-j-part family is
    closed under w -> i w, w -> conj(w) and z -> +-z, +-conj(z), which permute kernel points, so its
    collisions arrive in bundles and the per-modulus variance is several times Poisson. The test therefore
    uses the spread of the per-modulus standardized deviations across moduli, not the Poisson variance."""
    import statistics
    from collections import Counter
    print("\nE2c: aggregate pair-collision rate over 16 moduli per family, p in [2^10, 2^12), q ~ 2^20")
    print("     dev = (observed - expected)/sqrt(expected) per modulus; t uses the empirical sd of dev")
    for mode, k in (("smallw", 6000), ("pure", 6000), ("uniform", 900)):
        devs, obs_t, exp_t, sizes = [], 0, 0.0, []
        for trial in range(16):
            pbits = 11 if trial % 3 == 2 else 10
            p = random_prime(pbits, rng)
            q = random_prime(20, rng)
            while (p * q) % 8 == 7:
                q = random_prime(20, rng)
            N = p * q
            xy = find_xy(p)
            qs = sample_family(N, rng, mode, k=k, max_attempts=60000)
            n = len(qs)
            sizes.append(n)
            c = Counter(kernel_point(x, p, xy) for x in qs)
            obs = sum(v * (v - 1) // 2 for v in c.values())
            exp = n * (n - 1) / 2 / (p + 1)
            devs.append((obs - exp) / math.sqrt(exp))
            obs_t += obs
            exp_t += exp
        m, s = statistics.mean(devs), statistics.stdev(devs)
        print(f"  {mode:>8}: family sizes {min(sizes)}-{max(sizes)}; collisions {obs_t} / expected {exp_t:.0f} = "
              f"{obs_t / exp_t:.3f}; dev mean {m:+.2f}, sd {s:.2f} (Poisson: 1), t = {m / (s / 4):+.2f}", flush=True)


if __name__ == "__main__":
    main()
    e2c(random.Random(11))
