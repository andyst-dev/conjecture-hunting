"""Depth-refined Fibonacci inequalities for numerical semigroups."""
from functools import cache
from itertools import accumulate

statement = ("Eliahou–Fromentin Conjecture 5.6 for depth at most d, "
             "and the strict reverse inequality at exact depth five in Remark 5.5.")
source = "https://arxiv.org/pdf/1811.10295"
scope = ("All numerical semigroups of each genus through the inclusive bound; "
         "all distinct depth caps d >= 2, and exact depth five for genus >= 21.")


@cache
def histogram(limit):
    rows = [[0]*(limit+2) for _ in range(limit+1)]
    rows[0][0] = 1
    if not limit:
        return rows
    # Reflected membership bits allow a+b=y to be tested by one intersection.
    # y can reach F+2m during a child update.
    width = 4*limit+4
    positive = (1 << (width+1))-2
    reverse = (1 << width)-1
    def visit(g, m, frobenius, effective, members, reflected):
        rows[g][(frobenius+m)//m] += 1
        if g == limit:
            return
        while effective:
            bit = effective & -effective
            effective ^= bit
            x = bit.bit_length()-1
            child_members = members ^ bit
            child_reverse = reflected ^ (1 << (width-x))
            if x == m:  # The ordinary semigroup loses its first positive integer.
                child_m = m+1
                child_gens = ((1 << child_m)-1) << child_m
            else:
                child_m = m
                child_gens = effective
                y = x+m
                if not (child_members & (child_reverse >> (width-y))):
                    child_gens |= 1 << y
            visit(g+1,child_m,x,child_gens,child_members,child_reverse)

    visit(1,2,1,12,positive ^ 2,reverse ^ (1 << (width-1)))
    return rows


def controls():
    rows = histogram(7)
    assert [sum(r[:4]) for r in rows[5:8]] == [11,20,33]
    assert [r[4] for r in rows[3:6]] == [0,1,0]


def samples(through):
    for g in range(2,through+1):
        # F <= 2g-1 and m >= 2 imply depth <= g.
        for d in range(2,g+1):
            yield through,g,d,"at_most"
        if g >= 21:
            yield through,g,5,"exact"


@cache
def cumulative(limit):
    return [list(accumulate(row)) for row in histogram(limit)]


def violation(sample):
    limit,g,d,mode = sample
    rows = cumulative(limit) if mode == "at_most" else histogram(limit)
    a,b,c = (rows[i][d] for i in (g-2,g-1,g))
    failed = c < a+b if mode == "at_most" else c >= a+b
    if failed:
        return {"counts": [a,b,c], "difference": c-a-b}
