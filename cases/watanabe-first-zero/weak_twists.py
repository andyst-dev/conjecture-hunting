"""Three sheets joined by two weak edges with distinct sheet transpositions."""
from fractions import Fraction
from functools import cache, lru_cache
from itertools import product

from flint import fmpz_poly
import networkx as nx
from sympy import Rational, intervals

from hunt_target import coefficients, cosine_poly, source, statement

scope = ("Cube and K4,4; adjacent or disjoint twisted edges, swaps (01) and (12). "
         "Ordinary cut weight 2/3, twisted cut weight 1-2^(-r), "
         "r a power of two through the bound. Score is a rational lower bound "
         "on the difference of the largest cosine roots.")


def geometry(base, layout):
    edges = [(u,4+v) for u,v in product(range(4), repeat=2) if base == 'K44' or u != v]
    twists = ((0,5), (0,6) if layout == 'adjacent' else (2,7))
    ordinary = [e for e in edges if e not in twists]
    assert nx.is_connected(nx.Graph(ordinary))
    return ordinary, twists


@cache
def cut_counts(base, layout, lifted):
    ordinary, twists = geometry(base, layout)
    # Retain four endpoint spins (possibly repeated) and total activity degree.
    buckets = {}
    for mask in range(256):
        bit = lambda v: (mask >> v) & 1
        key = tuple(bit(v) for e in twists for v in e)
        cut = sum(bit(u) != bit(v) for u,v in ordinary)
        counts = buckets.setdefault(key, [0]*9)
        counts[mask.bit_count()] += 2**cut * 3**(len(ordinary)-cut)
    blocks = {key:fmpz_poly(row) for key,row in buckets.items()}
    sheets = 3 if lifted else 1
    result = {}
    for states in product(blocks, repeat=sheets):
        first = second = 0
        ways = fmpz_poly([1])
        for s,key in enumerate(states):
            other1 = (1,0,2)[s] if lifted else s
            other2 = (0,2,1)[s] if lifted else s
            first += key[0] != states[other1][1]
            second += key[2] != states[other2][3]
            ways *= blocks[key]
        key = first, second
        result[key] = result.get(key, fmpz_poly()) + ways
    return result


@cache
def grouped(base, layout, lifted, fixed=None):
    """Integer coefficient rows in a common weight or in the second weight."""
    sheets = 3 if lifted else 1
    degree = 2*sheets if fixed is None else sheets
    result = [fmpz_poly() for _ in range(degree+1)]
    for (i,j),row in cut_counts(base,layout,lifted).items():
        if fixed is None:
            result[i+j] += row
        else:
            num, den = fixed
            result[j] += row * num**i * den**(sheets-i)
    return result


def polynomial(base, layout, lifted, num, den, fixed=None):
    groups = grouped(base, layout, lifted, fixed)
    row = sum((p * num**k * den**(len(groups)-1-k) for k,p in enumerate(groups)), fmpz_poly())
    return cosine_poly(list(map(int,row)))


def controls():
    for base, layout in product(('cube','K44'), ('adjacent','disjoint')):
        ordinary, twists = geometry(base, layout)
        lift = []
        for u,v in ordinary + list(twists):
            perm = (1,0,2) if (u,v) == twists[0] else (0,2,1) if (u,v) == twists[1] else (0,1,2)
            lift.extend((3*u+s,3*(v-4)+p,(u,v-4)) for s,p in enumerate(perm))
        assert polynomial(base,layout,True,2,3) == cosine_poly(coefficients(lift,12,'uniform'))
        assert polynomial(base,layout,True,1,1) == polynomial(base,layout,False,1,1)**3


def samples(through):
    r = 1
    while r <= through:
        for base, layout in product(('cube','K44'), ('adjacent','disjoint')):
            yield base, layout, r
        r *= 2


@lru_cache(maxsize=1)
def compare(sample):
    base, layout, r = sample
    p,h = [polynomial(base,layout,lifted,2**r-1,2**r) for lifted in (False,True)]
    bounds = intervals([p,h], eps=Rational(1, 2**(r+30)))
    (a,b), owners = bounds[-1]
    if set(owners) != {1}:
        return None
    (c,d) = next(interval for interval, which in reversed(bounds) if 0 in which)
    assert c > 0 and b < 2
    return Fraction(a-d), Fraction(b-c)


def violation(sample):
    if compare(sample) is None:
        return {"first_zero": "cover later than or equal to base"}


def margin(sample):
    return compare(sample)[0]
