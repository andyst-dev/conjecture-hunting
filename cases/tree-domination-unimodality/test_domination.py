import unittest
from itertools import combinations, product

import networkx as nx

from hunt_target import coefficients, valley


class DominationTest(unittest.TestCase):
    def test_all_subsets(self):
        for n in range(2, 10):
            for tree in nx.nonisomorphic_trees(n):
                counts = [0] * (n + 1)
                masks = [sum(1 << w for w in [v, *tree[v]]) for v in range(n)]
                for subset in range(1 << n):
                    if all(mask & subset for mask in masks):
                        counts[subset.bit_count()] += 1
                self.assertEqual(coefficients(tree), counts)

    def test_valley_with_plateaus_and_zeros(self):
        for row in product(range(3), repeat=5):
            expected = any(row[i] > row[j] < row[k] for i, j, k in combinations(range(5), 3))
            result = valley(row)
            self.assertEqual(result is not None and result[0] < 0, expected)
