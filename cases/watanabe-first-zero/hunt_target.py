"""Three-sheeted lifts of bipartite bases, with exact first-zero comparisons."""
from functools import cache
from itertools import permutations, product
from random import Random

import networkx as nx
from sympy import Poly, intervals, symbols

statement = "A nontrivial connected finite cover with pulled-back positive couplings has a strictly earlier first Lee–Yang zero."
source = "Yusuke Watanabe, arXiv:2612.02542v1, Conjecture 1."
scope = "For each seed 1 through the bound, sample one connected three-lift each of Q3 and K4,4 and three coupling profiles."
x = symbols("x")


def graph(base, seed, sheets):
    edges = [(a,b) for a,b in product(range(4), repeat=2) if base == "K44" or a != b]
    rng = Random(seed)
    perms = list(permutations(range(sheets)))
    while True:
        lifted = [(a*sheets+s, b*sheets+t, (a,b))
                  for a,b in edges for s,t in enumerate(rng.choice(perms))]
        g = nx.Graph()
        g.add_edges_from((a, b+4*sheets) for a,b,_ in lifted)
        if nx.is_connected(g):
            return lifted


def weight(edge, profile):
    # (numerator, denominator) of exp(-2J), the relative weight of a cut edge.
    if profile == 'uniform':
        return 2,3
    if profile == 'blocks':
        return (1,3) if edge[0]//2 != edge[1]//2 else (15,16)
    return [(1,3),(2,3),(4,5),(7,8)][(edge[0]+2*edge[1]) % 4]


def coefficients(edges, side, profile):
    # Evaluate the activity polynomial at a power of 2 larger than the sum of
    # all its scaled coefficients, so its digits recover them without carries.
    width = 2*side + 1 + sum(weight(e,profile)[1].bit_length() for _,_,e in edges)
    factors = []
    for v in range(side):
        adjacent = [(u,weight(e,profile)) for u,w,e in edges if w == v]
        mask = sum(1 << u for u,_ in adjacent)
        table = {}
        for bits in product((0,1), repeat=len(adjacent)):
            key = 0
            same = opposite = 1
            for bit,(u,(a,b)) in zip(bits,adjacent):
                key |= bit << u
                same *= a if bit else b
                opposite *= b if bit else a
            table[key] = same + (opposite << width)
        factors.append((mask,table))
    total = 0
    for subset in range(1 << side):
        value = 1
        for mask,table in factors:
            value *= table[subset & mask]
        total += value << (width*subset.bit_count())
    digit = (1 << width)-1
    return [(total >> (width*i)) & digit for i in range(2*side+1)]


def cosine_poly(row):
    assert row == row[::-1]
    mid = len(row)//2
    value = Poly(row[mid],x)
    prev, cur = Poly(2,x), Poly(x,x)
    for c in row[mid+1:]:
        value += c*cur
        prev,cur = cur,Poly(x,x)*cur-prev
    return value


@cache
def base_poly(base,profile):
    return cosine_poly(coefficients(graph(base,1,1),4,profile))


def controls():
    # Direct enumeration on one edge gives 3+4z+3z².
    assert coefficients([(0,0,(0,0))],1,'uniform') == [3,4,3]
    assert cosine_poly([3,4,3]) == Poly(3*x+4,x)
    for base,profile in product(('cube','K44'),('uniform','blocks','varied')):
        p = base_poly(base,profile)
        assert p.count_roots(0,2) and p.eval(2) and p.eval(0)  # t_G < pi/4


def samples(through):
    return product(range(1,through+1), ('cube','K44'), ('uniform','blocks','varied'))


def violation(sample):
    seed,base,profile = sample
    p = base_poly(base,profile)
    edges = graph(base,seed,3)
    h = cosine_poly(coefficients(edges,12,profile))
    # Joint rational isolation records which polynomial owns the largest root.
    # x=2cos(2t) decreases, so the cover must own that root exclusively.
    _, owners = intervals([p,h])[-1]
    if set(owners) != {1}:
        return {"lift": edges, "base_polynomial": list(map(int,p.all_coeffs())),
                "cover_polynomial": list(map(int,h.all_coeffs()))}
