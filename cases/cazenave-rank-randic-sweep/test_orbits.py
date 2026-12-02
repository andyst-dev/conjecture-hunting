"""Compare the large-witness formulas to explicit graphs and exact root isolation."""
import random
import unittest

from flint import arb
import networkx as nx
import sympy as sp

from verify_sweep import graph_values, orbit_values


class OrbitTest(unittest.TestCase):
    def test_small_graphs(self):
        rng = random.Random(201666)
        triples = [(1,1,1), (1,4,2), (3,3,1)]
        for _ in range(24):
            a = rng.randint(1,4)
            triples.append((a, rng.randint(a,6), rng.randint(1,3)))
        for a,b,t in triples:
            with self.subTest(graph=(a,b,t)):
                values = orbit_values(a,b,t)
                for k,v in graph_values(a,b,t).items():
                    self.assertTrue(values[k].overlaps(v), k)
                g = nx.complete_bipartite_graph(a,b)
                for u in list(g):
                    for _ in range(t):
                        g.add_edge(u,len(g))
                matrix = sp.Matrix(nx.to_numpy_array(g, dtype=int))
                self.assertEqual(values["rank Adj"], matrix.rank())
                roots = matrix.charpoly().as_poly().intervals(eps=sp.Rational(1,2**170))
                (lo, hi), _ = roots[-1]
                bound = arb(int(lo.p))/int(lo.q)
                upper = arb(int(hi.p))/int(hi.q)
                self.assertTrue(values["large eigen Adj"].overlaps(bound.union(upper)))


if __name__ == "__main__":
    unittest.main()
