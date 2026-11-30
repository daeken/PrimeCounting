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
