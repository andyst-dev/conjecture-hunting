"""Search trees with different rooted branches on the two ends of a path."""
from functools import lru_cache
from itertools import combinations, product

import networkx as nx

from hunt_target import coefficients, source, statement, valley

# Each entry gives the parent of each new vertex, in insertion order.
# Local vertex 0 is the hub. Each copy attaches by a single edge.
BRANCHES = {
    "leaf": (0,),
    "path2": (0, 1),
    "path3": (0, 1, 2),
    "cherry": (0, 1, 1),
    "fork": (0, 1, 1, 2, 3),
    "broom": (0, 1, 2, 2),
}

scope = ("Connect two hubs by a path of 1 to 4 edges. Choose two distinct "
         "branch types in the declared order and attach 1 through bound copies "
         "of each type independently at its respective hub.")


def build(sample):
    left, right, a, b, distance = sample
    tree = nx.path_graph(distance + 1)
    for hub, shape, count in ((0, left, a), (distance, right, b)):
        for _ in range(count):
            vertices = [hub]
            for parent in BRANCHES[shape]:
                child = len(tree)
                tree.add_edge(vertices[parent], child)
                vertices.append(child)
    return tree


def samples(through):
    for left, right in combinations(BRANCHES, 2):
        for a, b, distance in product(range(1, through + 1), range(1, through + 1), range(1, 5)):
            yield left, right, a, b, distance


def controls():
    # With one leaf and one path of length two at adjacent hubs we get P5.
    assert coefficients(build(("leaf", "path2", 1, 1, 1))) == [0, 0, 3, 8, 5, 1]
    assert len(build(("cherry", "fork", 2, 3, 4))) == 26


@lru_cache(maxsize=1)
def evaluate(sample):
    row = coefficients(build(sample))
    gap, indices = valley(row)
    return gap, {"indices": indices, "counts": [row[i] for i in indices]}


def margin(sample):
    return evaluate(sample)[0]


def violation(sample):
    gap, evidence = evaluate(sample)
    if gap < 0:
        return evidence
