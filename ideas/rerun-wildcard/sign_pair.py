# W1: the global sign of x -> x^k on Z/N is not a congruence function.
# All four N below are = 13 (mod 28); k = 103 is a prime = 3 (mod 4) exceeding every N.
# Expected signs: mu(N)*(-1/N) = -1, -1, +1, +1.  With k = 101 (= 1 mod 4) every sign is +1.
def sgn(perm):
    n = len(perm); seen = [0]*n; s = 1
    for i in range(n):
        if not seen[i]:
            j = i; L = 0
            while not seen[j]:
                seen[j] = 1; j = perm[j]; L += 1
            if L % 2 == 0: s = -s
    return s
for k in (101, 103):
    print(k, [(N, N % 28, sgn([pow(x, k, N) for x in range(N)])) for N in (13, 41, 69, 377)])
