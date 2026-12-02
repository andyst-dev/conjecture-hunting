"""Exact certificates for corpus entries 881 and 1140."""
import json
from collections import Counter

import networkx as nx
import sympy as sp
from flint import nmod_mat


def check(a, b):
    graph = nx.complete_bipartite_graph(a, b)
    core_size = len(graph)
    graph.add_edges_from((v, core_size + v) for v in range(core_size))
    assert nx.is_connected(graph)
    adjacency = nx.to_numpy_array(graph, dtype=int).tolist()
    # Full rank modulo 2 certifies an odd integer determinant.
    rank = nmod_mat(adjacency, 2).rank()
    assert rank == len(graph)
    products = Counter(graph.degree[u] * graph.degree[v] for u, v in graph.edges)
    randic = sum(count / sp.sqrt(product) for product, count in products.items())
    expected = (a * b / sp.sqrt((a + 1) * (b + 1))
                + a / sp.sqrt(b + 1) + b / sp.sqrt(a + 1))
    assert sp.simplify(randic - expected) == 0
    # Upper bound R by rounding each square root down to a rational.
    lower = lambda d: sp.Rational(sp.integer_nthroot(d * 10**8, 2)[0], 10**4)
    upper = sum(count / lower(product) for product, count in products.items())
    return dict(a=a, b=b, vertices=len(graph), edges=graph.number_of_edges(),
                rank=rank, randic=str(randic), upper_bound_4R=str(4 * upper))


if __name__ == "__main__":
    control = check(1, 1)  # P4
    assert control["rank"] == 4 and sp.sympify(control["randic"]) == sp.sqrt(2) + sp.Rational(1, 2)
    for a, b in [(13, 171), (15, 195)]:
        result = check(a, b)
        assert result["rank"] > sp.Rational(result["upper_bound_4R"])
        print(json.dumps(result))
