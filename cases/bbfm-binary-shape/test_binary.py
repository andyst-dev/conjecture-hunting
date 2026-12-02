"""Compare the recurrence with a sum over all multiplicity vectors."""
import unittest
from flint import fmpz_poly
from hunt_target import numerator, controls, first_valley, log_concavity_failure


def by_definition(n):
    x = fmpz_poly([0, 1])
    powers = [2**i for i in range(n.bit_length())]
    def terms(j, remaining):
        if j == 0:
            return (1+x)**(n-remaining)
        k = powers[j]
        return sum((1+x**k)**(n//k-m) * terms(j-1, remaining-m*k)
                   for m in range(remaining//k+1))
    return terms(len(powers)-1, n)


class BinaryTest(unittest.TestCase):
    def test_definition(self):
        for n in range(1, 49):
            self.assertEqual(numerator(n), by_definition(n), n)

    def test_controls(self):
        controls()
        self.assertIsNone(first_valley(fmpz_poly([2,3,3,1])))
        self.assertIsNone(log_concavity_failure(fmpz_poly([1,2,4])))
