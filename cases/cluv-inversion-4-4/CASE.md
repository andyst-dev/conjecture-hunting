# Inversion monotonicity for a family of permutation classes

**No counterexample for transitions from length 1 through length 12** (1 ≤ n ≤ 11 compared with n+1). The search checks all inversion counts and every distinct restriction in Conjecture 4.4 in this range. AI-assisted, unrefereed, 2026-12-02.

An inversion is a pair of positions in decreasing order. A classical pattern occurs when a subsequence has the indicated relative order. Start with B₀ = {213}. Form Bᵢ₊₁ by prepending to each pattern in Bᵢ one element of every possible rank, maintaining relative order. For every fixed i and inversion count k, Conjecture 4.4 predicts that the number of permutations avoiding 1324 and every pattern of Bᵢ never decreases as the length increases. The authors report computational support. A targeted search found no general resolution; the older unrestricted 1324 conjecture has extensive prior computational coverage. No claim of a computational record is made here. [Claesson, Linusson, Ulfarsson and Verkama, v2, §4 and §8](https://arxiv.org/pdf/2604.01143v2) · [Published unrestricted counts](https://akc.is/inv-mono/)

## Enumeration and coverage

A permutation avoids Bᵢ exactly when the suffix remaining after deleting its first i entries avoids 213. Indeed, any 213 starting later can be preceded by i earlier entries to realize a member of Bᵢ. For a word of length m this restriction disappears when i ≥ m−2 (and i ≥ 0). Thus for n versus n+1, the parameters 0 through n−1 cover all i.

The generator prepends a new value of zero-based rank v to a standardized 1324-avoiding suffix. It adds exactly v inversions. A new 1324 could only use v as its smallest element and a 213 in the suffix above it. It suffices to remember the largest bottom value of any existing 213, with −1 for an empty set. Prepending is allowed precisely when v exceeds this threshold. The largest old bottom then retains its rank. To find new 213 patterns starting at v, scan the suffix for an old value below v followed by a value at least v. The generator also tracks the minimum number of initial entries to delete to remove every 213. Counts by this minimum are accumulated to give each avoidance class.

The harness tested 66 adjacent-length/class comparisons, covering 1,991 integer inequalities for 0 ≤ k ≤ n(n−1)/2. Larger k give a zero left-hand count. Each search node has a unique parent obtained by deleting its first element. Arithmetic is exact.

## Independent checks and replay

- The unrestricted histograms at lengths 4 and 5 reproduce the author's published rows, totaling 23 and 103 permutations. The i=0 class has 42 permutations at length 5.
- A brute-force implementation constructs the actual forbidden patterns by left extension, enumerates all permutations through length 7, and compares **every histogram bin**. A separate test checks inclusion of the unrestricted boundary class at each transition.

From the repository root:

```sh
python -m unittest discover -s cases/cluv-inversion-4-4
python -m math_hunt replay cluv-inversion-4-4 cases/cluv-inversion-4-4/data/all-i-through-12.jsonl
```

[Saved search report](data/all-i-through-12.jsonl)
