# conjecture-hunting

This repository searches for counterexamples to mathematical conjectures, mostly from combinatorics preprints. Each case records the statement, the method used, and the scope of the result. Some searches use exact arithmetic throughout. Others use floating-point or heuristic screening and identify those limits in the case notes.

All work here is **AI-assisted and unrefereed**. See the [research protocol](CLAUDE.md).

## Where to start

- **Check a refutation.** The saved certificates cover 368 distinct Duhamel–Cazenave corpus IDs (364 in the rank–Randić sweep and four additional windmill entries). Equivalent formulas can have different IDs. A graph with 72 vertices has adjacency rank 72 and three times its Randić index equals 70.5. That single graph disproves entry 1128 in the Duhamel–Cazenave corpus. Entries 881 and 1140 encode a second inequality and share a separate refutation. Publication priority remains unverified. [Entry 1128](cases/cazenave-rank-randic-1128/CASE.md) · [Entries 881 and 1140](cases/cazenave-rank-randic-881/CASE.md)
- **Find a search to extend.** The Ooms search checked 7,938 spectra beyond Coll’s smaller-block bound. Zeng’s conjecture passed checks on 201,572 polynomial minors. Both results have finite coverage. Each write-up gives the exact range and replay command. [Ooms](cases/ooms-log-concavity/CASE.md) · [Zeng](cases/zeng-narayana-12-8/CASE.md)
- **Identify prior results.** The minimum-order counterexample to Cazenave’s spectral Conjecture 2 and the cop-win graph counts for orders 10 and 11 already appear in the literature. These cases reproduce the published results. [Spectral Conjecture 2](cases/cazenave-spectral/CASE.md) · [Cop-win counts](cases/copwin-count-a220840/CASE.md)

To test a conjecture on integers, spectra, polynomial matrices or graphs, start with the [general mathematical search harness](math_hunt/README.md). Use `python -m math_hunt list --all` to see which cases support run/replay and where each case documents its workflow. A new case supplies its own generator, mathematical check and reference examples.

To run a targeted corpus search, use the [rank–Randić search guide](scout/rank_randic/README.md). It includes a replay command, configurable graph sizes and an independent certificate checker.

## Cases

| Case | Source | Status |
|---|---|---|
| [Single-lamination polynomials on disks](cases/cluster-single-lamination/CASE.md) | arXiv:2508.04396v4, Conj. 1 | All arcs with at most 14 crossings pass, covering every polygon through 17 sides. Negative real roots for every strip with aligned endpoints. Other placements sampled through 192 sides. |
| [Boolean lattice order polytope](cases/boolean-lattice-roots/CASE.md) | arXiv:2504.05123v5, Conj. 6.9 | Exact coefficient and root checks for ranks 1–5. |
| [First Lee–Yang zero under graph covers](cases/watanabe-first-zero/CASE.md) | arXiv:2612.02542v1, Conj. 1 | Strict ordering certified for all pairs of marked couplings on four three-sheeted lifts of the cube and K₄,₄, with the remaining couplings fixed. |
| [Four additional Duhamel–Cazenave entries on windmills](cases/cazenave-windmills/CASE.md) | Spectral conjecture archive accompanying arXiv:2611.03879 | Entry 234066 fails on 38 vertices. Three radius bounds fail on a common 65-vertex graph. All 150 flagged entry/graph pairs certified. |
| [Duhamel–Cazenave, rank–Randić sweep](cases/cazenave-rank-randic-sweep/CASE.md) | Spectral conjecture archive accompanying arXiv:2611.03879 | 364 open-labelled source entries have certified counterexamples, including equivalent statements and three previously verified IDs. Entry 200574 fails on 824 vertices. |
| [BBFM, binary subsum numerators](cases/bbfm-binary-shape/CASE.md) | Ramanujan Journal 70, 46 (2026), Conjs. 6–7 | Unimodality holds for 2 ≤ n ≤ 1,024 and log-concavity for 6 ≤ n ≤ 1,024, checked exactly. |
| [Ballantine–Beck–Feigon–Maurischat, Conjecture 4](cases/bbfm-denominator-4/CASE.md) | arXiv:2605.10512v1 | No violation of denominator log-concavity for all 252 eligible n through 256. All 3,771,477 internal inequalities checked exactly. |
| [Thawinrak, Conjecture 1.2](cases/thawinrak-support/CASE.md) | arXiv:2611.35499v1 | All 3,084,852 integral rank functions on four labeled elements with singleton ranks at most 5 pass. |
| [BBFM, ordinary even numerator](cases/bbfm-even-numerator/CASE.md) | arXiv:2605.10512v1, Conj. 3 | Even-degree subsequences are unimodal for all n through 60. The full-degree convention already fails at n=2. |
| [Claesson et al., inversion monotonicity, Conjecture 4.4](cases/cluv-inversion-4-4/CASE.md) | arXiv:2604.01143v2 | All 1,991 inversion-count inequalities hold for adjacent lengths through 12 and every distinct restriction in this range. |
| [Eliahou–Fromentin, numerical semigroup depth](cases/eliahou-fromentin-depth/CASE.md) | arXiv:1811.10295, Conj. 5.6 and Remark 5.5 | All 445 comparisons through genus 30 pass. At exact depth five the strict inequality fails at genus 20 and holds at genus 21, the first conjectured genus. |
| [Zeng, Conjecture 12.8](cases/zeng-narayana-12-8/CASE.md) | arXiv:2610.28691v2 | 201,572 minors checked exactly across the four matrices, including every minor in the leading 9 × 9 blocks. All coefficients are nonnegative. |
| [Khan–Haidar, Conj. 7.6](cases/khan-haidar-7.6/CASE.md) | arXiv:2611.21670 | No counterexample in the classes searched; 2 resistance-regular graphs not among the paper's listed examples |
| [Costa–Luu–Wood–Yip, CDM](cases/cdm-alpha2/CASE.md) | arXiv:2512.17114 | No counterexample on ≤ 18 vertices, exhaustive (paper: ≤ 11); reduction to maximal triangle-free graphs |
| [Benedetti–Menara, Conj. 7.1](cases/benedetti-menara-7.1/CASE.md) | arXiv:2611.08071 | Proved for all m ≤ 8 by SAT, and r = 2 up to m = 12 exhaustively (paper: random tests only) |
| [Wild number of K_n, Conj. 6.1](cases/wild-number-kn/CASE.md) | arXiv:2610.22142 | No counterexample: exact SAT values reproduce n ≤ 11; sampled colourings up to n = 23 |
| [Z-polynomial, rank 4 (exploratory)](cases/z-polynomial-rank4/CASE.md) | PXY18 Conj. 5.1 | **Abandoned:** the general conjecture was already refuted by Eberhardt (arXiv:2609.20903, extended binary Golay matroid). Ours: closed-form rank-4 criterion; random rank-4/5 searches found nothing |
| [Z-polynomial, smaller counterexample](cases/z-small-counterexample/CASE.md) | Eberhardt arXiv:2609.20903 | G24 reproduced from scratch; no smaller counterexample in single-size paving matroids (rank ≤ 10, n ≤ 60), the Golay derivatives G(s,p) with s+p ≤ 5, QR/RM/Hamming codes, and all binary cyclic codes up to length 26 |
| [GMR inequality in small groups](cases/gmr-small-groups/CASE.md) | arXiv:2611.12776 (Q9.4) | No counterexample of order < 243 in the families searched (heuristic, calibrated on the paper's 243 witness) |
| [Notik, Singer rulers and chambers (§7)](cases/notik-singer-golomb/CASE.md) | arXiv:2611.22656 | Verified for every prime power m ≤ 131 (paper: m ≤ 103); chain reduction of the chamber LP |
| [Leake–Mohammadi Yekta, Question 1.7](cases/leake-yekta-q1.7/CASE.md) | arXiv:2609.39917 | No violation of the weighted log-concavity question on 3,471 small unimodular configurations (rank 2–5) and contingency tables up to 3×4 (float screen) |
| [Cherukupally, Conj. 3.4](cases/cherukupally-a-n/CASE.md) | arXiv:2603.17434 | No n with \|A(n)\| ≥ 4 up to 10^27, exhaustive (abstract: n < 10^15) |
| [Easlick, non-transitive dice, Conj. 1](cases/easlick-dice-conj1/CASE.md) | arXiv:2610.40321 | Proved for every n ≥ 7 (explicit cycles for n ≤ 60 plus a general block construction for n ≥ 49) under the reading the paper's evidence uses; unrefereed; the literal "a cycle of length n" reading fails at n = 7 |
| [Knor–Sedlar–Škrekovski, Problem 17 (interval index)](cases/kss-interval-index/CASE.md) | arXiv:2610.39966 | No counterexample: dumbbell D_n is the unique pendant-free maximiser for n = 9, 10 and Problem 17(a) holds for n ≤ 10, both exhaustive (paper: no computation). n = 8 has 9 extremal graphs, of which the paper names 3. Weak annealing screen up to n = 30 |
| [Tamura–Palacios–Petojević, A(T) ≤ A(P_n)](cases/tamura-asymmetry-trees/CASE.md) | arXiv:2610.05663 (Sec. 7) | No counterexample among all trees with n ≤ 21, exhaustive and exact (paper: no computation). A(T) equals the total transmission irregularity |
| [Cazenave, spectral conjectures (Conj. 2: λ₂ ≤ μ₁ − 2)](cases/cazenave-spectral/CASE.md) | arXiv:2611.03879 (Sec. 7) | **Refutation reproduced:** D(4,3) violates Conj. 2 by an exact certificate. Exhaustive floating-point screens reproduce the minimum order of 11 and uniqueness at that order established by [Wang and Zhu (2026)](https://hexagonmath.org/2611.01139v1). Conj. 1, 3–7: no counterexample in an annealing screen n = 10–20 |
| [Duhamel–Cazenave, corpus entry 1128](cases/cazenave-rank-randic-1128/CASE.md) | Spectral conjecture archive accompanying arXiv:2611.03879 | **Refuted:** attaching one leaf to each vertex of a clique violates rank(A) ≤ 3R for every clique size k ≥ 30. Exact verifier and 60-vertex witness. |
| [Duhamel–Cazenave, corpus entries 881 and 1140](cases/cazenave-rank-randic-881/CASE.md) | Spectral conjecture archive accompanying arXiv:2611.03879 | **Refuted:** the two entries encode rank(A) ≤ 4R. Exact witnesses on 368 and 420 vertices. The ratio rank(A)/R is unbounded even for connected bipartite graphs. |
| [Diko–Mazák, Conjecture 5](cases/diko-mazak-circulants/CASE.md) | arXiv:2611.41240v1 | Every connected degree-8 circulant of odd order through 25 has even-cycle decomposition index 5. Exact certificates for all 1,287 step sets. |
| [Cop-win graphs of orders 10 and 11 (OEIS A220840)](cases/copwin-count-a220840/CASE.md) | Baird et al. (2014), Table 1 and [Dochtermann et al. (2023), Table 1](https://github.com/Geometric-and-Combinatorial-Structures/Minimal-graphs-for-contractible-and-dismantlable-properties/blob/main/images/Table-1.png) | **Published counts reproduced:** two independent exact counters give a(10) = 2,258,314 and a(11) = 151,084,672, both published by Dochtermann et al. Baird et al. and OEIS give a(10) = 2,258,313 |
| [Ooms spectra, maximal-parabolic log-concavity](cases/ooms-log-concavity/CASE.md) | arXiv:2609.27153v1 | All 7,938 coprime pairs tested with smaller block 129–160, larger block at most four times as large, and signed remainder outside 0, ±1, ±2, ±3 satisfy strict internal log-concavity. |
| [Tree domination unimodality](cases/tree-domination-unimodality/CASE.md) | arXiv:2411.02288v1 | Exact search on small trees and asymmetric depth-four trees. |

## Reproduce a result

From the repository root, verify the graph counterexamples for entry 1128 in a Python 3 virtual environment.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install networkx numpy sympy python-flint
.venv/bin/python cases/cazenave-rank-randic-1128/verify_1128.py
```

For other cases, open the linked write-up for its working directory, dependencies, and verification command. Common Python packages are listed in [requirements.txt](requirements.txt). Some searches also require a SAT solver or compiled tools. The [scouting notes](scout/) record candidate selection and follow-up leads.
