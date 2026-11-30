"""Eisenstein-integer arithmetic and the cubic residue symbol (alpha / N)_3.

Elements of Z[w] (w = e^{2 pi i/3}, w^2 = -1 - w) are pairs (a, b) meaning a + b w.
Two implementations of the cubic symbol with a rational modulus N, gcd(N, 3) = 1:
  * cubic_symbol_fact(alpha, N, fac): from the factorization of N (reference);
  * cubic_symbol(alpha, beta): Euclid + cubic reciprocity, no factoring (fast).
Symbol values are returned as exponents j in {0, 1, 2} (meaning w^j), or None when
gcd(alpha, beta) != 1.  Standard library only.
"""

def mul(x, y):
    a, b = x; c, d = y
    return (a * c - b * d, a * d + b * c - b * d)

def conj(x):
    a, b = x
    return (a - b, -b)

def norm(x):
    a, b = x
    return a * a - a * b + b * b

def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])

def rdiv(n, d):
    """round(n / d) for integers, d > 0, ties toward +inf."""
    return (2 * n + d) // (2 * d)

def divmod_e(x, y):
    """Euclidean division in Z[w]: x = q y + r with N(r) < N(y)."""
    num = mul(x, conj(y))
    n = norm(y)
    q = (rdiv(num[0], n), rdiv(num[1], n))
    r = sub(x, mul(q, y))
    assert norm(r) < n
    return q, r

def exact_div(x, y):
    q, r = divmod_e(x, y)
    assert r == (0, 0)
    return q

def mod_e(x, m):
    """Reduce x modulo a rational integer m (coordinatewise)."""
    return (x[0] % m, x[1] % m)

def powmod_e(x, e, m):
    """x^e modulo the rational integer m."""
    result = (1, 0)
    x = mod_e(x, m)
    while e:
        if e & 1:
            result = mod_e(mul(result, x), m)
        x = mod_e(mul(x, x), m)
        e >>= 1
    return result

UNITS = [(1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1)]   # 1, w, w^2, -1, -w, -w^2
W_EXP = [0, 1, 2, 0, 1, 2]                                    # unit = (+-1) * w^W_EXP

def is_primary(x):
    a, b = x
    return a % 3 == 2 and b % 3 == 0

def primary_associate(x):
    """Return (u_index, x') with x = UNITS[u_index] * x' and x' primary (x coprime to 3)."""
    for i, u in enumerate(UNITS):
        # x' = x * u^{-1};  u^{-1} = conj(u) for units
        xp = mul(x, conj(u))
        if is_primary(xp):
            return i, xp
    raise ValueError("not coprime to 3")

ONE_MINUS_W = (1, -1)

def chi_w(beta):
    """[w / beta]_3 as an exponent, for beta coprime to 3: w^((N beta - 1)/3)."""
    return ((norm(beta) - 1) // 3) % 3

def chi_1mw(beta):
    """[(1 - w) / beta]_3 for primary beta = a + b w, a = 3m - 1: w^(2m) (supplement law)."""
    a, b = beta
    m = (a + 1) // 3
    return (2 * m) % 3

def cubic_symbol(alpha, beta):
    """(alpha / beta)_3 via Euclid and cubic reciprocity.  beta coprime to 3."""
    if norm(beta) % 3 == 0:
        raise ValueError("modulus divisible by (1 - w)")
    _, beta = primary_associate(beta)
    j = 0
    while True:
        if norm(beta) == 1:
            return j % 3
        _, alpha = divmod_e(alpha, beta)
        if alpha == (0, 0):
            return None
        # strip powers of (1 - w)
        while norm(alpha) % 3 == 0:
            alpha = exact_div(alpha, ONE_MINUS_W)
            j += chi_1mw(beta)
        # unit part
        ui, alpha = primary_associate(alpha)
        j += W_EXP[ui] * chi_w(beta)          # [-1/beta] = 1
        if norm(alpha) == 1:                  # alpha = -1 (primary unit)
            return j % 3
        # cubic reciprocity for coprime primary alpha, beta
        alpha, beta = beta, alpha

# ---------------------------------------------------------------- reference
def cube_roots_of_unity_mod(p):
    """A root r of x^2 + x + 1 mod p (p = 1 mod 3)."""
    for g in range(2, p):
        r = pow(g, (p - 1) // 3, p)
        if r != 1:
            return r
    raise ValueError

def dlog_w(value, w_image, p):
    """Return j with value = w_image^j (mod p), j in {0,1,2}."""
    for j in range(3):
        if value % p == pow(w_image, j, p):
            return j
    raise ValueError("not a cube root of unity")

def symbol_prime(alpha, p):
    """(alpha / p)_3 for a rational prime p != 3, as an exponent, or None if p | alpha.
    p = 2 mod 3: inert, alpha^((p^2-1)/3) mod p in F_{p^2};
    p = 1 mod 3: product over the two primes above p, via w -> r and w -> r^2."""
    a, b = alpha
    if p % 3 == 2:
        if a % p == 0 and b % p == 0:
            return None
        v = powmod_e(alpha, (p * p - 1) // 3, p)
        for j, u in enumerate([(1, 0), (0, 1), (p - 1, p - 1)]):   # 1, w, w^2 mod p
            if v == u:
                return j
        raise ValueError("bad power")
    r = cube_roots_of_unity_mod(p)
    total = 0
    for wimg in (r, r * r % p):           # the two embeddings Z[w] -> F_p
        x = (a + b * wimg) % p
        if x == 0:
            return None
        total += dlog_w(pow(x, (p - 1) // 3, p), wimg, p)
    return total % 3

def cubic_symbol_fact(alpha, fac):
    """(alpha / N)_3 from the factorization fac = {p: e} of N (gcd(N,3) = 1)."""
    total = 0
    for p, e in fac.items():
        s = symbol_prime(alpha, p)
        if s is None:
            return None
        total += e * s
    return total % 3
