# conjecture-hunting

These are computational attacks on recent, checkable conjectures, mostly from arXiv combinatorics preprints. Each one is done with exact arithmetic, after reproducing the paper's own values, with every attempt logged.

**Negative results are published too.** "No counterexample up to X" with a precise coverage table saves the next person from repeating the same search.

All work here is **AI-assisted and unrefereed**. The protocol every case follows is in [`CLAUDE.md`](CLAUDE.md).

## Cases

| Case | Source | Status |
|---|---|---|
| [Khan–Haidar, Conj. 7.6](cases/khan-haidar-7.6/CASE.md) | arXiv:2611.21670 | No counterexample in the classes searched; 2 resistance-regular graphs not among the paper's listed examples |
| [Costa–Luu–Wood–Yip, CDM](cases/cdm-alpha2/CASE.md) | arXiv:2512.17114 | No counterexample on ≤ 17 vertices, exhaustive (paper: ≤ 11); reduction to maximal triangle-free graphs |
| [Benedetti–Menara, Conj. 7.1](cases/benedetti-menara-7.1/CASE.md) | arXiv:2611.08071 | Proved for all m ≤ 8 by SAT, and r = 2 up to m = 12 exhaustively (paper: random tests only) |
| [Wild number of K_n, Conj. 6.1](cases/wild-number-kn/CASE.md) | arXiv:2610.22142 | No counterexample: exact SAT values reproduce n ≤ 11; sampled colourings up to n = 23 |
| [Z-polynomial, rank 4 (exploratory)](cases/z-polynomial-rank4/CASE.md) | PXY18 Conj. 5.1 | **Abandoned:** the general conjecture was already refuted by Eberhardt (arXiv:2609.20903, extended binary Golay matroid). Ours: closed-form rank-4 criterion; random rank-4/5 searches found nothing |
| [Z-polynomial, smaller counterexample](cases/z-small-counterexample/CASE.md) | Eberhardt arXiv:2609.20903 | G24 reproduced from scratch; no smaller counterexample in single-size paving matroids (rank ≤ 10, n ≤ 60), the Golay derivatives G(s,p) with s+p ≤ 5, QR/RM/Hamming codes, and all binary cyclic codes up to length 26 |
| [GMR inequality in small groups](cases/gmr-small-groups/CASE.md) | arXiv:2611.12776 (Q9.4) | No counterexample of order < 243 in the families searched (heuristic, calibrated on the paper's 243 witness) |
| [Notik, Singer rulers and chambers (§7)](cases/notik-singer-golomb/CASE.md) | arXiv:2611.22656 | Verified for m ≤ 113 and m = 121 (paper: m ≤ 103); chain reduction of the chamber LP |
| [Leake–Mohammadi Yekta, Question 1.7](cases/leake-yekta-q1.7/CASE.md) | arXiv:2609.39917 | No violation of the weighted log-concavity question on 3,471 small unimodular configurations (rank 2–5) and contingency tables up to 3×4 (float screen) |
| [Cherukupally, Conj. 3.4](cases/cherukupally-a-n/CASE.md) | arXiv:2603.17434 | No n with \|A(n)\| ≥ 4 up to 10^27, exhaustive (abstract: n < 10^15) |
| [Easlick, non-transitive dice, Conj. 1](cases/easlick-dice-conj1/CASE.md) | arXiv:2610.40321 | Proved for every n ≥ 7 (explicit cycles for n ≤ 60 plus a general block construction for n ≥ 49) under the reading the paper's evidence uses; unrefereed; the literal "a cycle of length n" reading fails at n = 7 |
| [Knor–Sedlar–Škrekovski, Problem 17 (interval index)](cases/kss-interval-index/CASE.md) | arXiv:2610.39966 | No counterexample: dumbbell D_n is the unique pendant-free maximiser for n = 9, 10 and Problem 17(a) holds for n ≤ 10, both exhaustive (paper: no computation). n = 8 has 9 extremal graphs, of which the paper names 3. Weak annealing screen up to n = 30 |
| [Tamura–Palacios–Petojević, A(T) ≤ A(P_n)](cases/tamura-asymmetry-trees/CASE.md) | arXiv:2610.05663 (Sec. 7) | No counterexample among all trees with n ≤ 21, exhaustive and exact (paper: no computation). A(T) equals the total transmission irregularity |
| [Cazenave, spectral conjectures (Conj. 2: λ₂ ≤ μ₁ − 2)](cases/cazenave-spectral/CASE.md) | arXiv:2611.03879 (Sec. 7) | **Refutation reproduced:** D(4,3) violates Conj. 2 by an exact certificate. Exhaustive floating-point screens reproduce the minimum order of 11 and uniqueness at that order established by [Wang and Zhu (2026)](https://hexagonmath.org/2611.01139v1). Conj. 1, 3–7: no counterexample in an annealing screen n = 10–20 |
| [Duhamel–Cazenave, corpus entry 1128](cases/cazenave-rank-randic-1128/CASE.md) | Spectral conjecture archive accompanying arXiv:2611.03879 | **Refuted:** attaching one leaf to each vertex of a clique violates rank(A) ≤ 3R for every clique size k ≥ 30. Exact verifier and 60-vertex witness. |
| [Cop-win graphs of orders 10 and 11 (OEIS A220840)](cases/copwin-count-a220840/CASE.md) | Baird et al. (2014), Table 1 and [Dochtermann et al. (2023), Table 1](https://github.com/Geometric-and-Combinatorial-Structures/Minimal-graphs-for-contractible-and-dismantlable-properties/blob/main/images/Table-1.png) | **Published counts reproduced:** two independent exact counters give a(10) = 2,258,314 and a(11) = 151,084,672, both published by Dochtermann et al. Baird et al. and OEIS give a(10) = 2,258,313 |

## Layout
```
CLAUDE.md      protocol (read this first)
TEMPLATE.md    case write-up template
cases/<slug>/  one self-contained folder per conjecture
shared/        code reused by several cases (filled lazily)
```

## Setup
```
pip install -r requirements.txt
cd cases/khan-haidar-7.6 && python3 validate.py
```
