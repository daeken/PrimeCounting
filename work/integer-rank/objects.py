"""Berlekamp/Frobenius operator M(N) = (X -> X^N) on (Z/N)[X]/(f(X)),
as an r x r matrix over Z/N (integer entries in [0,N) = the canonical lift).
This is THE object rank-descent.md / frobenius.md isolated as the one
unrefuted path: a 'globally computed integer' rank, not a per-prime QR bit.
"""

def poly_mul_mod_f(a, b, f, N):
    """(a*b) mod f over Z/N. a,b,f coeff lists low->high; f monic deg r."""
    r = len(f) - 1
    prod = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] = (prod[i + j] + ai * bj) % N
    # reduce mod f (monic): subtract f * leading for degrees >= r
    for deg in range(len(prod) - 1, r - 1, -1):
        c = prod[deg] % N
        if c:
            for k in range(r + 1):
                prod[deg - r + k] = (prod[deg - r + k] - c * f[k]) % N
    return [x % N for x in prod[:r]] + [0] * (r - len(prod[:r]))

def poly_powX(e, f, N):
    """X^e mod f over Z/N, via square-and-multiply. Returns coeff list len r."""
    r = len(f) - 1
    result = [0] * r; result[0] = 1 % N          # 1
    base = [0] * r
    if r > 1:
        base[1] = 1 % N                           # X
    else:
        # r==1: X mod f where f = X - a0'? handle trivial
        base[0] = (-f[0]) % N
    while e > 0:
        if e & 1:
            result = poly_mul_mod_f(result, base, f, N)
        e >>= 1
        if e:
            base = poly_mul_mod_f(base, base, f, N)
    return result

def frobenius_matrix(f, N):
    """Q with column j = X^{j*N} mod f (image of basis X^j under X->X^N),
    entries in [0,N). Returns Q (list of rows). Also usable as integer lift."""
    r = len(f) - 1
    cols = []
    for j in range(r):
        # (X^j)^N = X^{jN} mod f
        cols.append(poly_powX(j * N, f, N))
    # cols[j] is coeff list (rows) for column j; assemble row-major
    Q = [[cols[j][i] for j in range(r)] for i in range(r)]
    return Q

def minus_I(Q, N):
    r = len(Q)
    return [[(Q[i][j] - (1 if i == j else 0)) % N for j in range(r)] for i in range(r)]

# A few fixed monic integer polynomials (coeff low->high), various splitting types
POLYS = {
    'f5a': [1, 1, 0, 0, 0, 1],        # X^5 + X + 1  (deg 5)
    'f5b': [-1, -1, 0, 0, 0, 1],      # X^5 - X - 1  (often irreducible)
    'f7a': [1, 0, 1, 0, 0, 0, 0, 1],  # X^7 + X^2 + 1 (deg 7)
}
