"""E3. Fixed algebraic families cannot see semiprimality (Hilbert irreducibility).

For f(t, x) in Z[t, x] irreducible over Q(t), the set of integers t <= H at which f(t, x) becomes
reducible over Q has O(H^(1/2) log H) elements (S. D. Cohen 1981), and it is covered by finitely
many value sets of rational maps. Semiprimes up to H number about H log log H / log H. So no fixed
polynomial family can split on semiprimes and stay irreducible on primes, or track Omega through
its factorisation pattern. This script counts the reducible specialisations for a few families.

Usage: python3 e3_hilbert_thin.py
"""
import math

import flint

H = 200_000


def omega_sieve(H):
    Om = [0] * (H + 1)
    rem = list(range(H + 1))
    for p in range(2, H + 1):
        if rem[p] == p and Om[p] == 0:  # p prime
            for m in range(p, H + 1, p):
                while rem[m] % p == 0:
                    rem[m] //= p
                    Om[m] += 1
    return Om


FAMILIES = {
    "x^2 - N": lambda N: [-N, 0, 1],
    "x^3 - N": lambda N: [-N, 0, 0, 1],
    "x^2 + x - N": lambda N: [-N, 1, 1],
    "x^3 + N x + N": lambda N: [N, N, 0, 1],
    "x^4 + N": lambda N: [N, 0, 0, 0, 1],
    "x^5 + N x^2 + 1": lambda N: [1, 0, N, 0, 0, 1],
    "x^2 - (N+1) x + N": lambda N: [N, -(N + 1), 1],
}


def main():
    Om = omega_sieve(H)
    semis = sum(1 for n in range(2, H + 1) if Om[n] == 2)
    print(f"E3: N in [2, {H}], semiprimes (Omega = 2) in range: {semis}")
    print(f"{'family':>22} {'#reducible':>11} {'/sqrt(H)':>9} {'semiprimes among them':>22} {'primes among them':>18}")
    for name, coeffs in FAMILIES.items():
        red = sp = pr = 0
        examples = []
        for N in range(2, H + 1):
            poly = flint.fmpz_poly(coeffs(N))
            c, facs = poly.factor()
            if len(facs) > 1 or facs[0][1] > 1 or abs(int(c)) != 1:
                red += 1
                sp += Om[N] == 2
                pr += Om[N] == 1
                if len(examples) < 4:
                    examples.append(N)
        print(f"{name:>22} {red:>11} {red/math.sqrt(H):>9.2f} {sp:>22} {pr:>18}   e.g. {examples}")
    print("The last family is reducible over Q(t) itself: (x - 1)(x - N); its factors never involve p.")


if __name__ == "__main__":
    main()
