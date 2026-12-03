import json
from math import comb
from pathlib import Path
from unittest import TestCase

from hunt_target import coefficients, root_intervals


def by_ehrhart_counts(n):
    # Independently generate all ideals from those of the preceding Boolean lattice.
    ideals = [0, 1]
    for rank in range(n):
        ideals = [bottom | (top << (1 << rank)) for bottom in ideals for top in ideals
                  if top & bottom == top]
    d = 1 << n
    # A height-k map corresponds to a weak chain of k ideals. A subset zeta
    # transform sums weak chains ending inside each ideal, in natural label order.
    counts = {ideal: int(ideal == 0) for ideal in ideals}
    values = [1]
    for _ in range(d):
        for x in range(d):
            bit = 1 << x
            for ideal in ideals:
                if ideal & bit:
                    counts[ideal] += counts.get(ideal ^ bit, 0)
        values.append(sum(counts.values()))
    row = [sum((-1)**j * comb(d+1,j) * values[k-j] for j in range(k+1))
           for k in range(d+1)]
    while row[-1] == 0:
        row.pop()
    return row


class BooleanTest(TestCase):
    def test_saved_rows(self):
        saved = json.loads((Path(__file__).parent/'data/polynomials.json').read_text())
        totals = [1, 2, 48, 1680384, 14807804035657359360]
        for n, total in enumerate(totals, 1):
            row = coefficients(n)
            self.assertEqual(row, by_ehrhart_counts(n))
            self.assertEqual(sum(row), total)
            self.assertEqual(saved[n-1]['coefficients'], row)
            intervals = root_intervals(row)
            self.assertTrue(all(b <= 0 and m == 1 for (_, b), m in intervals))
            self.assertEqual(len(intervals), len(row)-1)
            self.assertEqual(saved[n-1]['intervals'],
                             [[str(a),str(b),int(m)] for (a,b),m in intervals])
