# PrimeCounting

Research project exploring approaches to **counting the prime factors of an
integer $N$** — the functions $\omega(N)$ (distinct primes) and $\Omega(N)$
(with multiplicity) — and the conjecture that such counting admits a
polynomial-time (in $\log N$) method.

## Layout

- `literature/` — the known-results map and novelty-checking reference.
  - [`literature/known.md`](literature/known.md) — landscape of what is already
    known: reductions, what is in P, quantum results, restricted-model lower
    bounds, and known dead-end approaches (including the analytic / Fourier /
    log-based ones). Used to classify new ideas as known / partially known /
    novel.
  - [`literature/triage.md`](literature/triage.md) — classification of the
    project's own ideas and barrier notes (known / partial / novel) against the
    map, with prior-art for each.
- `ideas/` — breadth-first idea dumps by lens (analytic, fourier, algebraic, …).
- `work/` — worked-out notes and experiments per thread (reciprocity, frobenius,
  hardness, classgroup, average-case, compressed-sensing, oracle-separation,
  real-arith, unified-barrier, …).

## For contributors (merge hygiene)

Concurrent merges into `main` can silently drop one another's commits. To avoid it:

- **Rebase (or merge) your branch onto the latest `main` before you merge it in,**
  and re-check that `main` still contains the other recently-merged work.
- **Never force-push `main`.** Resolve conflicts on your own branch, not by
  overwriting the trunk.
