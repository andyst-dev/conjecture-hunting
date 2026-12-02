# Diko–Mazák Conjecture 5 on even-cycle decompositions of circulant graphs

**Status:** no counterexample among connected simple 8-regular circulants of odd order through 25. AI-assisted, unrefereed. 2026-12-02.

## Statement

Diko and Mazák conjecture that every connected simple circulant of odd order and degree 4r (r ≥ 1) has even-cycle decomposition index 2r+1, except K₅, which admits no even-cycle decomposition. The index is the least number of classes partitioning the edges such that each class is a union of vertex-disjoint even cycles. [Even cycle decompositions of small regular graphs, v1, Conjecture 5](https://arxiv.org/html/2611.41240v1)

For degree 8, five classes suffice in every case checked. Four would require each vertex to have degree two in each class. A spanning union of even cycles has even order, so four classes are impossible at odd order.

## Reproduction and search coverage

The paper reports index 5 for all simple 8-regular graphs of orders 9, 11 and 13. Our circulant counts below reproduce that value for the corresponding subclass. Before the search we also ran the same encoding on K₅ (no three-class solution), C₇(1,2) (three classes) and K₉ (five classes). The paper's K₅ exception concerns decompositions with any number of classes.

Vertices are residues modulo n. For each four-element set S in {1,…,(n−1)/2}, join v to v±s for s in S. This enumerates all simple degree-8 circulants at odd order. Connectivity is equivalent to gcd(n,S)=1. Different step sets may give isomorphic graphs.

| Order | Connected step sets | Five-class certificates |
|---:|---:|---:|
| 9 | 1 | 1 |
| 11 | 5 | 5 |
| 13 | 15 | 15 |
| 15 | 35 | 35 |
| 17 | 70 | 70 |
| 19 | 126 | 126 |
| 21 | 210 | 210 |
| 23 | 330 | 330 |
| 25 | 495 | 495 |
| **Total** | **1,287** | **1,287** |

## Replay

Run `python3 verify_certificates.py` in this directory with ordinary Python. It regenerates the expected step sets and edges, then checks that every edge occurs once and every monochromatic component is a cycle of even length. All certificates are in [data/certificates.jsonl](data/certificates.jsonl).

To repeat the search, run `python3 search.py 9 11 13 15 17 19 21 23 25` with the `python-sat` package and its CaDiCaL 1.9.5 backend. The encoding follows Proposition 2. Every edge takes one of ten labels. At each vertex, a label appears at most once and requires its paired label. Each pair therefore alternates around even cycles.
