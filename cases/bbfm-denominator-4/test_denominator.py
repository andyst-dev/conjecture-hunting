"""Recompute the monic LCM directly over integer partitions for small orders."""
import unittest
from flint import fmpz_poly
from hunt_target import Denominators, controls, first_failure


def subsum_products(remaining, largest):
    if not remaining:
        yield fmpz_poly([1])
    for k in range(1, min(remaining, largest)+1):
        factor = fmpz_poly([1] + [0]*(k-1) + [1])
        for rest in subsum_products(remaining-k, k):
            yield factor*rest


class DenominatorTest(unittest.TestCase):
    def test_definition(self):
        sequence = Denominators()
        for n in [*range(1, 21), 8, 2, 15]:
            expected = fmpz_poly([1])
            for part in subsum_products(n, n):
                expected = (expected // expected.gcd(part)) * part
            self.assertEqual(sequence.at(n), expected)

    def test_controls_and_equality(self):
        controls()
        self.assertIsNone(first_failure(fmpz_poly([1, 2, 4])))
        self.assertEqual(first_failure(fmpz_poly([2, 1, 1]))["index"], 1)
