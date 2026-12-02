import random
import unittest

from flint import fmpz_mat
import networkx as nx
import numpy as np

from family import invariants
from hunt import expression, screen


class HarnessTest(unittest.TestCase):
    def test_family_against_graphs(self):
        rng = random.Random(20261202)
        samples = [(1, 1, 1), (1, 1, 3), (1, 6, 1), (3, 3, 1)]
        for _ in range(32):
            a = rng.randint(1, 5)
            samples.append((a, rng.randint(a, 8), rng.randint(1, 4)))
        fast = invariants(samples)
        for i, (a, b, t) in enumerate(samples):
            g = nx.complete_bipartite_graph(a,b)
            for u in list(g):
                for _ in range(t):
                    g.add_edge(u, len(g))
            A = nx.to_numpy_array(g, dtype=int)
            d = A.sum(axis=0)
            L = np.diag(d) - A
            eig_a, eig_l = np.linalg.eigvalsh(A), np.linalg.eigvalsh(L)
            values = dict(rank=fmpz_mat(A.tolist()).rank(), laprank=fmpz_mat(L.tolist()).rank(),
                          randic=sum(1/np.sqrt(d[u]*d[v]) for u,v in g.edges),
                          rad=nx.radius(g), diam=nx.diameter(g), adjtrace=A.trace(),
                          trace=L.trace(), l1=eig_a[-1], l2=eig_a[-2], mu1=eig_l[-1], mu2=eig_l[-2])
            for k,v in values.items():
                self.assertAlmostEqual(fast[k][i], v, places=9, msg=(k,a,b,t))
            for k, v in [('degree', d), ('temp', d/(len(g)-d)),
                         ('weight', [1/np.sqrt(d[u]*d[w]) for u,w in g.edges])]:
                np.testing.assert_allclose(np.unique(fast[k][:,i]), np.unique(v))

    def test_canonicalization_and_domains(self):
        self.assertEqual(expression('2 * (2 * Randić)'), expression('Randić * (2+2)'))
        self.assertNotEqual(expression('rad / diam'), expression('diam / rad'))
        with self.assertRaises(ValueError):
            expression('foo(1)')
        groups = {(expression('1'), expression('sqrt(1 - rank(A))')): [(0,'control')]}
        row, = screen(groups, [(1,1,1)])
        self.assertEqual((row['evaluated'], row['hits'], row['best']), (0, [], None))

    def test_published_control_and_known_refutation(self):
        p4 = invariants([(1,1,1)])
        self.assertAlmostEqual(p4['randic'][0], np.sqrt(2)+0.5)
        groups = {(expression('rank(A)'), expression('2 * (2 * Randić)')): [(881,'control')]}
        row, = screen(groups, [(1,1,1),(15,195,1)])
        self.assertEqual(row['hits'], [1])


if __name__ == '__main__':
    unittest.main()
