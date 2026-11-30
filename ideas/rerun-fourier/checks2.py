"""Root numbers of E_N: y^2 = x^3 + x^2 - N (F13) and the class-number 2-adic reduction (F4)."""
import cypari2, collections, random
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def omega(n):
    return len(pari.factor(n)[0])

def count_1mod4(n):
    return sum(1 for p in pari.factor(n)[0] if int(p) % 4 == 1)

# F13: w(E_N) * (-1)^omega(N) * (-1)^{#p|27N-4, p=1 mod 4} should depend only on N mod 2^k
def F13(lim=6000, k=6):
    table = collections.defaultdict(set)
    n = 0
    for N in range(3, lim, 2):
        E = pari.ellinit([0, 1, 0, 0, -N])
        w = int(pari.ellrootno(E))
        M = 27 * N - 4
        resid = w * (-1) ** omega(N) * (-1) ** count_1mod4(M)
        table[N % (2 ** k)].add(resid)
        n += 1
    clash = {r: s for r, s in table.items() if len(s) > 1}
    print(f"F13: {n} odd N; residual sign a function of N mod {2**k}? {'YES' if not clash else 'NO, clashes ' + str(list(clash)[:5])}")

# F13b: multiplier trick. Pick k with 27kN-4 prime, then w(E_kN) reveals omega(N) mod 2
def F13b(trials=300):
    random.seed(2)
    ok = tot = 0
    # learn residual sign table first (from F13, mod 64)
    tab = {}
    for N in range(3, 20000, 2):
        E = pari.ellinit([0, 1, 0, 0, -N]); w = int(pari.ellrootno(E))
        tab.setdefault(N % 64, w * (-1) ** omega(N) * (-1) ** count_1mod4(27 * N - 4))
    for _ in range(trials):
        N = random.randrange(10**5, 10**7) | 1
        for k in range(1, 400, 2):
            if pari.gcd(k, N) != 1: continue
            M = 27 * k * N - 4
            if pari.isprime(M): break
        kN = k * N
        E = pari.ellinit([0, 1, 0, 0, -kN]); w = int(pari.ellrootno(E))
        parity_pred = w * tab[kN % 64] * (-1 if M % 4 == 1 else 1) * (-1) ** omega(k)
        tot += 1; ok += parity_pred == (-1) ** omega(N)
    print(f"F13b: omega(N) mod 2 recovered from one root number after a prime-selecting multiplier: {ok}/{tot}")

# F4: for fundamental D = -N*m, v2(h(D)) == omega(N)+omega(m)-1 happens for some small m iff omega(N) <= 2
def v2(x):
    x = int(x); c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c

def F4(count=150):
    random.seed(3)
    res = {2: [0, 0], 3: [0, 0]}
    primes = [int(p) for p in pari.primes(400)][1:]
    def rand_prime(lo, hi):
        while True:
            p = random.randrange(lo, hi) | 1
            if pari.isprime(p): return p
    for w in (2, 3):
        for _ in range(count):
            N = 1
            for _ in range(w): N *= rand_prime(200, 3000)
            if not pari.issquarefree(N): continue
            hit = False
            for m in [1] + primes[:40]:
                if pari.gcd(m, N) != 1: continue
                D = -N * m
                if D % 4 != 1 and (D % 4 + 4) % 4 != 1: continue  # need D = 1 mod 4 for fundamental odd D
                if not pari.isfundamental(D): continue
                h = pari.qfbclassno(D)
                if v2(h) == omega(N) + omega(m) - 1: hit = True; break
            res[w][0] += hit; res[w][1] += 1
    print(f"F4: fraction with some m giving v2(h(-Nm)) = omega(Nm)-1: omega=2: {res[2][0]}/{res[2][1]}, omega=3: {res[3][0]}/{res[3][1]}")
    # sanity: genus theory 2-rank = omega(D)-1 for the D used
    bad = 0
    for N in range(15, 3000, 2):
        D = -N
        if D % 4 != 1 and (D + 4 * 10**6) % 4 != 1: continue
        if not pari.isfundamental(D): continue
        cyc = pari.quadclassunit(D)[1]
        r2 = sum(1 for c in cyc if int(c) % 2 == 0)
        bad += r2 != omega(N) - 1
    print(f"F4 genus theory r2(Cl(-N)) = omega(N)-1 on fundamental -N < 3000: mismatches {bad}")

if __name__ == "__main__":
    F13(); F13b(); F4()
