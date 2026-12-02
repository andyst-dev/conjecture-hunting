from verify_1128 import invariants
import networkx as nx
import sympy as sp

statement = "For every simple connected graph on at least two vertices, rank(A) <= 3R."
source = "Duhamel–Cazenave archive entry 1128 accompanying https://arxiv.org/abs/2611.03879"
scope = "Clique cores of size 1 through the inclusive bound, with one private leaf per vertex."


def controls():
    assert invariants(nx.complete_graph(2)) == (2,1)
    assert invariants(nx.path_graph(4)) == (4, sp.sqrt(2) + sp.Rational(1,2))


def samples(through):
    return range(1, through+1)


def violation(k):
    # With one private leaf, rank = 2k and R = (k-1)/2 + sqrt(k).
    # k+3 and 6 sqrt(k) are positive, so the squared comparison is equivalent.
    if (k+3)**2 > 36*k:
        graph = nx.complete_graph(k)
        graph.add_edges_from((i,i+k) for i in range(k))
        rank, randic = invariants(graph)
        assert rank > 3*randic
        return {"vertices": 2*k, "rank": int(rank), "randic": str(randic)}
