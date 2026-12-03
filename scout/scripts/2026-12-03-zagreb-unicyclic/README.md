# Second Zagreb spectral radius of unicyclic graphs (scout screen, 2026-12-03)

AI-assisted, unrefereed. This is a floating-point screen, not a case.

## Source
A. Jiang, X. Zuo, G. Wang, A. Jahanbani, *A Degree-Based Spectral Radius Conjecture Refuted: The Second Zagreb Matrix of Unicyclic Graphs*, MATCH Commun. Math. Comput. Chem. 97(2) (2027) 733–736. We read the PDF on match.pmf.kg.ac.rs on 2026-12-03.

- The second Zagreb matrix has entry d_i·d_j for every edge ij and 0 elsewhere; ρ is its largest eigenvalue.
- The paper refutes the upper bound ρ(G) ≤ ρ(S₃⁺) for unicyclic G, an earlier MATCH conjecture of Mei–Fu–Miao–Gao. It reports exhaustive computations for n = 5–11.
- It conjectures that the unique maximiser for n ≥ 5 is G*_n: a triangle carrying (⌊(n−3)/2⌋, ⌈(n−3)/2⌉, 0) pendant leaves on its three vertices, except (1,1,1) at n = 6.

## Reproduction (paper value / our value)
| n | paper max ρ | ours | maximiser cycle degrees (ours) |
|---|---|---|---|
| 5 | 14.562 | 14.562306 | [2,3,3] = (1,1,0) |
| 6 | 18.487 | 18.486833 | [3,3,3] = (1,1,1) |
| 7 | 22.967 | 22.966630 | [2,4,4] |
| 8 | 27.797 | 27.796785 | [2,4,5] |
| 9 | 33.267 | 33.266560 | [2,5,5] |
| 10 | 39.036 | 39.036133 | [2,5,6] |
| 11 | 45.495 | 45.495454 | [2,6,6] |

## Coverage
All unicyclic graphs from `geng -cq n n:n` for 5 ≤ n ≤ 17. The counts match OEIS A001429, ending with 880,840 graphs at n = 17. The maximiser is G*_n at every order and the gap to the runner-up grows; see `z2_log.txt`. **No counterexample.** These are float values only, with no exact certificate.

## Status note
The scout report of 2026-12-01 records that Wang–Wang (arXiv:2611.05057) determine the unique maximiser of the second Zagreb spectral radius for unicyclic graphs (their Thm 1.1, which settles results of Shen–Shan and Jiang et al.). If that reading is right, this conjecture is already proved. We could not re-read 2611.05057 today because arXiv rate-limited every fetch.
