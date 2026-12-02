from functools import lru_cache
from itertools import combinations
from check import determinants, fmpz_poly

statement = "Every minor of each of the four Narayana matrices has nonnegative coefficients."
source = "https://arxiv.org/abs/2610.28691v2"
scope = "All nonempty minors in each leading m by m block, where m is the inclusive size bound."


def controls():
    for kind, coefficients in [('A', [0,0,0,2,2,2,1]), ('B', [0,0,2,6,6,4,1])]:
        det = determinants(kind, False, range(4), range(4))
        assert det((1,2,3), (0,1,2)) == fmpz_poly(coefficients)
        det.cache_clear()


def samples(through):
    indices = range(through)
    for kind in ('A','B'):
        for shifted in (False,True):
            for order in range(1, through+1):
                selections = list(combinations(indices, order))
                for rows in selections:
                    for cols in selections:
                        yield through, kind, shifted, rows, cols


@lru_cache(maxsize=1)
def block(size, kind, shifted):
    return determinants(kind, shifted, range(size), range(size))


def violation(sample):
    size, kind, shifted, rows, cols = sample
    value = block(size, kind, shifted)(rows, cols)
    for degree, coefficient in enumerate(value):
        if coefficient < 0:
            return {"degree": degree, "coefficient": int(coefficient)}
