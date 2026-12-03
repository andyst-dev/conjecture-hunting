"""Distinguished arcs crossing all initial diagonals of a triangulated disk."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from random import Random

from flint import fmpz_poly
from hunt_target import polynomials, source, statement

scope = ("Start at ear 0 and advance either frontier endpoint until the opposite ear. "
         "All turn words and admissible lamination endpoint pairs through 17 sides; "
         "above 17, structured and seeded words with selected endpoint pairs per word.")


def endpoint_pairs(n):
    return [(i,j) for i,j in combinations(range(n), 2) if 1 < j-i < n-1]


def samples(through):
    for n in range(4, through+1):
        ends = endpoint_pairs(n)
        if n <= 17:
            for turns in product("LR", repeat=n-4):
                for pair in ends:
                    yield "".join(turns), pair
        else:
            rng = Random(261202+n)
            patterns = ["L", "LR", "LLR", "LLRR", "LLLLR", "LLRRR"]
            words = {(p*n)[:n-4] for p in patterns}
            words.update("".join(rng.choices("LR", k=n-4)) for _ in range(48))
            for word in sorted(words):
                tip = 2 + word.count("L")
                near_arc = {(i,j) for i in (0,n-1) for j in (tip-1,tip)}
                near_arc = {tuple(sorted(pair)) for pair in near_arc}
                for pair in sorted(set(rng.sample(ends, 12)) | (near_arc & set(ends))):
                    yield word, pair


def expand(word, pair):
    n = len(word)+4
    i,j = pair

    def crosses(a,b):
        return int((i<a<=j) != (i<b<=j))

    a,b = 1,n-1
    left = right = fmpz_poly([1])
    # Last triangle introduces the tip, the sole remaining interior vertex.
    for turn in word + "L":
        c = a+1 if turn == "L" else b-1
        total = crosses(0,c) + crosses(a,b)
        lshift = total - crosses(0,a) - crosses(b,c)
        rshift = total - crosses(0,b) - crosses(a,c)
        assert lshift in (0,2) and rshift in (0,2)
        result = left.left_shift(lshift//2) + right.left_shift(rshift//2)
        if turn == "L":
            a,left = c,result
        else:
            b,right = c,result
    return list(map(int, result))


def controls():
    for word, pair in samples(7):
        a,b = 1,len(word)+3
        diagonals = [(a,b)]
        for turn in word:
            a += turn == "L"
            b -= turn == "R"
            diagonals.append((a,b))
        expected = polynomials(len(word)+4, diagonals, pair)[0,a+1]
        assert expand(word,pair) == list(expected)


@lru_cache(maxsize=1)
def assess(sample):
    row = expand(*sample)
    best = None
    for k in range(1,len(row)-1):
        product_neighbors = row[k-1]*row[k+1]
        if product_neighbors:
            score = Fraction(row[k]**2-product_neighbors, product_neighbors)
            if best is None or score < best[0]:
                best = score,k
    return best,row


def margin(sample):
    best,_ = assess(sample)
    return best[0] if best else None


def violation(sample):
    best,row = assess(sample)
    if best and best[0] < 0:
        return {"degree": best[1], "coefficients": row}
