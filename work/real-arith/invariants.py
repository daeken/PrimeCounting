"""Candidate factor-free, poly(log N) invariants of N, grouped by the
mechanism they try to exploit. Each returns a real number. None factors N.

Plus two FACTOR-GATED reference invariants (need the factorization) to show
the information is present but gated.
"""
import math
import random

# ---------------- Category A: real / transcendental features of N ----------
# Single deterministic real functions of N. Equidistribution => expected null.
_PHI = (1 + 5 ** 0.5) / 2

def feat_frac_sqrt(N):
    # fractional part of sqrt(N) via integer isqrt + high-precision remainder
    r = math.isqrt(N)
    # frac = (sqrt(N) - r); approximate with floats on the residual
    rem = N - r * r
    return rem / (2 * r + 1)  # ~ fractional part, in [0,1)

def feat_frac_cbrt(N):
    r = round(N ** (1.0 / 3.0))
    # refine
    while r ** 3 > N:
        r -= 1
    while (r + 1) ** 3 <= N:
        r += 1
    rem = N - r ** 3
    return rem / (3 * r * r + 3 * r + 1)

def feat_frac_golden(N):
    return (N * _PHI) % 1.0

# ---------------- Category B: congruence features --------------------------
# N mod fixed modulus. Dirichlet => not a function of omega. Null expected.
def feat_N_mod_M(N, M=5040):
    return (N % M) / M

# ---------------- Category C: Lucas / Fibonacci gcd ladder ------------------
# gcd(N, F_k) catches primes whose entry point divides k. Trial-division-like.
def _fib_mod(k, N):
    # fast doubling Fibonacci mod N
    def fd(n):
        if n == 0:
            return (0, 1)
        a, b = fd(n >> 1)
        c = (a * ((2 * b - a) % N)) % N
        d = (a * a + b * b) % N
        if n & 1:
            return (d, (c + d) % N)
        return (c, d)
    return fd(k)[0]

def feat_fib_gcd_ladder(N, K=200):
    """# of k<=K with gcd(N, F_k) > 1 (catches small-entry-point primes)."""
    hits = 0
    for k in range(1, K + 1):
        fk = _fib_mod(k, N)
        if fk != 0 and math.gcd(fk, N) > 1:
            hits += 1
        elif fk == 0:
            hits += 1
    return float(hits)

# ---------------- Category E: floor / divisor-probing short sums ------------
def feat_floor_sum(N, K=400):
    """Sum_{k=1}^{K} (N mod k), normalized. Jumps only at divisors<=K."""
    s = sum(N % k for k in range(1, K + 1))
    return s / (K * K / 2.0)

def feat_small_divisor_count(N, K=400):
    """# of 1<k<=K dividing N (= trial division to K)."""
    return float(sum(1 for k in range(2, K + 1) if N % k == 0))

# ---------------- Category D: Fermat / Miller-Rabin statistics --------------
# Factor-free estimable statistics over m random bases. Density dichotomy /
# sampling lemma predict these cannot separate omega at poly budget.
def _mr_classify(a, N, d, s):
    """Return (is_strong_liar, found_factor_bool)."""
    x = pow(a, d, N)
    if x == 1 or x == N - 1:
        return True, False
    for _ in range(s - 1):
        y = x * x % N
        if y == 1:
            # x is a nontrivial sqrt of 1 -> factor via gcd(x-1,N)
            return False, True
        if y == N - 1:
            return True, False
        x = y
    return False, False

def mr_features(N, m, rng):
    d = N - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    strong = 0
    euler = 0
    minusone = 0
    factored = 0
    trials = 0
    for _ in range(m):
        a = rng.randrange(2, N - 1)
        if math.gcd(a, N) != 1:
            factored += 1  # literally found a factor by luck (prob ~omega/N, negligible)
            continue
        trials += 1
        sl, ff = _mr_classify(a, N, d, s)
        if sl:
            strong += 1
        if ff:
            factored += 1
        # Euler: a^{(N-1)/2} == +-1 ?
        e = pow(a, (N - 1) // 2, N)
        if e == 1 or e == N - 1:
            euler += 1
        # did the MR sequence pass through N-1 (i.e. -1) at all?
        x = pow(a, d, N)
        hit = (x == N - 1)
        for _ in range(s - 1):
            x = x * x % N
            if x == N - 1:
                hit = True
                break
        if hit:
            minusone += 1
    t = max(trials, 1)
    return {
        'mr_strong_frac': strong / t,
        'mr_euler_frac': euler / t,
        'mr_minusone_frac': minusone / t,
        'mr_factored': float(factored > 0),
    }

# ---------------- Category F: real-analytic theta of N ---------------------
def feat_theta(N):
    """theta_3(0, q) with q = exp(-pi * c / log N): smooth real-analytic
    function of N. Smoothness in N => omega-blind."""
    import math as _m
    q = _m.exp(-_m.pi / _m.log(N))
    val = 1.0
    term = 1.0
    k = 1
    while True:
        t = q ** (k * k)
        val += 2 * t
        if t < 1e-15:
            break
        k += 1
        if k > 10000:
            break
    return val

# ---------------- Category G: log-scale / integer-relation (smooth part) ----
def feat_smooth_omega(N, B=10000):
    """# distinct primes <= B dividing N (smooth-peel). In the matched
    large-prime benchmark this is 0 for all => AUC 0.5 (benchmark is fair)."""
    cnt = 0
    n = N
    p = 2
    while p <= B and p * p <= n:
        if n % p == 0:
            cnt += 1
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1 and n <= B:
        cnt += 1
    return float(cnt)

# ---------------- FACTOR-GATED references (need factorization) --------------
def ref_exact_strong_liar_density(primes):
    """Monier exact strong-liar density = S(N)/N. Needs factorization.
    Separates omega -> shows info is present but gated."""
    from ntlib import strong_liar_count_squarefree
    N = 1
    for p in primes:
        N *= p
    return strong_liar_count_squarefree(primes) / N

def ref_omega(primes):
    return float(len(set(primes)))
