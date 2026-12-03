# Real zeros for the Boolean lattice order polytope

**Status.** All five ranks 1 through 5 pass. AI-assisted, unrefereed, 2026-12-03.

B_n consists of the subsets of an n-element set ordered by inclusion. Its order polytope has dimension d = 2^n. Conjecture 6.9 asks if every zero of its Ehrhart numerator h* is real for every n. The corresponding journal conjecture is numbered 6.8. The paragraph posing the conjecture gives no computational bound. Priority for the finite values below has not been established. [arXiv v5, §6](https://arxiv.org/pdf/2504.05123v5#page=34) · [Journal version](https://doi.org/10.1016/j.ejc.2025.104304)

| Rank | Degree | Distinct negative roots | Sum of coefficients |
|---|---:|---:|---:|
| 1 | 0 | 0 | 1 |
| 2 | 1 | 1 | 2 |
| 3 | 4 | 4 | 48 |
| 4 | 11 | 11 | 1,680,384 |
| 5 | 26 | 26 | 14,807,804,035,657,359,360 |

The first algorithm accumulates linear extensions by number of descents, which gives h* under the natural labeling by subset bitmask. An ideal and its last-added label determine whether appending an available element creates a descent. Rational root isolation in SymPy counts all real zeros with multiplicity. The stored intervals use endpoint pairs and multiplicity, with equal endpoints for rational roots. [Polynomials and root intervals](data/polynomials.json)

The independent computation counts lattice points in k times the order polytope for k=0,…,d via weak chains of k ideals. Each subset-sum transform performs one chain step. Processing labels from smaller to larger ensures all intermediates between two comparable ideals are themselves ideals when adding the missing elements in that order. Multiplication of the Ehrhart series by (1−t)^(d+1) then gives the coefficients of h*. The two algorithms agree coefficient by coefficient and the totals reproduce the tabulated linear-extension counts. [A046873](https://oeis.org/A046873/b046873.txt)

```sh
.venv/bin/python -m unittest discover -s cases/boolean-lattice-roots
.venv/bin/python -m math_hunt replay boolean-lattice-roots cases/boolean-lattice-roots/data/through-5.jsonl
```
