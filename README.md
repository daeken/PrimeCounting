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
- [`SYNTHESIS.md`](SYNTHESIS.md) — the current, audited account of what the project
  has and has not established.
- [`REVIEW_CHECKLIST.md`](REVIEW_CHECKLIST.md) — standing acceptance criteria and
  counterexamples every reviewer runs before a claim is labeled `[proved]`
  (`python3 audit/counterexamples.py`).
- `audit/` — the 2026-11-30 proof audit (dependency chains and verdicts) and the
  runnable counterexamples.

## For contributors (claim hygiene)

- Before labeling anything `[proved]`, run `python3 audit/counterexamples.py` and go
  through [`REVIEW_CHECKLIST.md`](REVIEW_CHECKLIST.md). In particular, keep "the
  information is present in this encoding" separate from "it can be extracted
  efficiently", and keep restricted-model results restricted.
- When a lemma fails, mark every claim that depends on it in the same change.

## For contributors (merge hygiene)

Concurrent merges into `main` can silently drop one another's commits. To avoid it:

- **Rebase (or merge) your branch onto the latest `main` before you merge it in,**
  and re-check that `main` still contains the other recently-merged work.
- **Never force-push `main`.** Resolve conflicts on your own branch, not by
  overwriting the trunk.
