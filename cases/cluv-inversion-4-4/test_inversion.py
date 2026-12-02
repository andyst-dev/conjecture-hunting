"""Brute-force definition via subsequences and the paper's left extensions."""
from itertools import combinations, permutations
import unittest

from hunt_target import distributions, controls, samples


def standardize(values):
    return tuple(sorted(values).index(v) for v in values)


def extend(patterns):
    return {(v,) + tuple(x + (x >= v) for x in p)
            for p in patterns for v in range(len(p)+1)}


class InversionTest(unittest.TestCase):
    def test_controls(self):
        controls()

    def test_saturation_is_included(self):
        rows = distributions(6)
        self.assertEqual(list(samples(6)), [(6,n,i) for n in range(1,6)
                                             for i in range(len(rows[n+1]))])

    def test_every_histogram(self):
        limit = 7
        actual = distributions(limit)
        patterns = [{(1,0,2)}]
        for _ in range(limit-2):
            patterns.append(extend(patterns[-1]))
        for n in range(1,limit+1):
            expected = [[0]*len(row) for row in actual[n]]
            for word in permutations(range(n)):
                contained = {standardize(sub) for size in range(3,n+1)
                             for sub in combinations(word,size)}
                if (0,2,1,3) in contained:
                    continue
                k = sum(a>b for a,b in combinations(word,2))
                for i,row in enumerate(expected):
                    if contained.isdisjoint(patterns[i]):
                        row[k] += 1
            self.assertEqual(actual[n],expected)
