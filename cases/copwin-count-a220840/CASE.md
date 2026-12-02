# Number of cop-win graphs of order 10 (OEIS A220840; Baird et al. 2014, Table 1)

**Status:** refuted, for a published count rather than a conjecture. OEIS A220840 and Baird et al. give a(10) = 2,258,313. Two independent exact implementations here both give **2,258,314**, matching the count reported in arXiv:2611.37649. We also computed a new term, **a(11) = 151,084,672**, with both methods.
**Date:** 2026-12-02 · **Tools:** nauty 2.8.8 `geng`, C, Python 3 + networkx · **AI-assisted (Claude), unrefereed**

## Statement
A finite connected graph is *cop-win* if one cop can always catch the robber in the cops-and-robbers game: the cop chooses a start vertex, then the robber does, and they then alternate moves, each player moving along an edge or staying put. Nowakowski–Winkler and Quilliot proved that G is cop-win if and only if it is *dismantlable*, meaning that repeatedly deleting a vertex v with N[v] ⊆ N[u] for some u ≠ v (a dominated vertex, or corner) leaves a single vertex. Cop-win graphs are connected by definition.

OEIS [A220840](https://oeis.org/A220840) ("Number of 1-cop-win graphs of order n") reads 1, 1, 2, 5, 16, 68, 403, 3791, 65561, 2258313 for n = 1..10. Its references are W. Baird's MS thesis (2011) and Baird, Beveridge, Bonato, Codenotti, Maurer et al., *On the minimum order of k-cop-win graphs* (arXiv:1308.2841, 2014). Table 1 of that paper lists f₁(10) = 2,258,313 and f₂(10) = 9,458,257 (2-cop-win), plus f₃(10) = 1 (the Petersen graph). These sum to all 11,716,571 connected graphs on 10 vertices. The paper computed f₁ "by checking for cop-win orderings".

## Prior status
arXiv:2611.37649 (*Graph reductions and the topology of flag complexes*, v1, 27 Nov 2026) checks dominated-vertex deletion against cop-win testing as a side cross-check. It reports 2,258,314 cop-win graphs of order 10, "one more than the 2,258,313 reported by Baird et al.", and leaves the discrepancy unresolved. We found no other source, and no source at all for n = 11. OEIS marks A220840 with the keyword "more".

## Reproduction of the published values
| n | connected graphs (A001349) | Baird et al. / OEIS f₁(n) | ours, dismantling | ours, game solver |
|---|---|---|---|---|
| 1–9 | 1, 1, 2, 6, 21, 112, 853, 11117, 261080 | 1, 1, 2, 5, 16, 68, 403, 3791, 65561 | identical | identical |
| 10 | 11,716,571 | **2,258,313** | **2,258,314** | **2,258,314** |
| 11 | 1,006,700,565 | not published | 151,084,672 | 151,084,672 |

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
- a(10) = 2,258,314, not 2,258,313. Two independent algorithms agree here, and so does arXiv:2611.37649, which used its own code. Since Baird et al.'s three columns sum exactly to all connected graphs, the most likely error is one cop-win graph that their Table 1 counts as 2-cop-win. That would make f₂(10) = 9,458,256, but we did not recompute f₂.
- a(11) = 151,084,672 (both methods agree on both halves of the geng split) is new as far as we could find.
- We cannot identify the misclassified graph because Baird et al.'s list is not available. Anyone with their data can run `./dismantle -v` on it.

## Open leads
- Compute f₂(10) (the 2-cop-win count) to pin the error on one column. This needs a two-cop game solver, which costs about n² times more per graph.
- Submit the correction and the new term to OEIS. That is up to Andy; the repo makes no external contact.

## Files
- `build.sh`: builds geng from the pynauty 2.8.8.1 sdist, plus both counters.
- `dismantle.c`, `copgame.c`: the two counters. `-v` prints one 0/1 per input graph.
- `test_agree.py`: cross-check (graph by graph for n ≤ 9).
- `verify_a220840.py`: standalone check of a(10) = 2,258,314. It builds geng and uses only the game solver `copgame.c`, never the dismantling code.
- `data/counts.jsonl`: all counts.

Reproduce: `sh build.sh && ./geng -cq 10 | ./dismantle && ./geng -cq 10 | ./copgame` (about 2 minutes).
