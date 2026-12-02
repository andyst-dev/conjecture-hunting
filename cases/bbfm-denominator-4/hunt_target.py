"""BBFM Conjecture 4 for the denominator of the ordinary partition sum."""
from flint import fmpz_poly

statement = "For positive n outside {3,5,6,7}, den(n,x) has log-concave coefficients."
source = "https://arxiv.org/html/2605.10512v1#S3"
scope = "Each eligible integer up to the inclusive bound; every internal coefficient is checked."
EXCEPTIONS = {3, 5, 6, 7}


class Denominators:
    """Keep only the latest polynomial in an increasing scan; rewind for smaller inputs."""
    def __init__(self):
        self.n = 0
        self.poly = fmpz_poly([1])

    def at(self, n):
        if n < self.n:
            self.n = 0
            self.poly = fmpz_poly([1])
        while self.n < n:
            self.n += 1
            step = self.n
            while True:
                self.poly = self.poly + self.poly.left_shift(step)
                if step % 2:
                    break
                step //= 2
        return self.poly


denominator = Denominators()


def first_failure(poly):
    coefficients = list(map(int, poly))
    for i in range(1, len(coefficients)-1):
        left, middle, right = coefficients[i-1:i+2]
        if middle*middle < left*right:
            return {"index": i, "coefficients": [left, middle, right]}


def controls():
    x = fmpz_poly([0, 1])
    assert denominator.at(4) == (1+x)**3 * (1+x**2)**2 * (1+x**3) * (1+x**4)
    assert {n for n in range(1, 9) if first_failure(denominator.at(n))} == EXCEPTIONS


def samples(through):
    return (n for n in range(1, through+1) if n not in EXCEPTIONS)


def violation(n):
    return first_failure(denominator.at(n))
