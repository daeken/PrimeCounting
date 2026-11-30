"""Round-4: bare counts of omega via the Barvinok / Presburger lattice-point lens.

Dichotomy under test:
  LINEAR (polytope / Presburger, fixed dim, poly(log N) coeffs): lattice-point
    counts are Ehrhart quasi-polynomials in N  => magnitude + (N mod m), BOTH
    omega-blind. Computable in poly(log N) by Barvinok, WITHOUT factoring.
  MULTIPLICATIVE / QUADRATIC (xy=N hyperbola for d(N); x^2+y^2=N for r_2;
    x^2=1 mod N for 2^omega): omega-sensitive, but these are NOT polytopes
    (nonlinear), so Barvinok does not apply, and each is factoring-gated to
    compute.
Pure stdlib bigints; Ehrhart counts validated against brute force.
"""
import math

# ---------- LINEAR polytope counts (factor-free, poly(log N), via closed form) ----------
def simplex3(N):
    """#{(x,y,z)>=0 : x+y+z <= N} = C(N+3,3). Polynomial in N (Ehrhart)."""
    return (N + 1) * (N + 2) * (N + 3) // 6

def box2_diag(N):
    """#{(x,y): 0<=x,y, x+y<=N} = C(N+2,2). Polynomial in N."""
    return (N + 1) * (N + 2) // 2

def quasi_2x3y(N):
    """#{(x,y)>=0 : 2x+3y <= N}. A genuine Ehrhart QUASI-polynomial (period 6):
    its value is a polynomial in N plus a function of N mod 6 => magnitude +
    congruence, both omega-blind. Closed form (poly in log N)."""
    # sum_{y=0}^{floor(N/3)} ( floor((N-3y)/2) + 1 )
    Y = N // 3
    # count of terms
    terms = Y + 1
    # sum of floor((N-3y)/2) for y=0..Y
    # (N-3y) parity: N-3y odd  <=>  y ≡ N-1 (mod 2)
    # floor(a/2) = (a - (a mod 2))/2
    S_lin = (Y + 1) * N - 3 * Y * (Y + 1) // 2        # sum of (N-3y)
    # number of y in [0,Y] with (N-3y) odd:
    want = (N - 1) % 2   # desired parity of y
    if want == 0:
        odd_cnt = Y // 2 + 1           # y=0,2,4,...
    else:
        odd_cnt = (Y + 1) // 2         # y=1,3,5,...
    S_floor = (S_lin - odd_cnt) // 2
    return S_floor + terms

LINEAR_COUNTS = {
    'L1 simplex x+y+z<=N': simplex3,
    'L2 triangle x+y<=N':  box2_diag,
    'L3 quasipoly 2x+3y<=N (period 6)': quasi_2x3y,
}

# ---------- brute-force validation of the quasi-poly ----------
def quasi_2x3y_brute(N):
    return sum((N - 3 * y) // 2 + 1 for y in range(0, N // 3 + 1))

# ---------- MULTIPLICATIVE / quadratic counts (omega-sensitive, factor-gated) ----------
def d_from_primes(primes):
    """d(N)=#{(x,y)>0: xy=N}=prod(a_i+1). On the hyperbola xy=N (nonlinear)."""
    from collections import Counter
    c = Counter(primes)
    r = 1
    for a in c.values():
        r *= (a + 1)
    return r

def two_omega(primes):
    return 2 ** len(set(primes))

def Omega(primes):
    return len(primes)

def r2_from_primes(primes):
    """r_2(N)/4 = #{(a,b): a^2+b^2=N} up to units, via the divisor formula
    (needs factorization). On the circle x^2+y^2=N (nonlinear)."""
    from collections import Counter
    c = Counter(primes)
    val = 1
    for p, a in c.items():
        if p == 2:
            continue
        if p % 4 == 1:
            val *= (a + 1)
        else:  # p % 4 == 3
            if a % 2 == 1:
                return 0
    return val
