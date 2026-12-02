# Eliahou–Fromentin, depth-refined counts of numerical semigroups

**No counterexample through genus 30** to Conjecture 5.6 or the exact-depth-five conjecture in Remark 5.5. AI-assisted and unrefereed, 2026-12-02. A targeted search found no general resolution. The authors prove the depth-cap cases 2 and 3 and give counts for cap 3 through genus 60. The computation here includes every cap. Priority for its finite coverage is unverified. [Statements and appendix](https://arxiv.org/pdf/1811.10295)

A numerical semigroup contains zero, is closed under addition, and omits only finitely many nonnegative integers. The number of omissions is its genus g. Its multiplicity m is its least positive element, and its conductor c is the least integer such that every integer from c on belongs to it. Its depth q is the ceiling of c/m. Count the full semigroup of genus zero at depth zero.

Let C(g,d) count semigroups with q ≤ d, and E(g,d) count those with q = d. Conjecture 5.6 says C(g,d) ≥ C(g−1,d) + C(g−2,d) for g,d ≥ 2. Remark 5.5 predicts E(g,5) < E(g−1,5) + E(g−2,5) for g ≥ 21.

## Results

| Genus | Exact-depth-five count | Sum of two preceding counts | Comparison |
|---:|---:|---:|---|
| 20 | 1,085 | 1,079 | Strict upper bound fails outside the stated range |
| 21 | 1,750 | 1,755 | Passes by 5 |
| 30 | 105,640 | 110,736 | Passes by 5,096 |

The tree visits 14,396,338 semigroups in genera 0–30, including 5,646,773 at genus 30. There are 435 genus/cap comparisons and ten exact-depth comparisons. The cap saturates at g because c ≤ 2g: among the integers from zero through the largest gap F, at least one member of each pair summing to F must be a gap. Thus testing the cap g also covers all larger caps at that genus.

## Why the enumeration is exhaustive

The parent fills the largest gap. Its inverse removes an indecomposable positive element x larger than all existing gaps. Removing the multiplicity is possible in this tree only at an ordinary semigroup (all positive integers from m on). This child is ordinary again. Otherwise m is unchanged. Old indecomposables above x remain available. The only possible newly indecomposable y above x is x+m: any new one must have lost a decomposition x+s, and if s>m it still has the decomposition m+(y−m), since y−m>x. Membership bitsets test whether x+m still has a decomposition into two positive members. Every semigroup has a unique parent, so the depth histogram counts it once.

## Checks and replay

The controls reproduce the authors' depth-cap-three counts 11, 20, 33 at genera 5–7 and exact-depth-four counts 0, 1, 0 at genera 3–5. The depth-cap-three count at genus 30 also matches their appendix (4,863,266). A second implementation tests every possible set of g gaps in [1,2g−1] for g ≤ 10 directly for additive closure and agrees in every depth bin.

From the repository root, run `python -m unittest discover -s cases/eliahou-fromentin-depth` and `python -m math_hunt replay eliahou-fromentin-depth cases/eliahou-fromentin-depth/data/through-30.jsonl`. The target requires only the Python standard library. [Counts at every genus and depth](data/depth-counts.jsonl) · [Saved report](data/through-30.jsonl)
