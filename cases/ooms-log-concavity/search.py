"""Exact screen using Coll's Euclidean moves and histogram formula."""
from collections import Counter
from math import gcd


def spectrum(a, b):
    moves = []
    while a != b:
        if a > b:
            moves.append("L")
            a -= b
        else:
            moves.append("R")
            b -= a
    assert a == 1
    left, right = Counter({1: 1}), Counter({0: 1})
    for move in reversed(moves):
        total = left + right
        if move == "L":
            left = Counter({k + 1: v for k, v in total.items()})
        else:
            left = Counter({k + 1: v for k, v in left.items()})
            right = total
    counts = Counter()
    for first, second in [(left, left), (left, right), (right, right)]:
        for i, x in first.items():
            for j, y in second.items():
                counts[j - i] += x * y
    counts[0] -= 1
    return [counts[i] for i in range(min(counts), max(counts) + 1)]


def direct(a, b):
    """Use vertex potentials and enumerate allowed matrix entries."""
    size = a + b
    edges = [[] for _ in range(size)]
    for lo, hi, sign in [(0, a, 1), (a, size, 1), (0, size, -1)]:
        for i in range(lo, lo + (hi - lo) // 2):
            j = lo + hi - 1 - i
            edges[i].append((j, sign))
            edges[j].append((i, -sign))
    psi = {0: 0}
    todo = [0]
    while todo:
        i = todo.pop()
        for j, sign in edges[i]:
            if j not in psi:
                psi[j] = psi[i] + sign
                todo.append(j)
    counts = Counter(psi[j] - psi[i] for i in range(size)
                     for j in range(0 if i < a else a, size))
    counts[0] -= 1
    return [counts[k] for k in range(min(counts), max(counts) + 1)]


if __name__ == "__main__":
    assert spectrum(5, 3) == [1, 4, 8, 11, 11, 8, 4, 1]
    for b in range(1, 13):
        for a in range(b, 30):
            if gcd(a, b) == 1:
                assert spectrum(a, b) == direct(a, b)
    checked = 0
    for b in range(129, 161):
        for a in range(b, 4 * b + 1):
            if gcd(a, b) != 1 or min(a % b, b - a % b) <= 3:
                continue
            c = spectrum(a, b)
            assert sum(c) == a*a + a*b + b*b - 1
            for i in range(1, len(c) - 1):
                if c[i] ** 2 <= c[i-1] * c[i+1]:
                    raise RuntimeError((a, b, i, c[i-1:i+2]))
            checked += 1
    print(f"{checked} spectra strictly log-concave internally")
