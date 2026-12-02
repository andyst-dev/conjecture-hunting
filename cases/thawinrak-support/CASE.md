# Thawinrak, support enumerators of integral polymatroids (Conjecture 1.2)

**No counterexample for four labeled elements with every singleton rank ≤ 5.** All 3,084,852 rank functions in this finite domain were checked exactly, including degeneracies. AI-assisted, unrefereed, 2026-12-02.

For a normalized, monotone, integer-valued submodular rank function f on the subsets of [n], take the nonnegative integer vectors x with x(S) ≤ f(S) for every subset S. Let cₖ count those vectors with exactly k positive coordinates. Thawinrak conjectures that cₖ/binom(n,k) is log-concave. The paper proves special cases including sums of coordinate simplices; a targeted search found no general resolution. [Conjecture 1.2 and partial results](https://arxiv.org/html/2611.35499v1)

The generator assigns each subset rank after all its proper subsets. Its lower bound is the maximum immediate-predecessor rank. Every pair of distinct immediate predecessors p,q gives the upper bound f(p)+f(q)−f(p∩q). These are exactly the elementary submodularity inequalities, equivalent to diminishing marginal returns, and the lower bounds impose monotonicity. Every legal labeled rank function is reached exactly once. The checker intersects precomputed sets of integer points for the fifteen subset inequalities and counts points by support size. It checks k(4−k)cₖ² ≥ (k+1)(5−k)cₖ₋₁cₖ₊₁ for k=1,2,3.

Example 5.9 in the paper gives (1,9,24,16,1). The checker reproduces all five counts from the four defining simplices. Tests also compare against the earlier point-by-point counter on a fixed random sample and independently enumerate the singleton-bound-one class from matroid independent sets. The [cap-three run](data/singletons-3.jsonl) covers 34,521 functions; these are included in the [cap-five run](data/singletons-5.jsonl). The [original scouting record](../../scout/scripts/2026-12-02-thawinrak/README.md) documents earlier, narrower checks.

From the repository root run `python -m unittest discover -s cases/thawinrak-support` and `python -m math_hunt replay thawinrak-support cases/thawinrak-support/data/singletons-5.jsonl`.
