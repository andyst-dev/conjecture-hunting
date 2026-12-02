# Adjacency rank divided by the Randić index is unbounded

**Status:** refuted (Duhamel–Cazenave corpus entries 881 and 1140). AI-assisted, unrefereed. 2026-12-02.

Both entries assert rank(A) ≤ 4R for every finite simple connected undirected graph on at least two vertices. A is the real adjacency matrix and R is the sum of 1/√(dᵤdᵥ) over unordered edges. The CSV lists entry 881 as `rank(A) ≤ (2 * (2 * Randić))` and entry 1140 as `rank(A) ≤ (Randić * (2 + 2))`. Both carry the status `ouverte`. Searches by entry number, formula and graph family on December 2 found no earlier explicit refutation of these entries. The priority of the general unboundedness result remains unverified. [Corpus archive](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip) · [Definitions](https://arxiv.org/html/2611.03879v1)

## Construction and proof

The clique coronas from [entry 1128](../cazenave-rank-randic-1128/CASE.md) have 4R − rank(A) = 4√k − 2 > 0. To cross the factor of four, use a complete bipartite core with unequal part sizes a and b. Attach one private leaf to every core vertex. This gives a connected bipartite graph on 2(a+b) vertices.

On a vector (x,y) indexed by core vertices and leaves, the adjacency matrix acts as (Bx+y,x), where B is the core adjacency matrix. Its kernel is trivial, so rank(A) = 2(a+b). The ab core edges join degrees b+1 and a+1. The a+b pendant edges each have a degree-one endpoint. Consequently

$$R=\frac{ab}{\sqrt{(a+1)(b+1)}}+\frac{a}{\sqrt{b+1}}+\frac{b}{\sqrt{a+1}}.$$

For a=15 and b=195 the core degrees are 196 and 16. Hence R = 2925/56 + 15/14 + 195/4 = 5715/56. The proposed inequality would require 5880 ≤ 5715 after multiplying by 14.

More generally take a=t²−1 and b=t⁴−1 for integers t≥2. The three terms of R are respectively less than t³, 1 and t³. The rank is 2(t⁴+t²−2), so rank(A)/R grows without bound even among connected bipartite graphs.

## Verification and coverage

The exploratory floating-point scan tried 1 ≤ a < 200 and a ≤ b < 400. It suggested (13,171) as a smaller witness. Its 368 vertices give rank 368 and 4R approximately 367.98. Minimum order remains undetermined.

The standalone verifier builds both witnesses from their edge lists, computes the adjacency rank modulo two, and uses full modular rank to certify full real rank. It sums the edge weights exactly and bounds 4R from above by a rational using integer square roots. The control (a,b)=(1,1) reproduces the P₄ values rank 4 and R=√2+1/2, consistent with the path equality for Cazenave's Section 7, Conjecture 7 (radius 2). The checked inequality for the 368-vertex graph uses the rational bound in the log.

Run `python3 verify_881.py` and compare its output with [the exact certificates](data/hits.jsonl).
