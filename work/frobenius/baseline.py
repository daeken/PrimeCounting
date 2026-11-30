"""Baseline (idea C1/#9): smooth-peel + primality + perfect-power.  Returns exact (omega, Omega) or None.
Primality here is sympy.isprime (BPSW; deterministic below 2^64) standing in for AKS -- same decision, faster."""
import random, sys
from math import gcd, log
from sympy import isprime, primerange, integer_nthroot
def make_peeler(B):
    primes = list(primerange(2, B + 1))
    P = 1
    # product tree
    xs = primes[:]
    while len(xs) > 1:
        xs = [xs[i] * xs[i+1] if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    P = xs[0]
    def count(N):
        w = W = 0
        C = N
        g = gcd(C, P)
        small = g
        # strip all B-smooth content
        sm = 1
        while g > 1:
            C //= g; sm *= g
            g = gcd(C, g)
        if sm > 1:
            # sm is B-smooth: factor it by trial division restricted to primes dividing gcd(N,P)
            g0 = gcd(N, P)
            for p in primes:
                if g0 == 1: break
                if g0 % p == 0:
                    g0 //= p; w += 1
                    while sm % p == 0: sm //= p; W += 1
        if C == 1: return (w, W)
        if isprime(C): return (w + 1, W + 1)
        for k in range(2, C.bit_length() + 1):
            rt, exact = integer_nthroot(C, k)
            if rt <= B: break
            if exact and isprime(rt): return (w + 1, W + k)
        return None   # composite cofactor with >= 2 distinct primes > B  (the hard core)
    return count
if __name__ == "__main__":
    random.seed(3)
    T = int(sys.argv[1])
    print("bits   B     u=logN/logB  resolved   e^gamma/u")
    for B in (10**3, 10**6):
        cnt = make_peeler(B)
        for bits in (32, 64, 128, 256, 512, 1024):
            ok = sum(cnt(random.getrandbits(bits) | (1 << (bits-1))) is not None for _ in range(T))
            u = bits * log(2) / log(B)
            print(bits, B, round(u, 1), round(ok / T, 3), round(min(1, 1.781 / u), 3))
