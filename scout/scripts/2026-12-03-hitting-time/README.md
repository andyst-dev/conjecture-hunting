# Hitting-time index and asymmetry term: exhaustive maxima for n ≤ 11 (scout screen, 2026-12-03)

AI-assisted, unrefereed. This is a screen, not a case: the paper that motivated it (arXiv:2612.03860, *The Hitting Time Asymmetry Index of Graphs*) could not be read because arXiv rate-limited every fetch, so its exact statements and values are not reproduced here.

## Quantities
For a connected graph G with m edges, H_uv is the expected hitting time of v from u for the simple random walk.
- HT(G) = Σ_{u<v} max(H_uv, H_vu) (Palacios–Tamura–Wiberg–Petojević, arXiv:2611.34295).
- A(G) = ½ Σ_{u<v} |H_uv − H_vu| (Tamura–Palacios–Petojević, arXiv:2610.05663, Def. 3.1). Then HT = m·Kf + A.
- `htscreen.c` computes both in floating point from R = effective resistance (via (L + J/n)⁻¹) and R_d(u) = Σ_x d(x)R(u,x), using H_uv − H_vu = R_d(v) − R_d(u).
- L(n,k): the lollipop, K_k joined by a bridge to a path, n vertices in total.

## Question tested
arXiv:2611.34295 §3 asks whether the lollipops are the global maximisers of HT for n > 10. The omega-institute bot preregistered it (trureturing issue #36195, 2026-11-30) and screened four structured families for orders 11 to 20. We ran an exhaustive screen at n = 11.

## Results
| n | connected graphs | max HT (graph) | max A (graph) |
|---|---|---|---|
| 4 | 6 | P₄ = L(4,2) | L(4,3) |
| 5 | 21 | P₅ = L(5,2) | L(5,3) |
| 6 | 112 | L(6,4), 224 | L(6,4), 72 |
| 7 | 853 | L(7,4), 466.5 | L(7,5), 152.8 |
| 8 | 11,117 | L(8,5), 870.8 | L(8,5), 314.4 |
| 9 | 261,080 | L(9,5), 1526.4 | L(9,6), 570 |
| 10 | 11,716,571 | L(10,6), **7595/3** | L(10,6), **980** |
| 11 | 1,006,700,565 | L(11,6), **11950/3** | L(11,7), **11196/7** |

- Graph counts match OEIS A001349 (n = 11: 486,517,226 + 520,183,339 in two geng residue classes).
- The values in bold are exact. `exact_check.py` recomputes the winners and runners-up of n = 10 and 11 by solving the hitting-time systems in rational arithmetic, using `cases/tamura-asymmetry-trees/asym.py`, and confirms by isomorphism test that each winner is a lollipop. The rows n ≤ 9 are floating point only.
- At n = 11 the maximum of HT is unique, with float gap ≥ 62 to the runner-up L(11,7) (27446/7 ≈ 3920.86). The best non-lollipop found is 3802, with A = 2835/2.
- HT(L(6,4)) = 224 > HT(P₆) = 223 agrees with the value arXiv:2611.34295 reports, as quoted in its certificate repository.
- **No counterexample to lollipop maximality at n = 11** (exhaustive float screen, exact winner). For every n ≤ 11 the maximiser of A is also a lollipop, sometimes with a larger clique than the HT maximiser.

## Replay
```sh
gcc -O3 -o htscreen htscreen.c -lm
G=../../../cases/copwin-count-a220840/geng   # built by that case's build.sh
$G -cq 10 | ./htscreen > top10.txt                     # about 10 s
$G -cq 11 0/2 | ./htscreen > top11_0.txt &             # about 25 min each on one core
$G -cq 11 1/2 | ./htscreen > top11_1.txt
python3 exact_check.py top10.txt top11_0.txt top11_1.txt
```
