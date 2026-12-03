"""Independent enumeration conditional on the selected connecting-path vertices."""
import unittest
from functools import lru_cache
from itertools import combinations
from flint import fmpz_poly

from mixed_branches import BRANCHES, build, coefficients


@lru_cache(maxsize=None)
def branch_choices(shape, hub_selected):
    parents = BRANCHES[shape]
    all_choices, root_absent = [], []
    for subset in range(1 << len(parents)):
        selected = (subset << 1) | hub_selected
        dominated = selected
        for child, parent in enumerate(parents, 1):
            if selected & (1 << child):
                dominated |= 1 << parent
            if selected & (1 << parent):
                dominated |= 1 << child
        if dominated >> 1 == (1 << len(parents)) - 1:
            monomial = fmpz_poly([0] * subset.bit_count() + [1])
            all_choices.append(monomial)
            if not subset & 1:
                root_absent.append(monomial)
    return sum(all_choices, fmpz_poly()), sum(root_absent, fmpz_poly())


def conditional_counts(sample):
    left, right, a, b, distance = sample
    total = fmpz_poly()
    interior = (1 << distance) - 2
    for selected in range(1 << (distance + 1)):
        covered = selected | (selected << 1) | (selected >> 1)
        if covered & interior != interior:
            continue
        choices = fmpz_poly([0] * selected.bit_count() + [1])
        for hub, shape, count in ((0, left, a), (distance, right, b)):
            any_root, absent = branch_choices(shape, (selected >> hub) & 1)
            ways = any_root ** count
            if not (covered >> hub) & 1:
                ways -= absent ** count
            choices *= ways
        total += choices
    return list(map(int, total))


class MixedTest(unittest.TestCase):
    def test_conditional_counts(self):
        for left, right in combinations(BRANCHES, 2):
            for distance in range(1, 5):
                for a, b in [(1, 2), (3, 1), (20, 20)]:
                    sample = left, right, a, b, distance
                    self.assertEqual(coefficients(build(sample)), conditional_counts(sample), sample)
