import random
import unittest

import networkx as nx
import numpy as np
from flint import fmpz_mat
from windmills import invariants


class WindmillTest(unittest.TestCase):
    def test_explicit_graphs(self):
        rng = random.Random(234066)
        for n,h in [(2,1),(2,4),(4,1)]+[(2*rng.randint(1,9),rng.randint(1,8)) for _ in range(25)]:
            g = nx.complete_bipartite_graph(n,h)
            g.add_edges_from((i,i+1) for i in range(0,n,2))
            a = nx.to_numpy_array(g,dtype=int)
            d = a.sum(axis=0)
            lap = np.diag(d)-a
            ev, mu = np.linalg.eigvalsh(a), np.linalg.eigvalsh(lap)
            w = [1/np.sqrt(d[u]*d[v]) for u,v in g.edges]
            actual = invariants([(n,h)])
            expected = dict(rank=fmpz_mat(a.tolist()).rank(), randic=sum(w), l1=ev[-1], l2=ev[-2],
                            mu1=mu[-1], mu2=mu[-2], rad=nx.radius(g), diam=nx.diameter(g),
                            trace=lap.trace(), adjtrace=a.trace(), laprank=fmpz_mat(lap.tolist()).rank())
            for key,value in expected.items():
                self.assertAlmostEqual(actual[key][0],value,places=9,msg=(n,h,key))
            for key,v in [('weight',w),('degree',d),('temp',d/(n+h-d))]:
                np.testing.assert_allclose(np.unique(actual[key]),np.unique(v))
