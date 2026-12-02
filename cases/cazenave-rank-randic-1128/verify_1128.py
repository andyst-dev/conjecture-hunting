"""Exact replay of Duhamel–Cazenave entry 1128 on clique coronas."""
import json
from collections import Counter
from itertools import combinations

import networkx as nx
import sympy as sp
from flint import fmpz_mat


def invariants(graph):
    assert nx.is_connected(graph)
    matrix = nx.to_numpy_array(graph, dtype=int).tolist()
    rank = fmpz_mat(matrix).rank()
    products = Counter(graph.degree[u] * graph.degree[v] for u, v in graph.edges)
    randic = sum(count / sp.sqrt(product) for product, count in products.items())
    return rank, randic


if __name__ == "__main__":
    assert invariants(nx.complete_graph(2)) == (2, 1)
    for k in range(1, 37):
        graph = nx.Graph()
        graph.add_edges_from(combinations(range(k), 2))
        graph.add_edges_from((v, k + v) for v in range(k))
        rank, randic = invariants(graph)
        assert rank == 2 * k
        assert sp.simplify(randic - sp.Rational(k - 1, 2) - sp.sqrt(k)) == 0
        violation = bool(rank > 3 * randic)
        assert violation == (k >= 30)
        if violation:
            print(json.dumps(dict(k=k, vertices=len(graph), edges=graph.number_of_edges(),
                                  rank=rank, randic=str(randic))))
