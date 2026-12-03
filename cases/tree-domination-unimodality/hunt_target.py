"""Exact domination counts on small trees and asymmetric depth-four trees."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement

import networkx as nx
from flint import fmpz_poly

statement = "For each tree, its counts of dominating sets by size form a weakly unimodal sequence."
source = "Tree restriction of Alikhani–Peng, discussed in Beaton–Schoonhoven, arXiv:2411.02288v1."
scope = ("Three hubs adjacent to a root, with 1 <= a <= b <= c <= bound disjoint "
         "three-vertex paths attached to the hubs respectively; also all unlabeled "
         "trees of orders 2 through min(bound, 10). Samples count family entries.")


def branched(counts):
    tree = nx.star_graph(3)
    for hub, count in enumerate(counts, 1):
        for _ in range(count):
            start = len(tree)
            nx.add_path(tree, [hub, start, start + 1, start + 2])
    return tree


def coefficients(tree):
    def visit(v, parent):
        # Selected, unselected with selected child, unselected needing parent.
        selected = fmpz_poly([0, 1])
        eligible = all_unselected = fmpz_poly([1])
        for w in tree[v]:
            if w == parent:
                continue
            take, covered, needs_parent = visit(w, v)
            selected = selected * (take + covered + needs_parent)
            eligible = eligible * (take + covered)
            all_unselected = all_unselected * covered
        return selected, eligible - all_unselected, all_unselected

    take, covered, _ = visit(0, None)
    return list(map(int, take + covered))


def valley(row):
    """Smallest relative gap to a strict valley, with its three indices."""
    right = len(row) - 1
    suffix = [right] * len(row)
    for j in reversed(range(right)):
        if row[j] >= row[right]:
            right = j
        suffix[j] = right
    best = None
    left = 0
    for j in range(1, len(row) - 1):
        right = suffix[j + 1]
        shoulder = min(row[left], row[right])
        if shoulder:
            trial = (Fraction(row[j] - shoulder, shoulder), (left, j, right))
            if best is None or trial < best:
                best = trial
        if row[j] > row[left]:
            left = j
    return best


def controls():
    paper = coefficients(branched((4, 4, 4)))
    assert paper[12:14] == [0, 1] and paper[14] ** 2 < paper[13] * paper[15]
    assert valley([1, 4, 3, 3, 5])[0] == Fraction(-1, 4)
    assert valley([1, 4, 4, 4, 1])[0] == 0


def samples(through):
    for counts in combinations_with_replacement(range(1, through + 1), 3):
        yield ",".join(map(str, counts))
    for n in range(2, min(through, 10) + 1):
        for tree in nx.nonisomorphic_trees(n):
            yield "g6:" + nx.to_graph6_bytes(tree, header=False).decode().strip()


@lru_cache(maxsize=1)
def evaluate(sample):
    tree = (nx.from_graph6_bytes(sample[3:].encode()) if sample.startswith("g6:")
            else branched(tuple(map(int, sample.split(",")))))
    row = coefficients(tree)
    best = valley(row)
    if best is not None:
        gap, indices = best
        return gap, {"indices": indices, "counts": [row[i] for i in indices]}


def margin(sample):
    result = evaluate(sample)
    return result[0] if result is not None else None


def violation(sample):
    result = evaluate(sample)
    if result is not None and result[0] < 0:
        return result[1]
