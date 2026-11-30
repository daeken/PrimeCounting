"""
SOS / Lasserre degree for semiprimality and compositeness, via a bit-level
multiplication encoding.

We encode a claimed factorization of N with boolean bit-variables and ask the
Lasserre (moment-SOS) hierarchy at degree 2d whether a *pseudo-expectation*
exists.  Infeasibility of the degree-2d moment SDP  <=>  a degree-2d SOS /
Positivstellensatz refutation of "N has such a factorization".

Two systems:

  COMPOSITE:   u*v = N,  u>=2, v>=2        (feasible  <=> N composite)
      refutable  <=> N prime.

  THREE:       a*b*c = N, a>=2,b>=2,c>=2   (feasible  <=> Omega(N) >= 3)
      refutable  <=> Omega(N) <= 2   (N is 1, prime, or semiprime).

Boolean variables x_i with x_i^2 = x_i are handled by indexing all moments by
*multilinear* monomials (subsets of variable indices); union of index sets
performs the x_i^2 = x_i reduction automatically (standard boolean Lasserre).
"""
import itertools, math, time
import numpy as np
import cvxpy as cp
from math import isqrt


# ---------- monomial (subset) bookkeeping ----------

def subsets_upto(nvars, maxdeg):
    """All subsets of {0..nvars-1} of size <= maxdeg, as sorted tuples."""
    out = []
    for k in range(maxdeg + 1):
        out.extend(itertools.combinations(range(nvars), k))
    return out


class Block:
    """A block of bit-variables representing an integer  val = sum 2^i x_i."""
    def __init__(self, start, nbits):
        self.idx = list(range(start, start + nbits))      # variable indices
        self.w = [1 << i for i in range(nbits)]           # weights 2^i
        self.nbits = nbits


def build_blocks(bitlens):
    blocks, start = [], 0
    for nb in bitlens:
        blocks.append(Block(start, nb))
        start += nb
    return blocks, start


# ---------- the moment SDP ----------

def solve_lasserre(nvars, blocks, N, twod, verbose=False):
    """
    Try to build a degree-`twod` pseudo-expectation for  (prod_of_blocks) = N,
    each block value >= 2.  Returns (refuted: bool, status, build_s, solve_s).

    refuted == True  <=>  no pseudo-expectation (SDP infeasible)
                     <=>  degree-`twod` SOS refutes feasibility.
    """
    d = twod // 2
    t0 = time.time()

    # moment variables: one scalar per multilinear monomial up to degree twod
    all_mons = subsets_upto(nvars, twod)
    mon_id = {m: i for i, m in enumerate(all_mons)}
    y = cp.Variable(len(all_mons))

    def mref(s):
        """moment of multilinear monomial given by iterable of indices (a set)."""
        key = tuple(sorted(set(s)))
        return y[mon_id[key]]

    cons = [y[mon_id[()]] == 1]          # Ẽ[1] = 1

    # --- moment matrix M_d : indexed by monomials of degree <= d ---
    basis = subsets_upto(nvars, d)
    B = len(basis)
    M = []
    for i in range(B):
        row = []
        si = set(basis[i])
        for j in range(B):
            row.append(mref(si | set(basis[j])))
        M.append(row)
    M = cp.bmat(M)
    cons.append(M >> 0)

    # --- localizing matrices for each inequality  g = val - 2 >= 0 ---
    # M_{d-1}(g) indexed by monomials of degree <= d-1
    if d >= 1:
        locbasis = subsets_upto(nvars, d - 1)
        L = len(locbasis)
        for blk in blocks:
            Lg = []
            for i in range(L):
                row = []
                si = set(locbasis[i])
                for j in range(L):
                    st = si | set(locbasis[j])
                    # g = sum_k w_k x_k - 2
                    expr = sum(w * mref(st | {k}) for k, w in zip(blk.idx, blk.w)) \
                           - 2 * mref(st)
                    row.append(expr)
                Lg.append(row)
            cons.append(cp.bmat(Lg) >> 0)

    # --- ideal constraints:  Ẽ[(prod - N) * x^W] = 0  for |W| <= twod - nblocks ---
    # prod of blocks is a multilinear polynomial; expand its terms once.
    # term = (tuple of chosen indices, product of weights)
    prod_terms = [((), 1)]
    for blk in blocks:
        new = []
        for (idxs, coef) in prod_terms:
            for k, w in zip(blk.idx, blk.w):
                new.append((idxs + (k,), coef * w))
        prod_terms = new
    nblocks = len(blocks)
    # W ranges over monomials with |W| + nblocks <= twod  (so the top term stays in range)
    for W in subsets_upto(nvars, max(0, twod - nblocks)):
        sW = set(W)
        expr = 0
        for (idxs, coef) in prod_terms:
            expr = expr + coef * mref(sW | set(idxs))
        expr = expr - N * mref(sW)
        cons.append(expr == 0)

    build_s = time.time() - t0

    prob = cp.Problem(cp.Minimize(0), cons)
    t1 = time.time()
    status = None
    for solver, kw in [(cp.CLARABEL, {}), (cp.SCS, dict(eps=1e-7, max_iters=50000))]:
        try:
            prob.solve(solver=solver, verbose=False, **kw)
            status = prob.status
        except Exception as e:
            status = f"solver-error:{e}"
            continue
        # CLARABEL gives clean infeasible certs; trust a definite verdict
        if status in ("infeasible", "optimal"):
            break
    solve_s = time.time() - t1

    refuted = status in ("infeasible", "infeasible_inaccurate")
    if verbose:
        print(f"    N={N} 2d={twod} nvars={nvars} B={B} #mom={len(all_mons)} "
              f"status={status} refuted={refuted} build={build_s:.2f}s solve={solve_s:.2f}s")
    # extract the degree-1 pseudo-moments (pseudo-marginals) when feasible
    pseudo = None
    if status == "optimal":
        yv = y.value
        pseudo = {"blocks": []}
        for bi, blk in enumerate(blocks):
            bits = [float(yv[mon_id[(k,)]]) for k in blk.idx]          # Ẽ[x_k]
            exp_val = sum(w * b for w, b in zip(blk.w, bits))          # Ẽ[value]
            pseudo["blocks"].append({"bit_marginals": bits, "exp_value": exp_val})
    return refuted, status, build_s, solve_s, pseudo


# ---------- experiment drivers ----------

def composite_system(N):
    """blocks for u*v=N, balanced-ish: u up to isqrt(N), v up to N//2."""
    a = max(2, isqrt(N).bit_length())
    b = max(2, (N // 2).bit_length())
    blocks, nvars = build_blocks([a, b])
    return blocks, nvars

def three_system(N, bitlens=None):
    """blocks for a*b*c=N."""
    if bitlens is None:
        # allow each factor up to ~ N/4 worst case is huge; use balanced thirds
        t = max(2, math.ceil(N.bit_length() / 3) + 1)
        bitlens = [t, t, t]
    blocks, nvars = build_blocks(bitlens)
    return blocks, nvars


def min_refute_degree(nvars, blocks, N, max_twod=6, matrix_cap=700, verbose=False):
    """Smallest even degree that refutes; None if none up to max_twod (or skipped)."""
    d = max_twod // 2
    Bsize = len(subsets_upto(nvars, d))
    for twod in range(2, max_twod + 1, 2):
        dd = twod // 2
        if len(subsets_upto(nvars, dd)) > matrix_cap:
            return (">cap", f"matrix {len(subsets_upto(nvars,dd))}>{matrix_cap}")
        r, st, bs, ss, _ = solve_lasserre(nvars, blocks, N, twod, verbose=verbose)
        if r:
            return (twod, st)
    return (None, "not refuted up to %d" % max_twod)


if __name__ == "__main__":
    # CLI: python sos_degree.py <system> <N> <twod> [bitlens csv]
    # Each instance runs in its own process so the shared memory limit can't accumulate.
    import sys
    system = sys.argv[1]            # 'composite' or 'three'
    N = int(sys.argv[2])
    twod = int(sys.argv[3])
    if system == "composite":
        blocks, nv = composite_system(N)
    elif system == "three":
        bitlens = None
        if len(sys.argv) > 4 and sys.argv[4] and not sys.argv[4].startswith("--"):
            bitlens = [int(x) for x in sys.argv[4].split(",")]
        blocks, nv = three_system(N, bitlens)
    else:
        raise SystemExit("unknown system")
    d = twod // 2
    Bsize = len(subsets_upto(nv, d))
    if Bsize > 700:
        print(f"RESULT system={system} N={N} 2d={twod} nvars={nv} B={Bsize} "
              f"refuted=SKIP status=matrix-too-big")
        raise SystemExit
    r, st, bs, ss, pseudo = solve_lasserre(nv, blocks, N, twod)
    print(f"RESULT system={system} N={N} 2d={twod} nvars={nv} B={Bsize} "
          f"refuted={r} status={st} solve={ss:.2f}s")
    if "--dump" in sys.argv and pseudo is not None:
        print(f"PSEUDO-EXPECTATION (degree-{twod} 'ghost factorization' of N={N}):")
        for bi, b in enumerate(pseudo["blocks"]):
            marg = ", ".join(f"{m:+.3f}" for m in b["bit_marginals"])
            print(f"  block {bi}: Ẽ[value]={b['exp_value']:.4f}   bit pseudo-marginals Ẽ[x_i]=[{marg}]")
        prod = 1.0
        for b in pseudo["blocks"]:
            prod *= b["exp_value"]
        print(f"  product of Ẽ[value] (NOT equal to Ẽ[product]) = {prod:.3f};  target N={N}")
