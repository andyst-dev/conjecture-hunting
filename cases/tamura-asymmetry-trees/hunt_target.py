"""Bounded exact search for the path extremality question."""
import networkx as nx

from asym import A_and_HT_exact, A_path, A_tree

statement = "Among trees on n vertices, the path uniquely maximizes A(T)."
source = "Tamura, Palacios and Petojević, arXiv:2610.05663, Section 7."
scope = "All nonisomorphic trees of orders 4 through the inclusive bound."


def controls():
    assert A_and_HT_exact(nx.path_graph(6)) == (48, 223)
    for n in range(4, 8):
        assert A_tree(nx.path_graph(n))[0] == A_path(n)
        for tree in nx.nonisomorphic_trees(n):
            assert A_tree(tree)[0] == A_and_HT_exact(tree)[0]


def samples(through):
    for n in range(4, through + 1):
        for tree in nx.nonisomorphic_trees(n):
            yield nx.to_graph6_bytes(tree, header=False).decode("ascii").strip()


def violation(sample):
    tree = nx.from_graph6_bytes(sample.encode("ascii"))
    value, _ = A_tree(tree)
    bound = A_path(len(tree))
    max_degree = max(degree for _, degree in tree.degree())
    if value > bound or (value == bound and max_degree > 2):
        return {"asymmetry": str(value), "path_bound": str(bound), "max_degree": max_degree}
    return None
