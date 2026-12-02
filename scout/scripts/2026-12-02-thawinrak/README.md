# Screen of Thawinrak, Conjecture 1.2 (arXiv:2611.35499 v1), 2026-12-02

**Not a case.** The paper's worked examples could not be read (arXiv rate limit), so step 3 of the protocol (reproduce the paper's values) was not done. This is a screen only, kept so it can be rerun. Report: `scout/2026-12-02.md`.

Conjecture: for an integral polymatroid P ⊂ ℝⁿ (rank function f: monotone, submodular, integer, f(∅) = 0) let c_k = number of lattice points of P with exactly k positive coordinates. Then (c_k/C(n,k))² ≥ (c_{k−1}/C(n,k−1))(c_{k+1}/C(n,k+1)) for 1 ≤ k ≤ n−1, i.e. k(n−k)c_k² ≥ (k+1)(n−k+1)c_{k−1}c_{k+1}.

All counts are exact integers and the inequality is checked in integer (or Fraction) arithmetic.

| Script | What it does | Result (2026-12-02) |
|---|---|---|
| `poly.py` | polymatroid test, lattice-point count by support size, violation test | — |
| `exh3.py R` | every integral polymatroid on n = 3 with f(E) ≤ R | R = 9: 13,709 rank functions, no violation |
| `rand.py n trials seed` | random polymatroids (weighted coverage, concave of modular, truncations) | n = 4: 1,779; n = 5: 523; no violation |
| `climb.py n seed iters cap` | hill-climbing on min over k of LHS/RHS (k ≥ 1) | `logs/climb4b.log` (n = 4, cap 8), `logs/climb5.log` (n = 5, cap 4): minimum 1 (k = 1 equality, e.g. uniform matroids) |
| `climb2.py` | same, k ≥ 2 only | `logs/c2_4.log` (n = 4, cap 7), `logs/c2_5.log` (n = 5, cap 4): minimum exactly 1 at the box [0,2]⁴; closest non-trivial 1.018 |

Run from this directory, e.g. `python3 exh3.py 9`. The logs were produced before `rand.py` got its `__main__` guard. That change only removes some extra random trials that ran at import time, and does not affect the climbs (which use their own RNG).
