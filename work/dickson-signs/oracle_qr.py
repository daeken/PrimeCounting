"""Two-parameter Dickson signs decide quadratic residuosity mod N, hence omega(N) (work/dickson-signs.md, section 3).

The reduction sees only N and oracle answers O(a, k) = sgn(D_k(., a) on Z/N) at primes k > N + 1.
  QR test for a unit x:  r_i = O(-x, k_i) * O(-1, k_i) for m random primes k_i;  say "QR" iff every r_i = +1.
  omega test:            the fraction of random units judged QR estimates 2^(-omega(N)).
Q1  the oracle computed DIRECTLY (cycle count of the permutation of Z/N): the QR test on EVERY unit of
    small N, against the truth; the QR fraction is 2^(-omega) except on the Pell-exceptional N (51, 255, 679).
Q2  the same reduction with the oracle answered by the closed form of section 1 (verified in check_formula.py)
    at 48-bit N: balanced pq, p^2 q and pqr; QR errors, and omega <= 2 versus >= 3 from 1000 samples.
Usage: python3 oracle_qr.py
"""
import random, time
from dsign import *

rng = random.Random(4242)

def direct_oracle(N):
    cache = {}
    def O(a, k):
        key = (a % N, k)
        if key not in cache:
            perm = dickson_map(N, k, a)
            assert is_perm(perm)
            cache[key] = perm_sign(perm)
        return cache[key]
    return O

def closed_form_oracle(fac):
    return lambda a, k: predicted_sign_f(fac, a, k)   # the oracle knows the factors; the reduction does not

def qr_test(N, x, O, ks):
    return all(O(-x, k) * O(-1, k) == 1 for k in ks)

def is_qr_truth(fac, x):
    return all(jacobi(x, p) == 1 for p in fac)

def omega_test(N, O, ks, samples, fac):
    """Return (estimated rate, decision 'omega<=2' or 'omega>=3', QR-test errors on the sampled x)."""
    hits = errs_fp = errs_fn = 0
    for _ in range(samples):
        while True:
            x = rng.randrange(2, N - 1)
            if gcd(x, N) == 1:
                break
        said = qr_test(N, x, O, ks)
        truth = is_qr_truth(fac, x)
        hits += said
        errs_fp += said and not truth      # non-residue judged QR (possible only through the exceptional set or bad luck)
        errs_fn += truth and not said      # residue judged non-QR: impossible for an exact oracle
    rate = hits / samples
    return rate, ("omega<=2" if rate > 3 / 16 else "omega>=3"), errs_fp, errs_fn

t0 = time.time()
print("Q1: direct oracle (permutation signs computed by cycle counting); QR test on every unit x of N")
Q1_N = [35, 77, 91, 143, 221, 323, 45, 63, 175, 245, 105, 165, 231, 273, 385, 51, 255, 679]
tot_units = tot_err = 0
for N in Q1_N:
    fac = factorize(N)
    O = direct_oracle(N)
    ks = [random_prime_between(N + 2, 20 * N, rng) for _ in range(16)]
    units = [x for x in range(1, N) if gcd(x, N) == 1]
    said = [qr_test(N, x, O, ks) for x in units]
    truth = [is_qr_truth(fac, x) for x in units]
    err = sum(s != t for s, t in zip(said, truth))
    tot_units += len(units); tot_err += err
    w = len(fac)
    name = "*".join(f"{p}^{e}" if e > 1 else str(p) for p, e in fac.items())
    print(f"  N={N:4d} = {name:10s} omega={w}: {len(units):3d} units, QR test wrong on {err:3d}; "
          f"fraction judged QR {sum(said)}/{len(units)} = {sum(said) / len(units):.4f} (2^-omega = {2 ** -w:.4f})", flush=True)
print(f"  Q1 total: {tot_units} units, {tot_err} wrong  ({time.time() - t0:.0f}s)", flush=True)

print("Q2: closed-form oracle, 48-bit N; the reduction sees only N and oracle answers; 1000 samples per N")
def rand_prime(bits):
    while True:
        p = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(p):
            return p
for shape, label in ((0, "pq (balanced)"), (1, "p^2 q"), (2, "pqr")):
    good = tot = fp = fn = 0
    while tot < 100:
        if shape == 0:
            p, q = rand_prime(24), rand_prime(24)
            if p == q:
                continue
            fac = {p: 1, q: 1}
        elif shape == 1:
            p, q = rand_prime(16), rand_prime(16)
            if p == q:
                continue
            fac = {p: 2, q: 1}
        else:
            ps = {rand_prime(16) for _ in range(3)}
            if len(ps) < 3:
                continue
            fac = {p: 1 for p in ps}
        N = 1
        for p, e in fac.items():
            N *= p ** e
        O = closed_form_oracle(fac)
        ks = [random_prime_between(N + 2, 2 * N, rng) for _ in range(16)]
        rate, dec, e1, e2 = omega_test(N, O, ks, 1000, fac)
        w = len(fac)
        good += dec == ("omega<=2" if w <= 2 else "omega>=3"); tot += 1; fp += e1; fn += e2
    print(f"  {label:14s} omega decision correct {good}/{tot}; QR test wrong {fp + fn} times in {tot * 1000}", flush=True)
print(f"done in {time.time() - t0:.0f}s")
