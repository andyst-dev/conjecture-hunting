"""Exact finite checks for the windmill family and its bipartite double cover."""
from fractions import Fraction
from math import isqrt

from flint import nmod_mat
import networkx as nx


def check(graph, expected_rank, expected_randic, hub_classes):
    assert nx.is_connected(graph)
    assert all(len({frozenset(graph[u]) for u in hubs}) == 1 for hubs in hub_classes)
    upper = len(graph) - sum(len(hubs)-1 for hubs in hub_classes)
    A = nx.to_numpy_array(graph, dtype=int)
    lower = nmod_mat(A.tolist(), 1009).rank()
    assert lower == expected_rank == upper
    randic = Fraction()
    for u,v in graph.edges:
        product = graph.degree[u] * graph.degree[v]
        root = isqrt(product)
        assert root*root == product
        randic += Fraction(1, root)
    assert randic == expected_randic
    return lower, randic


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for s in (2, 4, 8):
        n, h = s**3, s-1
        graph = nx.complete_bipartite_graph(n, h)
        graph.add_edges_from((i,i+1) for i in range(0,n,2))
        hubs = range(n,n+h)
        rank, r = check(graph, n+1, 3*s*s//2-s, [hubs])
        cover = nx.tensor_product(graph, nx.path_graph(2))
        assert nx.is_bipartite(cover)
        groups = [[(u,side) for u in hubs] for side in (0,1)]
        cr, ci = check(cover, 2*rank, 2*r, groups)
        if s == 8:
            assert cr**3 > ci**4
        print(f"s={s}: base (rank,R)=({rank},{r}); double cover ({cr},{ci})")
