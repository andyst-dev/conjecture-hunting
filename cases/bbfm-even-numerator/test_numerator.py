import unittest
from flint import fmpz_poly
from hunt_target import numerator, controls


def parts(n, k):
    if n == 0:
        yield fmpz_poly([1])
    for j in range(1,min(k,n)+1):
        factor = fmpz_poly([1]+[0]*(j-1)+[1])
        for tail in parts(n-j,j):
            yield factor*tail


class NumeratorTest(unittest.TestCase):
    def test_partition_sum(self):
        controls()
        for n in range(1,17):
            terms = list(parts(n,n))
            common = fmpz_poly([1])
            for term in terms:
                common = common // common.gcd(term) * term
            self.assertEqual(numerator(n,n),sum(common // t for t in terms))
