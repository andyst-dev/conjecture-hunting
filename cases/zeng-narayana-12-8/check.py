"""Inspect all minors of specified blocks of the four matrices in Conjecture 12.8."""
from functools import cache
from itertools import combinations

from flint import fmpz_poly

q = fmpz_poly([0, 1])


@cache
def gaussian(n, k):
    if not 0 <= k <= n:
        return fmpz_poly()
    if k == 0:
        return fmpz_poly([1])
    return gaussian(n - 1, k - 1) + q**k * gaussian(n - 1, k)


def entry(n, k, kind):
    g = gaussian(n, k)
    if kind == 'B':
        return g*g
    value, remainder = divmod(gaussian(n + 1, k)*g, fmpz_poly([1]*(k + 1)))
    assert not remainder
    return value


def determinants(kind, shifted, row_indices, col_indices):
    matrix = [[entry(i + j if shifted else i, j, kind) for j in col_indices]
              for i in row_indices]

    @cache
    def det(rows, cols):
        if len(rows) == 1:
            return matrix[rows[0]][cols[0]]
        result = fmpz_poly()
        for k, col in enumerate(cols):
            term = matrix[rows[0]][col] * det(rows[1:], cols[:k] + cols[k+1:])
            result += term if k % 2 == 0 else -term
        return result

    return det


def scan(kind, shifted, row_indices, col_indices):
    size = len(row_indices)
    det = determinants(kind, shifted, row_indices, col_indices)
    leading = row_indices == col_indices == tuple(range(size))
    if leading and not shifted:
        example = [0,0,0,2,2,2,1] if kind == 'A' else [0,0,2,6,6,4,1]
        assert det((1,2,3), (0,1,2)) == fmpz_poly(example)
    scans = [(size, range(1, size + 1))]
    if leading:
        scans.insert(0, (7, (2, 3, 4)))
    for bound, orders in scans:
        count = 0
        for order in orders:
            selections = list(combinations(range(bound), order))
            for rows in selections:
                for cols in selections:
                    value = det(rows, cols)
                    if any(c < 0 for c in value):
                        raise ValueError(kind, shifted, [row_indices[i] for i in rows],
                                         [col_indices[j] for j in cols], str(value))
                    count += 1
        print(kind, shifted, row_indices[:bound], col_indices[:bound], count, 'pass', flush=True)
    det.cache_clear()


BLOCKS = [
    (tuple(range(9)), tuple(range(9))),
    ((0, 1, 3, 6, 12, 24), (0, 1, 3, 6, 12, 24)),
    ((12, 13, 15, 18, 22, 28), (0, 2, 4, 6, 9, 12)),
]


if __name__ == '__main__':
    for kind in ('A', 'B'):
        for shifted in (False, True):
            for rows, cols in BLOCKS:
                scan(kind, shifted, rows, cols)
