# Four rank–Randić corpus entries on generalized windmills

**Refuted in the pinned corpus.** Four source IDs beyond the previous 364. AI-assisted and unrefereed, 2026-12-02. A targeted search for these IDs and formulas found no earlier explicit refutation. Priority remains unverified. [Source paper](https://arxiv.org/abs/2611.03879) · [Authors’ CSV archive](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip)

The domain is finite simple connected graphs with at least two vertices. Write k for real adjacency rank, R for the sum of 1/√(deg(u)deg(v)) over unordered edges, and r for graph radius. The graph W(n,h) consists of n matched vertices (n even) joined to every vertex of an independent set of h hubs. Akbari et al. use this graph in their matching-number construction. The [earlier rank note](../cazenave-rank-randic-sweep/rank-exponent.html) shows why it can also violate bounds on adjacency rank. [Akbari et al., Proposition 7](https://arxiv.org/html/2402.12884v2#S5)

| Corpus ID | Proposed bound | Smallest-order witness in this grid |
|---|---|---|
| 234066 | k ≤ (2 + R) k^(1/4) | W(36,2), 38 vertices |
| 1150409 | k ≤ R · 3ʳ | W(64,1), 65 vertices |
| 1161391 | k ≤ 3 · Rʳ | W(64,1), 65 vertices |
| 1220031 | k ≤ (3R)ʳ | W(64,1), 65 vertices |

**38-vertex witness.** Its rank is 37. Indeed, if the hub coordinates of a kernel vector sum to T, every matched coordinate must equal −T. A hub equation forces T = 0, leaving h−1 free coordinates and rank n+1. Here the 18 matching edges have endpoint degrees 3 and 3, and the 72 cross-edges join degrees 3 and 36. Consequently R = 6 + 4√3. Entry 234066 would require 37³ ≤ (8 + 4√3)⁴. This fails even with √3 replaced by the larger rational 26/15, since 37³ · 15⁴ > 224⁴.

**65-vertex witness.** With one hub the radius is 1. The rank is 65 and R = 16 + 4√2. All three radius bounds reduce on this graph to 65 ≤ 48 + 12√2, false because 17² = 289 > 288 = (12√2)². The radius formulas differ on other graphs.

## Search and independent verification

Excluded all 364 previously certified IDs. Screened the remaining 3,690 open-labelled rank–Randić entries on 1,600 graphs, all even n from 2 to 100 and h from 1 to 32. The floating-point search omits nonfinite evaluations. It found 93 violating graphs for entry 234066 and 19 for each other ID. Every one of the 150 (ID, graph) pairs is saved and separately certified. The listed orders are not known to be globally minimal.

The test suite compares the family formulas with explicit graphs, including small and randomly chosen parameters. For the published Wm(6,1) control, the Randić formula gives 5/4 + 3√10/2, matching the edge sum. The verifier rebuilds every flagged graph, computes integer matrix rank directly, measures graph radius by shortest paths and certifies the strict comparison using 128-bit Arb enclosures. With the CSV it also checks the pinned digest, status, displayed statement and prefix formula.

From the repository root:

```sh
.venv/bin/python -m unittest discover -s scout/rank_randic
.venv/bin/python scout/rank_randic/windmills.py corpus.csv fresh-hits.jsonl
.venv/bin/python cases/cazenave-windmills/verify_hits.py --csv corpus.csv
```

The verifier also runs on the [saved detections](data/hits.jsonl) without the optional CSV.
