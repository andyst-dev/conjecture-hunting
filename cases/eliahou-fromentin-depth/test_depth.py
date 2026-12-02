"""Reference enumeration from the gapset definition, independent of the tree."""
from itertools import combinations
import unittest
from hunt_target import controls, histogram


def from_gaps(g):
    counts = [0]*(g+2)
    for gaps in combinations(range(1,2*g), g):
        excluded = set(gaps)
        if any(a not in excluded and x-a not in excluded
               for x in gaps for a in range(1,x//2+1)):
            continue
        m = next(i for i in range(1,g+2) if i not in excluded)
        counts[(max(gaps)+m)//m] += 1
    return counts


class DepthTest(unittest.TestCase):
    def test_every_depth(self):
        controls()
        rows = histogram(10)
        for g in range(1,11):
            expected = from_gaps(g)
            self.assertEqual(rows[g][:len(expected)],expected)
            self.assertFalse(any(rows[g][len(expected):]))

    def test_total_counts(self):
        rows = histogram(15)
        self.assertEqual([sum(row) for row in rows],
                         [1,1,2,4,7,12,23,39,67,118,204,343,592,1001,1693,2857])
