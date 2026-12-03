"""Perturb the alternating strip which minimized the earlier search margin."""
from itertools import combinations
from math import comb

from crossing_strips import expand, margin, source, statement, violation

scope = ("For polygon sizes 32,64,... through the bound, flip zero or one letter "
         "of the alternating word, or two letters among nine evenly spaced indices. "
         "Check lamination endpoints within two boundary edges of either tip.")


def samples(through):
    for n in range(32, through+1, 32):
        length = n-4
        base = "LR" * (length//2)
        spaced = [i*(length-1)//8 for i in range(9)]
        edits = [()] + [(i,) for i in range(length)] + list(combinations(spaced, 2))
        for positions in edits:
            letters = list(base)
            for i in positions:
                letters[i] = "R" if letters[i] == "L" else "L"
            word = "".join(letters)
            tip = 2 + word.count("L")
            for start in range(-2,3):
                for end in range(tip-2,tip+3):
                    yield word, tuple(sorted((start % n, end)))


def controls():
    for k in range(81):
        expected = [comb(k+j+1, 2*j) for j in range(k+2)]
        assert expand("LR"*k, (0,k+2)) == expected
