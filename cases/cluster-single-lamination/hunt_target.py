"""Exact normalized Ptolemy expansion in a labeled unpunctured polygon."""
from functools import cache
from itertools import combinations
from random import Random

from flint import fmpz_poly

statement = "On an unpunctured disk with one lamination curve, every arc has a log-concave c-polynomial."
source = "arXiv:2508.04396v4, Conjecture 1."
scope = ("All labeled triangulations and admissible boundary-edge pairs for 4–8 sides; "
         "then 100 seeded triangulation/edge-pair draws per order up to the bound. "
         "Each sample checks every internal diagonal, including initial arcs.")


def edge(a, b):
    return (a, b) if a < b else (b, a)


@cache
def triangulations(a, b):
    if b - a < 2:
        return [()]
    rows = []
    for k in range(a+1, b):
        added = tuple(e for e in [(a, k), (k, b)] if e[1]-e[0] > 1)
        for left in triangulations(a, k):
            for right in triangulations(k, b):
                rows.append(left + right + added)
    return rows


def random_diagonals(a, b, rng):
    if b - a < 2:
        return []
    k = rng.randrange(a+1, b)
    return (random_diagonals(a, k, rng) + random_diagonals(k, b, rng)
            + [e for e in [(a, k), (k, b)] if e[1]-e[0] > 1])


def samples(through):
    for n in range(4, through+1):
        ends = [(i, j) for i, j in combinations(range(n), 2) if 1 < j-i < n-1]
        if n <= 8:
            for diagonals in triangulations(0, n-1):
                for pair in ends:
                    yield n, diagonals, pair
        else:
            rng = Random(250804396 + n)
            for _ in range(100):
                yield n, random_diagonals(0, n-1, rng), rng.choice(ends)


def polynomials(n, diagonals, pair):
    """Restore polygon ears. Each new diagonal crosses the old ear base."""
    left, right = pair
    pairs = list(combinations(range(n), 2))
    cut = {(u,v): int((left < u <= right) != (left < v <= right)) for u,v in pairs}
    initial = {tuple(e) for e in diagonals} | {edge(i, (i+1)%n) for i in range(n)}
    values = dict.fromkeys(initial, fmpz_poly([1]))
    vertices = list(range(n))
    ears = []
    while len(vertices) > 3:
        for i, v in enumerate(vertices):
            a, b = vertices[i-1], vertices[(i+1)%len(vertices)]
            if edge(a,b) in initial:
                vertices.pop(i)
                ears.append((v, a, b, vertices.copy()))
                break
        else:
            raise ValueError("invalid triangulation")
    for v, a, b, polygon in reversed(ears):
        for w in polygon:
            if w in (a,b):
                continue
            target = edge(v,w)
            crossings = cut[target] + cut[edge(a,b)]
            value = fmpz_poly()
            for i,j in [(a,b), (b,a)]:
                side, other = edge(v,i), edge(w,j)
                delta = crossings - cut[side] - cut[other]
                assert delta in (0, 2)
                value += values[other].left_shift(delta//2)  # initial ear side has value 1
            values[target] = value
    return values


def controls():
    figure16 = [(1,8), (1,7), (2,7), (2,6), (2,5), (2,4)]
    assert list(polynomials(9, figure16, (5,8))[0,3]) == [7,6,1]
    figure15 = [(1,7), (2,7), (2,6), (2,5), (2,4)]
    assert list(polynomials(8, figure15, (0,4))[0,3]) == [2,5,2]  # independent mutation of the printed matrix
    assert [len(triangulations(0,n-1)) for n in range(4,9)] == [2,5,14,42,132]


def violation(sample):
    n, diagonals, pair = sample
    hits = []
    for arc, polynomial in sorted(polynomials(n, diagonals, pair).items()):
        row = list(map(int, polynomial))
        for k in range(1, len(row)-1):
            if row[k]**2 < row[k-1]*row[k+1]:
                hits.append({"arc": arc, "degree": k, "coefficients": row})
    if hits:
        return {"violations": hits}
