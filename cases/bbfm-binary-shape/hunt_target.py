"""BBFM journal Conjectures 6 and 7 for the binary-partition numerator."""
from flint import fmpz_poly

statement = "The binary subsum numerator is unimodal for n >= 2 and log-concave for n >= 6."
source = "https://doi.org/10.1007/s11139-026-01419-0"
scope = "One (conjecture, n) per applicable positive integer through the bound. Weak inequalities."

X = fmpz_poly([0, 1])
# P_(2m+1) = P_(2m), so only even-index polynomials need storage.
even = [fmpz_poly([1])]


def numerator(n):
    while len(even) <= n // 2:
        m = len(even)
        order = 2*m
        with_one = even[-1]
        step = 2
        while order % step == 0:
            with_one = with_one + with_one.left_shift(step)
            step *= 2
        without_one = (1+X)**order * even[m//2](X*X)
        even.append(with_one + without_one)
    return even[n//2]


def first_valley(poly):
    descent = None
    for i in range(1, len(poly)):
        if poly[i-1] > poly[i] and descent is None:
            descent = i-1
        elif poly[i-1] < poly[i] and descent is not None:
            return {"down_at": descent, "up_at": i-1,
                    "down": [int(poly[descent]), int(poly[descent+1])],
                    "up": [int(poly[i-1]), int(poly[i])]}


def log_concavity_failure(poly):
    coefficients = list(poly)
    for i in range(1, len(coefficients)-1):
        a, b, c = coefficients[i-1:i+2]
        if b*b < a*c:
            return {"index": i, "coefficients": [int(a), int(b), int(c)]}


def controls():
    assert list(numerator(4)) == [4,10,18,18,20,18,18,10,4]
    assert first_valley(numerator(4)) is None
    assert log_concavity_failure(numerator(4)) == {"index": 3, "coefficients": [18, 18, 20]}
    assert first_valley(fmpz_poly([3,2,2,3]))["up_at"] == 2


def samples(through):
    for n in range(2, through+1):
        yield 6, n
        if n >= 6:
            yield 7, n


def violation(sample):
    conjecture, n = sample
    poly = numerator(n)
    return first_valley(poly) if conjecture == 6 else log_concavity_failure(poly)
