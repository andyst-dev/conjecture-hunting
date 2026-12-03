# Unimodality of the domination polynomial on trees

**Status.** No counterexample among all 200 unlabeled trees of orders 2–10 or the 7,770 parameter triples below. Exact computation, AI-assisted and unrefereed, 2026-12-02.

For a finite undirected tree, let d(j) count the j-element vertex subsets that contain or neighbor every vertex. We test whether these counts weakly increase and then weakly decrease. Equivalently, for every i < j < k, we require d(j) ≥ min(d(i), d(k)). The tree restriction is discussed explicitly by Beaton and Schoonhoven. Their Corollary 17 establishes a positive result for nearly well-dominated trees. A subsequent preprint reports violations on general split and bipartite graphs. We found no resolution for arbitrary trees in the sources checked. [Beaton–Schoonhoven, v1, §§1–2 and 5](https://arxiv.org/html/2411.02288v1) · [General-graph counterexamples](https://zenodo.org/records/24511988)

## Selection and controls

We considered three coefficient inequalities. The first was domination unimodality on general graphs, for which counterexamples are reported above. The second was domination log-concavity on trees, disproved by Proposition 1 of Beaton–Schoonhoven. The third, tested here, asks whether a strict valley can occur on a tree. We varied the paper's trees because they already violate the stronger log-concavity inequality.

Attach three hubs to one central vertex. At each hub attach a, b or c disjoint paths, each with three new vertices. The paper uses a = b = c. Its minimum dominating set on the (4,4,4) tree is unique and has size 13. Our counts at sizes 13, 14 and 15 are 1, 84 and 16,126, reproducing uniqueness and the strict log-concavity failure. These three counts still increase.

Each rooted subtree contributes three integer polynomials counting configurations where the root is selected, covered by a child, or requires its parent. Multiplying child polynomials combines disjoint choices. At the tree root only the first two states contribute. Independent subset enumeration agrees coefficient by coefficient on every unlabeled tree of orders 2–9.

## Coverage and closest cases

The exhaustive parameter grid is 1 ≤ a ≤ b ≤ c ≤ 35, with order 4 + 3(a+b+c), up to 319 vertices. The additional small-tree enumeration covers every shape of orders 2–10. The [first run](data/through-20.jsonl) is contained in the [extended run](data/through-35.jsonl).

For every interior index with positive counts on both sides, take the largest count strictly to its left and the largest strictly to its right. Let s be the smaller of those two. The sample margin is the minimum of (d(j)−s)/s. A negative margin certifies a strict valley, including a flat-bottomed one. A small positive margin can also arise at a broad single peak.

At bound 20, (18,20,20) attained the smallest margin, about 1.98%. At bound 35, (35,35,35) attained the smallest, about 1.12%, at sizes 195, 196 and 197. The declining margin alone gives no evidence of two distinct peaks.

From the repository root:

```sh
.venv/bin/python -m unittest discover -s cases/tree-domination-unimodality
.venv/bin/python -m math_hunt replay tree-domination-unimodality cases/tree-domination-unimodality/data/through-35.jsonl
```

## Different branch shapes at opposite ends of a path

The follow-up joins two hubs by a path of one through four edges. Each hub carries identical copies of one rooted branch, and the types differ across the hubs. The six types are a leaf, a two-vertex path, a three-vertex path, a vertex with two leaf children, a vertex with two length-two arms, and a length-two stem ending in two leaves. The two multiplicities range independently from 1 through 20. All 15 type pairs and four distances give 24,000 parameter settings, up to 185 vertices. The count is of settings, without deduplication by graph isomorphism.

No strict valley occurred. The lowest margin was 2.037% on 180 vertices, with 20 five-vertex forks on one hub, 19 four-vertex brooms on the other, and three edges between the hubs. The minimizing triple was 113, 114, 115, with the global maximum at 114. Each of the five closest cases likewise had its middle index at a global maximum. At comparable order the previous grid already attained 1.98% on 178 vertices. Changing these branch shapes gave no improvement in the best observed margin.

An independent count enumerates subsets of the connecting path explicitly. Conditional on the hub states, it enumerates subsets of one branch and raises the resulting polynomial to the multiplicity. When a hub is uncovered by the path, it subtracts choices in which every attached branch root is absent. All coefficients agreed on 180 test settings and on the five closest samples in the [saved report](data/mixed-through-20.jsonl).

```sh
.venv/bin/python -m math_hunt replay cases/tree-domination-unimodality/mixed_branches.py cases/tree-domination-unimodality/data/mixed-through-20.jsonl
```
