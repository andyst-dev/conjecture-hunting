"""Search for a five-class decomposition using Proposition 2 of Diko–Mazák."""
import argparse
import json
from itertools import combinations
from math import gcd

from pysat.solvers import Solver


def decompose(n, steps):
    edges = sorted({tuple(sorted((v, (v + s) % n))) for v in range(n) for s in steps})
    colors = 2 * (len(steps) + 1)

    def var(edge, color):
        return edge * colors + color + 1

    with Solver(name="cadical195") as sat:
        for edge in range(len(edges)):
            choices = [var(edge, c) for c in range(colors)]
            sat.add_clause(choices)
            for x, y in combinations(choices, 2):
                sat.add_clause([-x, -y])
        for v in range(n):
            incident = [i for i, pair in enumerate(edges) if v in pair]
            for c in range(colors):
                for i, j in combinations(incident, 2):
                    sat.add_clause([-var(i, c), -var(j, c)])
                for i in incident:
                    sat.add_clause([-var(i, c)] + [var(j, c ^ 1) for j in incident if i != j])
        if not sat.solve():
            return None
        model = set(sat.get_model())
        return [[edge for i, edge in enumerate(edges)
                 if var(i, c) in model or var(i, c + 1) in model]
                for c in range(0, colors, 2)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("orders", nargs="+", type=int)
    args = parser.parse_args()
    for n in args.orders:
        for steps in combinations(range(1, (n + 1) // 2), 4):
            if gcd(n, *steps) == 1:
                classes = decompose(n, steps)
                print(json.dumps(dict(n=n, steps=steps, classes=classes), separators=(",", ":")), flush=True)
