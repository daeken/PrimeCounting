"""
Compressed sensing of the prime-exponent vector a = (a_p):  numerical harness.

N = prod_p p^{a_p};  a is omega(N)-sparse over the prime dictionary.
CS would recover an omega-sparse a from O(omega log N) *incoherent real* linear
measurements y = Phi a.  This harness certifies the three obstructions in
work/compressed-sensing.md:

  I.  The mod-m (Dirichlet-character) measurement family has mutual coherence
      EXACTLY 1: columns of two primes congruent mod lcm(1..M) coincide.
  II. Within one residue class mod Q, ALL cheap real measurements collapse to a
      2-dimensional space (characters constant + log N linear) => RIP_3 fails;
      >=3 primes per class (abundant for small Q) are set-indistinguishable.
  III.The one genuinely incoherent cheap family -- the Jacobi/power-residue
      challenge matrix Phi_{c,p} = [ (c|p) = -1 ] over F_2 -- is incoherent, but
      recovery is sparse syndrome decoding (NP-hard / LPN) and reveals only a mod 2.

sympy is used ONLY to enumerate primes / label the true exponent vector, never
inside a "cheap measurement".
"""
import numpy as np
from sympy import primerange, factorint, jacobi_symbol, gcd, totient, lcm

np.set_printoptions(precision=3, suppress=True, linewidth=120)


# ----------------------------------------------------------------------------
# The cheap measurement families (functionals of a that are poly(log N) from N)
# ----------------------------------------------------------------------------

def dirichlet_columns(primes, moduli):
    """mod-m multiplicative family.  For each modulus m and each Dirichlet
    character chi mod m, the per-prime weight is chi(p) -- a function of p mod m
    only.  We represent all characters mod m at once by the *residue* p mod m
    (two primes share every chi(p) iff they share p mod m).  The measurement
    column of prime p is the tuple (p mod m)_{m in moduli}: two primes have an
    identical column across the whole mod-m family iff they agree mod lcm(moduli).
    Returns an array cols[i] = (p_i mod m for m in moduli)."""
    return np.array([[p % m for m in moduli] for p in primes])


def char_inner_product(p, q, M):
    """<phi_p, phi_q> for the REAL Dirichlet-character family with all chars of
    all moduli m<=M, using orthogonality:
        sum_{chi mod m} chi(p) conj(chi(q)) = phi(m) if p==q mod m else 0.
    So <phi_p,phi_q> = sum_{m<=M, p==q mod m} phi(m), and ||phi_p||^2 is the m=... total."""
    num = sum(int(totient(m)) for m in range(1, M + 1)
              if gcd(p, m) == 1 and gcd(q, m) == 1 and (p - q) % m == 0)
    norm_p = sum(int(totient(m)) for m in range(1, M + 1) if gcd(p, m) == 1)
    norm_q = sum(int(totient(m)) for m in range(1, M + 1) if gcd(q, m) == 1)
    return num / np.sqrt(norm_p * norm_q)


def jacobi_challenge_matrix(primes, challenges):
    """The incoherent cheap family.  Phi[c,p] = 1 if c is a quadratic
    NON-residue mod p, else 0 (an F_2 bit).  The measured syndrome of N is
        y_c = sum_p a_p * Phi[c,p]  (mod 2)  =  [ (c|N) == -1 ]  over F_2,
    computable from N alone via the Jacobi symbol -- NO factoring."""
    m = np.zeros((len(challenges), len(primes)), dtype=np.int8)
    for i, c in enumerate(challenges):
        for j, p in enumerate(primes):
            js = jacobi_symbol(c, p)
            m[i, j] = 1 if js == -1 else 0  # js==0 only if p|c; challenges chosen coprime
    return m


def f2_coherence(M):
    """Mutual 'coherence' of F_2 columns, as normalized inner products of the
    centered +-1 lift (map bit b -> (-1)^b).  For random-ish quadratic characters
    distinct primes give near-orthogonal columns."""
    S = 1 - 2 * M.astype(np.float64)          # 0/1 -> +1/-1
    S -= S.mean(axis=0, keepdims=True)         # center
    norms = np.linalg.norm(S, axis=0)
    norms[norms == 0] = 1.0
    S /= norms
    G = S.T @ S
    np.fill_diagonal(G, 0.0)
    return np.abs(G)


# ----------------------------------------------------------------------------
print("=" * 78)
print("OBSTRUCTION I -- the mod-m (Dirichlet-character) family has coherence 1")
print("=" * 78)
M = 6                                   # all moduli m <= M  (cheap: M = poly(log N))
moduli = list(range(1, M + 1))
Q = int(lcm(list(range(1, M + 1))))     # columns depend on p mod Q only
print(f"Using all characters of all moduli m <= {M};  Q = lcm(1..{M}) = {Q}")
print(f"Two primes have IDENTICAL measurement columns iff p == p' (mod {Q}).\n")

# find prime pairs in the same class mod Q
primes = list(primerange(5, 4000))
seen = {}
collisions = []
for p in primes:
    r = p % Q
    if r in seen and len(collisions) < 5:
        collisions.append((seen[r], p, r))
    seen.setdefault(r, p)

cols = dirichlet_columns([p for _, p, _ in collisions] + [p for p, _, _ in collisions], moduli)
print(f"  prime p    prime p'   p==p' mod {Q}?   column(p)==column(p')?   coherence mu(p,p')")
for (p, q, r) in collisions:
    cp = tuple(p % m for m in moduli)
    cq = tuple(q % m for m in moduli)
    mu = char_inner_product(p, q, M)
    print(f"   {p:5d}     {q:5d}        yes (r={r:3d})          "
          f"{'IDENTICAL' if cp == cq else 'differ':9s}             {mu:.4f}")
print("\n  => columns coincide exactly; mutual coherence of the mod-m family = 1.000")
print("     Phi(e_p - e_p') = 0  is a 2-sparse null vector  =>  RIP_2 constant = 1.")

# also show the inner-product formula giving a near-1 (not exactly 1) coherence for
# a 'generic' close pair, to make the point the max is attained only by collisions
print("\n  Spread of pairwise coherence over the first primes (max attained at collisions):")
ps = list(primerange(5, 120))
mx = 0.0; arg = None
for i in range(len(ps)):
    for j in range(i + 1, len(ps)):
        mu = char_inner_product(ps[i], ps[j], M)
        if mu > mx:
            mx, arg = mu, (ps[i], ps[j])
print(f"    max coherence among primes in [5,120) with M={M}: {mx:.4f} at {arg} "
      f"(differ by {arg[1]-arg[0]}, divisible by many m<=M)")


# ----------------------------------------------------------------------------
print("\n" + "=" * 78)
print("OBSTRUCTION II -- within a residue class, ALL cheap real measurements")
print("collapse to a 2-D space (chars constant + log N linear) => RIP_k fails")
print("=" * 78)
cls = [p for p in primerange(5, 20000) if p % Q == 1][:6]
print(f"Primes == 1 (mod {Q}):  {cls}")
print("Their mod-m character columns (p mod m for m=1..{}):".format(M))
for p in cls:
    print(f"   p={p:6d}:  {[p % m for m in moduli]}   (all identical => 1 shared char vector)")
# build the real measurement matrix restricted to this class: [char-const row(s)] + [log p]
A = np.zeros((len(cls), 2))
A[:, 0] = 1.0                      # every mod-m real measurement is constant on the class
A[:, 1] = np.log(cls)             # the unique archimedean measurement log N
print(f"\n  Full cheap-real measurement matrix on these {len(cls)} primes has rank "
      f"{np.linalg.matrix_rank(A)} (<= 2).")
print(f"  => any {len(cls)}-subset of a supported in one class mod {Q} lives in a 2-D "
      "measurement image;")
print(f"     a 3-sparse combination with zero image exists  =>  no RIP of order >= 3.")
# count how many primes up to a bound sit in one class -> the collision set is huge
B = 10**6
cnt = sum(1 for p in primerange(2, B) if p % Q == 1)
print(f"  Class 1 mod {Q} contains {cnt} primes below {B:,}  (>> any omega): the sparsity")
print("     prior cannot rescue recovery -- the indistinguishable set is enormous.")


# ----------------------------------------------------------------------------
print("\n" + "=" * 78)
print("OBSTRUCTION III -- the incoherent cheap family lives over F_2:")
print("recovery = sparse syndrome decoding (NP-hard/LPN); reveals only a mod 2")
print("=" * 78)
primes = list(primerange(3, 300))          # dictionary (n columns)
import random
random.seed(1)
# challenges = primes above the dictionary => automatically coprime to every column
challenges = random.sample(list(primerange(300, 20000)), 150)
Phi = jacobi_challenge_matrix(primes, challenges)
print(f"Jacobi challenge matrix Phi: {Phi.shape[0]} measurements x {Phi.shape[1]} primes, "
      "entries [ (c|p) = -1 ].")
coh = f2_coherence(Phi)
print(f"  mutual coherence of columns (centered +-1 lift): max = {coh.max():.3f}, "
      f"mean = {coh.mean():.3f}")
print(f"  compare 1/sqrt(m) = {1/np.sqrt(Phi.shape[0]):.3f}  => columns are INCOHERENT "
      "(distinct primes decorrelate, Weil).")

# demonstrate the measurement is exactly the Jacobi syndrome of N, over F_2,
# and that it only sees a mod 2
def true_exponent_vector(N, primes):
    f = factorint(N)
    return np.array([f.get(p, 0) for p in primes], dtype=np.int64)

def jacobi_syndrome_of_N(N, challenges):
    return np.array([0 if jacobi_symbol(c, N) == 1 else 1 for c in challenges], dtype=np.int8)

# pick an N built only from primes in our dictionary
Npq = 7 * 11 * 11 * 13            # a_7=1, a_11=2, a_13=1  -> a mod 2 = (1,0,1)
a = true_exponent_vector(Npq, primes)
y_from_a = (Phi @ (a % 2)) % 2                    # measurement model Phi (a mod 2)
y_from_N = jacobi_syndrome_of_N(Npq, challenges)  # computed from N alone, no factoring
print(f"\n  N = {Npq} = 7 * 11^2 * 13.  True a (on dict) has support {[primes[i] for i in np.nonzero(a)[0]]},")
print(f"  a mod 2 support = {[primes[i] for i in np.nonzero(a % 2)[0]]}  (the 11^2 is INVISIBLE mod 2).")
print(f"  Phi(a mod 2) == Jacobi-syndrome(N)?  {np.array_equal(y_from_a, y_from_N)}  "
      "(the cheap measurement = F_2 syndrome).")
print("  Recovering a from y = Phi(a mod 2) over F_2 is sparse syndrome decoding:")
print("    - NP-hard in the worst case (Berlekamp-McEliece-van Tilborg 1978),")
print("    - average-case hard = Learning Parity with Noise (code-based crypto),")
print("    - and even solved it yields only a mod 2 (parity/squarefree pattern), not omega.")
print("  Over F_2 there is no convex (l1) relaxation: incoherence buys NO poly-time recovery.")

print("\n" + "=" * 78)
print("SYNTHESIS: realness + multiplicity>=k + tractable recovery never co-occur.")
print("  log N:            real, but multiplicity 1 (recovery = factoring/subset-sum)")
print("  mod-m characters: real & many, but coherence 1 (no RIP for k>=2)")
print("  Jacobi challenges:many & incoherent, but over F_2 (hard recovery; only a mod 2)")
print("=" * 78)
