# Duhamel–Cazenave corpus entry 1128 on adjacency rank and the Randić index

**Status:** refuted. **Date:** 2026-12-02. AI-assisted, unrefereed.

The proposed bound is **rank(A) ≤ 3R**. Take a clique on 36 vertices and attach one leaf to each vertex. Its adjacency matrix has rank 72, while 3R = 70.5. The same construction gives a counterexample for every clique size at least 30.

## Statement and prior status

Entry 1128 of `index_conjectures.csv` reads `rank(A) ≤ (Randić * (1 + 2))` and carries the status `ouverte`. The domain is finite simple connected undirected graphs on at least two vertices. Here A is the adjacency matrix over the reals, and R is the sum of 1/√(dᵤdᵥ) over unordered edges uv. This is a machine-generated corpus entry. The extracted CSV has SHA-256 `0fe17238cd725ea6237bb24d18c6da48e9d17488b26d79c682ed8c8bcad46aec`. [Author's archive](https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip) · [Definitions and corpus description](https://arxiv.org/html/2611.03879v1)

Searches on December 2 for the entry number, the rank bound and clique coronas found no earlier explicit refutation of this entry. Publication priority remains unverified.

## Exact counterexamples

Attach one private leaf to each vertex of a clique on k vertices. In clique-first order the adjacency matrix sends (x,y) to (Bx+y,x), where B is the clique adjacency matrix. A kernel vector therefore has x=0 and y=0. The rank is 2k.

Each of the k(k−1)/2 clique edges contributes 1/k to R. Each of the k pendant edges contributes 1/√k. Thus R=(k−1)/2+√k. The strict violation 2k>3R is equivalent to k+3>6√k. Squaring the positive sides gives (k−15)²>216, which holds for positive integer k exactly when k≥30.

The first witness **in this family** has 60 vertices. For k=30 the last comparison is 225>216. For k=36 the entire comparison is rational, with rank 72 and 3R=141/2. Minimum order among all connected graphs remains undetermined here.

## Reproduction and coverage

At k=1 the construction gives K₂ with rank 2 and R=1, reproducing the equality R²=(m+1)/2 at K₂ in Cazenave's Section 7. The standalone verifier constructs all 36 graphs for 1≤k≤36, computes each adjacency rank by exact integer matrix arithmetic, sums the Randić contributions from the actual edge list, and checks the closed forms and the inequality. The seven violations are recorded in [data/hits.jsonl](data/hits.jsonl). The argument above covers every k≥1.

Run `python3 verify_1128.py` in this directory with the repository dependencies installed.
