# Number of cop-win graphs of orders 10 and 11 (OEIS A220840)

**Status:** refuted (the order-10 count of Baird et al. and OEIS A220840), reproducing the correction by Dochtermann et al. Both exact implementations give **a(10) = 2,258,314** and **a(11) = 151,084,672**, as reported by Dochtermann et al. in 2023. [Dochtermann et al., Table 1](https://github.com/Geometric-and-Combinatorial-Structures/Minimal-graphs-for-contractible-and-dismantlable-properties/blob/main/images/Table-1.png)
**Date:** 2026-12-02 · **Tools:** nauty 2.8.8 `geng`, C, Python 3 + networkx · **AI-assisted (Claude), unrefereed**

## Statement
A finite connected graph is *cop-win* if one cop can always catch the robber in the cops-and-robbers game: the cop chooses a start vertex, then the robber does, and they then alternate moves, each player moving along an edge or staying put. Nowakowski–Winkler and Quilliot proved that G is cop-win if and only if it is *dismantlable*, meaning that repeatedly deleting a vertex v with N[v] ⊆ N[u] for some u ≠ v (a dominated vertex, or corner) leaves a single vertex. Cop-win graphs are connected by definition.

OEIS [A220840](https://oeis.org/A220840) ("Number of 1-cop-win graphs of order n") reads 1, 1, 2, 5, 16, 68, 403, 3791, 65561, 2258313 for n = 1..10. Its references are W. Baird's MS thesis (2011) and Baird, Beveridge, Bonato, Codenotti, Maurer et al., *On the minimum order of k-cop-win graphs* (arXiv:1308.2841, 2014). Table 1 of that paper lists f₁(10) = 2,258,313 and f₂(10) = 9,458,257 (2-cop-win), plus f₃(10) = 1 (the Petersen graph). These sum to all 11,716,571 connected graphs on 10 vertices. The paper computed f₁ "by checking for cop-win orderings".

## Prior status
Dochtermann, Espinoza, Frías-Armenta and Hernández report both counts in the 0-dismantlable column of Table 1. Their article appeared in *Discrete Mathematics* in 2023. Espinoza et al. reproduce both values in Table 2 of their 2026 preprint and explicitly note the discrepancy with Baird et al. at order 10. [2023 article](https://doi.org/10.1016/j.disc.2023.113516) · [Table 1](https://github.com/Geometric-and-Combinatorial-Structures/Minimal-graphs-for-contractible-and-dismantlable-properties/blob/main/images/Table-1.png) · [2026 preprint, Table 2](https://arxiv.org/html/2611.37649v1#S5.T2)

## Reproduction of the published values
| n | connected graphs (A001349) | Baird et al. / OEIS f₁(n) | Dochtermann et al. (2023) | ours, dismantling | ours, game solver |
|---|---|---|---|---|---|
| 1–9 | 1, 1, 2, 6, 21, 112, 853, 11117, 261080 | 1, 1, 2, 5, 16, 68, 403, 3791, 65561 | same as Baird et al. | identical | identical |
| 10 | 11,716,571 | **2,258,313** | **2,258,314** | **2,258,314** | **2,258,314** |
| 11 | 1,006,700,565 | — | 151,084,672 | 151,084,672 | 151,084,672 |

Our geng output matches the published connected-graph counts for every n ≤ 11, so the graph enumeration itself is complete.

## Method and cross-checks
- `dismantle.c` greedily deletes dominated vertices. Greedy order is safe: deleting a corner gives a retract, retracts of cop-win graphs are cop-win, and a graph containing a corner is cop-win exactly when the graph without it is.
- `copgame.c` is independent and never uses dismantlability. It runs a retrograde analysis of the game itself. W[r] is the set of cop positions c from which the cop wins with the robber to move. W starts as {c = r}, and (c, r) joins W when every robber move r' ∈ N[r] either lands on c or leaves some cop reply c' ∈ N[c] with (c', r') ∈ W. G is cop-win iff some start c has, for every r, a cop move into W.
- `test_agree.py` checks that both programs agree graph by graph on every connected graph with n ≤ 9. For n ≤ 7 it also checks both against a slow pure-Python game solver built on networkx. All checks pass.

## Search coverage
| Class | Range | Method | Result |
|---|---|---|---|
| all connected graphs | n ≤ 9 | both C programs, graph by graph; Python solver for n ≤ 7 | agree with OEIS |
| all connected graphs | n = 10 | both C programs (counts) | 2,258,314 (OEIS: 2,258,313) |
| all connected graphs | n = 11 | `dismantle` (geng split 0/2, 1/2) | 73,235,662 + 77,849,010 = 151,084,672 |
| all connected graphs | n = 11 | `copgame` (same split) | 73,235,662 + 77,849,010 = 151,084,672 (agrees) |

All counts are in `data/counts.jsonl`.

## Findings
- Both exact algorithms reproduce a(10) = 2,258,314 and a(11) = 151,084,672. The two algorithms agree on both halves of the geng split at order 11.
- **The other columns of Baird et al.'s Table 1 (n = 10).** `cop2.c` is an exact two-cop game solver. It takes a shortcut for graphs with domination number ≤ 2 or that are cop-win, and the shortcut is checked against the full game for n ≤ 8. It finds that 11,716,570 of the 11,716,571 connected graphs have cop number ≤ 2. The only exception is the Petersen graph (`ICOf@pSb?`), whose cop number is 3. This confirms f₃(10) = 1 and gives **f₂(10) = 11,716,570 − 2,258,314 = 9,458,256**. Baird et al.'s table undercounts f₁ by one and overcounts f₂ by one, with the same total and f₃. These are differences in aggregate counts. The cause and the individual graph classifications remain unknown.
- **Checks on the order-10 discrepancy.** We tried two routes:
  - Capture time. At n = 10 the maximum capture time is 6, as expected from Gavenčiak's n − 4, but it is attained by 1,199 graphs, so it does not single out one graph. Full histogram in `data/counts.jsonl`.
  - Plausible faulty dismantling rules (`bug_models.c`): open neighbourhoods, a dominator that need not be adjacent, a single sweep, dominators restricted by index order, stopping at two vertices. None of them reproduces OEIS for n ≤ 9 while losing exactly one graph at n = 10.

  With Baird et al.'s graph list and classifications, `./dismantle -v` could compare the results graph by graph.

## Open leads
- Submit the correction (a(10) = 2,258,314, plus a(11)) to OEIS, and tell Baird, Beveridge or Bonato that f₂(10) should be 9,458,256. That is up to Andy; the repo makes no external contact.

## Files
- `build.sh`: builds geng from the pynauty 2.8.8.1 sdist, plus both counters.
- `dismantle.c`, `copgame.c`: the two counters. `-v` prints one 0/1 per input graph.
- `cop2.c`: two-cop game solver (cop number ≤ 2?). `-g` disables the shortcuts, `-l` lists graphs that need 3 or more cops.
- `capture.c`: capture-time histogram of cop-win graphs; `-m K` lists graphs with capture time ≥ K.
- `bug_models.c`: the faulty-rule variants tried above.
- `test_agree.py`: cross-check (graph by graph for n ≤ 9). It also checks that `cop2` gives the same answers with and without shortcuts for n ≤ 8, and that Petersen needs 3 cops.
- `verify_a220840.py`: standalone check of a(10) = 2,258,314. It builds geng and uses only the game solver `copgame.c`, never the dismantling code.
- `data/counts.jsonl`: all counts.

Reproduce: `sh build.sh && ./geng -cq 10 | ./dismantle && ./geng -cq 10 | ./copgame` (about 2 minutes).
