# Duhamel–Cazenave corpus sweep on adjacency rank and Randić index

**364 corpus entries refuted across two grids.** This is a count of source IDs. It includes entries 881, 1128 and 1140 from earlier cases and other equivalent formulas. AI-assisted and unrefereed, 2026-12-02.

## Rank exponent and prior work

The [two-page research note](rank-exponent.pdf) uses the generalized windmill of Akbari et al. to rule out every universal exponent below 3/2, including 4/3, even on connected bipartite graphs. It distinguishes the published graph construction, the rank calculation, and the upper bound obtained by invoking an external matching theorem. Run `python verify_windmill.py` in this directory to check the finite examples. [Editable note](rank-exponent.html) · [Akbari et al., Proposition 7](https://arxiv.org/html/2402.12884v2#S5)

## Source and scope

The conjectures range over finite simple connected undirected graphs of order at least two. A is the adjacency matrix, rank is over the reals, and R is the sum of 1/√(deg(u)deg(v)) over unordered edges. The pinned CSV contains 4,054 entries marked open that mention both rank(A) and Randić. The two certificate files give the verbatim printed statement and the original prefix expression for each of the 364 entries. A search by corpus ID and formula did not locate an earlier resolution of the example below. Priority across the full batch has not been established. [Corpus](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip) · [Source definitions](https://arxiv.org/html/2611.03879v1) · [First 229 certificates](data/hits.jsonl) · [135 additional certificates](data/hits-wave2.jsonl)

## A nonlinear bound that fails

Entry 200574 predicts rank(A) ≤ R(1 + R^(1/4)). Start with the complete bipartite graph K(13,399) and attach one leaf to every vertex. Its 824 vertices give rank 824. The proposed upper bound lies strictly between 820 and 821. To see the full rank, a kernel vector vanishes first on every core vertex by the leaf equations, then on every leaf by the core equations.

The failure persists at arbitrarily large sizes. Use one leaf per vertex on K(s²−1,s⁴−1). As shown in the [earlier rank case](../cazenave-rank-randic-881/CASE.md), R < 2s³+1 and the rank is 2(s⁴+s²−2). Thus the proposed upper bound grows at most on the order of s^(15/4), while the rank grows on the order of s⁴.

## Coverage and controls

| Measure | Default run |
|---|---:|
| Open source entries matching both invariants | 4,054 |
| Expression groups after integer folding and reordering sums/products | 3,853 |
| Graph parameter triples | 252 |
| Finite floating-point comparisons out of attempted group/graph pairs | 834,749 / 970,956 |
| Groups with a screening hit | 184 |
| Original entries independently certified | 229 |

The default sweep varies the two core sizes and the number of private leaves per core vertex (1, 2 or 4). Each certified witness uses one private leaf per vertex. The other 3,825 IDs yielded no certified violation in this run. Every group had at least one finite comparison.

The P₄ control reproduces rank 4 and R = √2 + 1/2. The scanner also recovers the known 420-vertex witness for entry 881 in a dedicated test. Small-graph tests compare the shortcuts against matrices and distances from explicitly built graphs. The standalone checker uses the original prefix expression, a graph kernel argument, explicit edge degrees, and rigorous 160-bit Arb intervals. It accepts a witness only when the lower bound on the left exceeds the upper bound on the right.

## Larger bipartite cores

The second grid tested 411 triples, producing 944,796 finite comparisons out of 1,583,583. Signals occurred in 276 expression groups covering 364 source IDs. The grid recovered all 229 baseline IDs and added 135. Each additional certificate uses one private leaf per core vertex. There are 3,690 source IDs still without a witness from either run.

Entry 201666 predicts rank(A) ≤ R(2 + log(λ₁)), where λ₁ is the adjacency spectral radius and log is natural. Take K(35,9999) with one private leaf at each vertex. The rank is 20,068 and the right side lies strictly between 18,862 and 18,863. A targeted search did not locate a prior resolution by entry ID. The existing unbounded-ratio construction also explains this failure: for part sizes s²−1 and s⁴−1, R grows as O(s³), λ₁ grows as O(s³), and the rank grows as Θ(s⁴).

For large witnesses the verifier counts edge types by their degrees. There are ab core edges and at pendant edges on the first side and bt on the second, where t is the number of leaves per core vertex. For the spectral radius ρ, extend a positive core eigenvector by giving each leaf its parent’s coordinate divided by ρ. The core equations give ρ − t/ρ = √(ab); the positive root is the spectral radius by Perron–Frobenius. Tests compare these formulas with explicit graphs, exact adjacency ranks, and rational isolation of the largest root of the full characteristic polynomial.

Run `python cases/cazenave-rank-randic-sweep/verify_sweep.py` from the repository root with NetworkX and python-flint installed. Add `--csv corpus.csv` to match every certificate to the pinned source. The [search guide](../../scout/rank_randic/README.md) gives the full replay, parameter controls, and shortlist commands.
