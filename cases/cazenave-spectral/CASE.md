# Cazenave, spectral graph theory conjectures: λ₂ ≤ μ₁ − 2 (arXiv:2611.03879, Conjecture 2)

**Status:** refuted (Conjecture 2), reproducing Wang and Zhu. Our exact certificate verifies that D(4,3) violates the conjecture. Our exhaustive floating-point screens reproduce its minimum order of 11 and uniqueness at that order up to isomorphism, which Wang and Zhu established by exact computation. Conjectures 1, 3–7 of the same section: no counterexample in a float annealing screen (n = 10–20). [Wang and Zhu (2026), Theorems 1 and 5](https://hexagonmath.org/pdf/2611.01139v1)
**Date:** 2026-12-01 · **Tools:** Python 3, numpy, networkx, python-flint, sympy · **AI-assisted (Claude), unrefereed**

## Statement
Source: T. Cazenave, *Lemmas and Conjectures in Spectral Graph Theory*, arXiv:2611.03879. The full text was read on 2026-12-01 through a fetcher; no version line was shown, so we treat it as v1. The conjectures come from the automatically generated corpus of Duhamel–Cazenave (AAAI 2026 workshop, "Spectral Graph Theory Conjecture Generation") and survived the paper's refutation pipeline.

Conventions (Section 1 of the paper): G is a connected simple graph with n ≥ 2 vertices and m edges. A is the adjacency matrix, with eigenvalues λ₁ ≥ λ₂ ≥ … ≥ λₙ "counted with multiplicity", and rank rk(A). L = D − A is the Laplacian, with eigenvalues μ₁ ≥ μ₂ ≥ … ≥ μₙ = 0 (so μ₁ is the Laplacian spectral radius and μ₂ the *second largest* Laplacian eigenvalue, not the algebraic connectivity). R = Σ_{uv∈E} (d_u d_v)^(−1/2) is the Randić index; rad and diam are the radius and diameter.

Section 7 ("most interesting unrefuted conjectures"), formulas as printed:
- Conj. 1 (#643): R ≥ λ₂ + 1. (Proved for bipartite graphs, Thm 31.)
- **Conj. 2 (#20829): λ₂ ≤ μ₁ − 2.** "It is asymptotically tight on paths (λ₂ → 2, μ₁ → 4)."
- Conj. 3 (#501193): 2R ≤ rk(A)·λ₁. Conj. 4 (#112951): λ₁ ≤ R + μ₂. Conj. 5 (#239534): μ₂ + rk(A) ≤ 2m.
- Conj. 6 ("unproved mined lemmas"): (i) R² ≥ (m+1)/2; (ii) μ₂² ≥ 4λ₂ + 1; (iii) μ₁² ≥ 4λ₂ + 8; (iv) R ≥ (2/3)√m + 1/3 and R ≥ (3/2)√rk(A) + 1 − 3√2/2 (the minus sign is lost in the extracted text; restored from "equality for K₂").
- Conj. 7: R ≥ rad + √2 − 3/2.
- Two proposed strengthenings of Conj. 1: 2m ≥ λ₁² + (λ₂+1)² and m ≥ λ₁(λ₂+1).

## Prior status
- The paper tested every unrefuted conjecture on all connected graphs with n ≤ 9, on structured families up to n = 2000 (k-ary trees, hypercubes, random regular graphs, grids, spiders, dumbbells) and on closed-form families up to n = 10¹⁵. Conjectures 1 and 7 were also run on all 11.7 million connected graphs with n = 10; Conjecture 2 was not.
- Wang and Zhu's preprint, posted on Hexagon on 2026-11-29, gives the same graph, including the same graph6 representative in its enumeration. It provides an exact certificate, establishes minimum order and uniqueness up to isomorphism by exact computation, and gives counterexamples at every order n ≥ 11. The preprint also proves that the supremum of λ₂ − μ₁ + 2 is 1 and is never attained. [Wang and Zhu, Theorems 1–3 and 5](https://hexagonmath.org/pdf/2611.01139v1)

## Reproduction of the paper
`reproduce.py` prints 38 checks; 37 agree and the remaining one is a boundary case of the paper's wording (below).

| Object | Paper value | Our value |
|---|---|---|
| Thm 1 equality for stars S₃…S₈ | λ₂ = 0, μ₂ = 1 | identical |
| Conj. 3 equality for K_{a,b} (5 cases) | rk = 2, λ₁ = R = √(ab) | identical |
| Conj. 4 equality K₂; Conj. 5 equality K₂, K₃, P₄ | equality | equality |
| Conj. 6(ii) equality for stars; 6(iv) both equal at K₂ | equality | equality |
| Conj. 7 equality for paths of even order | equality | equality for P₄…P₁₀; **P₂ is strict** (R = 1 > rad + √2 − 3/2 ≈ 0.914). The claim needs n ≥ 4 |
| Conj. 1, two K₈₀ joined by an edge: R − λ₂ − 1 | 0.012 | 0.01231 |
| Conj. 2 on P₄₀₀ | λ₂ → 2, μ₁ → 4 | 1.99975, 3.99994 |
| #799714 refuted on the complete binary tree, n = 255: R, diam·μ₁ | ≈ 116.1, ≈ 78.6 | 116.05, 78.58 |
| Prop. 20(f) equality K₅, C₄; #118503 equality P₃; #721942 equality K₂; #869836, #1356167 equality C₄ | equality | equality |

Cross-check of the float screen against exact arithmetic: `test_float_vs_exact.py` brackets λ₂ and μ₁ exactly (integer characteristic polynomials from python-flint, Descartes sign counts on p(x+q)) and rechecks R, rank and radius on 400 random connected graphs (n ≤ 14) plus 30 family graphs: 0 mismatches.

## Search coverage
| Class | Range | Method | Result |
|---|---|---|---|
| All connected graphs (networkx atlas; counts = OEIS A001349) | n ≤ 7 | exhaustive float screen | Conj. 2 min slack 0.388; every Section 7 conjecture holds |
| All connected graphs | n = 8, 9, 10 | exhaustive float screen of Conj. 2 (`enumerate_c2.py`; n = 8, 9 lists deduplicated exactly and checked against A001349; n = 10 = every one-vertex extension of the 261,080 graphs on 9 vertices) | no violation. Minimum slack μ₁ − 2 − λ₂ by n: 1, 1, 0.796, 0.618, 0.485, 0.388, 0.228, 0.133, 0.0374 for n = 2..10; the n = 10 minimiser is D(4,2). Margin ≥ 0.037, far above float error |
| Barbells (two K_k + path of p vertices) | 3 ≤ k ≤ 40, p ≤ 8 | float (`family_c2.py`) | slack > 0 but → 0 exponentially in p (2·10⁻¹³ at k = 40) |
| D(k,p): two copies of K_k − e joined by a path at an endpoint of the missing edge | 3 ≤ k ≤ 40, p ≤ 8 | float, then exact for 3 members | **125 of 174 violate Conj. 2**; smallest n = 11 |
| All connected graphs (geng, nauty 2.8.8; total matches A001349) | n = 11 | float screen `screen11.c`: exact-reasoning prefilter λ₂ ≤ Δ − 1 ≤ μ₁ − 2 (inertia of A − (Δ−1+10⁻⁷)I by LDLᵀ), then Jacobi eigenvalues on the 3,143 survivors; prefilter audited on all graphs n ≤ 9 by `test_screen11.py` and reproduces the n = 7–10 minimum slacks above exactly | **1 violation: D(4,3)** (graph6 `J?`CQGoiAg?`, slack −0.02315). Next smallest slack +0.01952 (`J?`@dPSiQh?`, m = 18). Logs `data/screen11_part{0,1}.txt` |
| Simulated annealing, every Section 7 conjecture (and the two strengthenings for n = 11, 12, 14) | n = 10, 11, 12 (6 restarts × 3000 steps), n = 14, 16, 20 (4 × 2000) | float (`anneal.py`, log `data/anneal_log.txt`) | Conj. 2 violated at n = 11, 12 (annealing rediscovers D(4,3) and D(5,2), with exactly the same slack); n = 10 best slack 0.0374 = D(4,2). No violation of any other conjecture |

## Findings
**Conjecture 2 is false.** Let D(k,p) be two disjoint copies of K_k minus an edge {a,b}, with the two copies of vertex a joined by a path with p internal vertices. Then λ₂(D(k,p)) > μ₁(D(k,p)) − 2 for (k,p) = (4,3), (5,2), (6,1) and, numerically, for every k ≥ 4 once p is large enough.

| graph | n | m | λ₂ | μ₁ | μ₁ − 2 − λ₂ |
|---|---|---|---|---|---|
| D(4,3) | 11 | 14 | 2.64119 | 4.61803 | −0.02315 |
| D(5,2) | 12 | 21 | 3.68046 | 5.60590 | −0.07456 |
| D(6,1) | 13 | 30 | 4.70156 | 6.68133 | −0.02023 |
| D(40,8) | 88 | 1567 | — | — | −0.3446 |

D(4,3) explicitly (0-indexed): edges 0-2, 0-3, 1-2, 1-3, 2-3, 4-6, 4-7, 5-6, 5-7, 6-7 (two copies of K₄ − e) and the path 0-8-9-10-4. Its maximum degree is 3. Exact factorisations (recomputed by an independent agent with its own code, and matching ours):
- det(xI − A) = x (x+1)² (x+2) (x³ − 3x² − x + 5) (x⁴ − x³ − 5x² + x + 2); λ₁ ≈ 2.67513 (cubic), λ₂ ≈ 2.6411865 (quartic).
- det(xI − L) = x (x−4)² (x² − 7x + 11) (x² − 4x + 2) (x⁴ − 9x³ + 25x² − 22x + 2); μ₁ = (7+√5)/2, so μ₁ − 2 = (3+√5)/2 ≈ 2.6180340.
- Separator 21/8: the quartic is −1783/4096 < 0 at 21/8 and positive at 2.65, so λ₂ > 21/8; and (3+√5)/2 < 21/8 ⇔ 5 < 81/16.

`verify_c2.py` rebuilds the three graphs from scratch and certifies each in exact rational arithmetic, without importing any search code: with characteristic polynomials from exact Faddeev–LeVerrier (cross-checked against sympy), it exhibits a rational q with #{eigenvalues of A > q} = 2 (two *distinct* eigenvalues, so the conclusion holds whether or not λ₂ is read with multiplicity) and #{eigenvalues of L > q + 2} = 0. For D(4,3), q = 263/100.

Why it works: in a barbell the attachment vertex of each clique gets degree k, which pushes μ₁ up to about k + 1 while λ₂ stays near k − 1, so the slack only tends to 0. Removing one edge at the attachment vertex keeps the maximum degree at k − 1: μ₁ drops by about 1, λ₂ by much less. The two lumps give λ₂ ≈ λ₁ of one lump with a long tail.

Literature note: Conj. 2 is a natural strengthening of the true inequality λ₁ ≤ Δ ≤ μ₁ − 1 for λ₂. The paper's own Theorem 1 gives only λ₂ ≤ μ₂ − 1 ≤ μ₁ − 1.

## Open leads
- (Done 2026-12-02: D(4,3) is the unique counterexample on 11 vertices.) Next: n = 12 (≈ 1.6 × 10¹¹ graphs) is out of reach with this method; D(5,2) is known there.
- The same "unsaturated attachment vertex" idea is worth trying on the other Laplacian-versus-adjacency conjectures of the corpus (e.g. the 16,630 open ones in the paper's archive, not fetched).
- Contact the author before any public announcement (CLAUDE.md etiquette).

## Files
- `screen.py`: float invariants and the slack of every Section 7 conjecture
- `reproduce.py`: paper values
- `test_float_vs_exact.py`: float screen vs exact brackets
- `anneal.py`: simulated annealing screen; log `data/anneal_log.txt`, hits `data/anneal_hits.jsonl`
- `family_c2.py`: barbell and D(k,p) families; `data/family_c2.jsonl`
- `enumerate_c2.py`: exhaustive Conj. 2 screen for n ≤ 10; `data/enum_c2_log.txt`, `data/enum_c2_minslack.json`, `data/enum_c2_hits.jsonl`
- `verify_c2.py`: standalone exact verifier of the counterexamples
- `screen11.c`: exhaustive n = 11 screen over geng output (geng built by `../copwin-count-a220840/build.sh`); `test_screen11.py`: audit of its prefilter on all graphs with n ≤ 9
