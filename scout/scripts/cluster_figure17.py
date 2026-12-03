"""Audit the printed row and the visible triangulation in arXiv:2508.04396v4."""
from functools import cache
from sympy import Poly, expand, symbols

# Clockwise from the left endpoint of the blue arc, following the upper side.
edges = {(1, 11), (2, 11), (3, 11), (3, 10), (4, 10), (4, 9),
         (4, 8), (5, 8), (6, 8), (0, 11)}
edges.update((v, v + 1) for v in range(11))
t, q = symbols("t q")


def edge(a, b):
    return tuple(sorted((a, b)))


@cache
def length(a, b):
    if (a, b) in edges:
        # t = q^(-1/2); the red curve separates vertices 1..6 from the rest.
        return t ** int((1 <= a <= 6) != (1 <= b <= 6))
    for u, v in sorted(edges):
        if (a < u < b < v or u < a < v < b) and edge(a,u) in edges and edge(a,v) in edges:
            side = lambda x, y: length(*edge(x, y))
            return expand((side(a,u)*side(b,v) + side(a,v)*side(b,u)) / side(u,v))
    raise ValueError((a, b))


if __name__ == "__main__":
    printed = [2, 5, 9, 12, 11, 10, 6, 4, 2]
    failures = [(i, a*a, printed[i-1]*printed[i+1])
                for i, a in enumerate(printed[1:-1], 1) if a*a < printed[i-1]*printed[i+1]]
    # The blue arc (0,7) has zero intersections, so its tropical length is 1.
    reconstructed = Poly(length(0, 7).subs(t, 1/q), q)
    # Here t=q^-1 temporarily doubles exponents to avoid fractional powers.
    row = [int(reconstructed.nth(2*i)) for i in range(reconstructed.degree()//2 + 1)]
    assert all(reconstructed.nth(i) == 0 for i in range(1, reconstructed.degree()+1, 2))
    print("Printed failures (degree, square, adjacent product):", failures)
    print("Visible diagram, coefficients ascending:", row)
