"""Descent enumerator of linear extensions of the naturally labeled Boolean lattice."""
from collections import defaultdict
from functools import lru_cache

from flint import fmpz_poly
from sympy import Poly, symbols

statement = "The Ehrhart h-star polynomial of the order polytope of B_n has only real roots."
source = "Lundström and Saud Maia Leite, arXiv:2504.05123v5, Conjecture 6.9."
scope = "All Boolean lattices of ranks 1 through the inclusive bound."


@lru_cache(maxsize=1)
def coefficients(n):
    size = 1 << n
    prerequisites = [sum(1 << (x ^ (1 << i)) for i in range(n) if x & (1 << i))
                     for x in range(size)]
    layer = {(0, -1): fmpz_poly([1])}
    for _ in range(size):
        next_layer = defaultdict(fmpz_poly)
        for (ideal, last), polynomial in layer.items():
            for x, required in enumerate(prerequisites):
                if not ideal & (1 << x) and required & ideal == required:
                    key = ideal | (1 << x), x
                    next_layer[key] += polynomial.left_shift(int(x < last))
        layer = next_layer
    return list(map(int, layer[((1 << size)-1, size-1)]))


def controls():
    assert coefficients(2) == [1, 1]
    assert coefficients(3) == [1, 11, 24, 11, 1]


def samples(through):
    return range(1, through + 1)


def root_intervals(row):
    return Poly.from_list(row[::-1], symbols("t")).intervals()


def violation(n):
    row = coefficients(n)
    count = sum(mult for _, mult in root_intervals(row))
    if count != len(row)-1:
        return {"coefficients": row, "real_roots_with_multiplicity": count}
