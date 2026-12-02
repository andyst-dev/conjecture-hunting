"""Conjecture 4.4 of Claesson, Linusson, Ulfarsson and Verkama."""
from functools import cache

statement = "For each i and k, av_n^k({1324} union B_i) is weakly increasing in n (Conjecture 4.4)."
source = "https://arxiv.org/pdf/2604.01143v2"
scope = "All adjacent lengths 1 <= n < the inclusive bound; all i and attainable k, by saturation in i."


@cache
def distributions(limit):
    # bins[n][i][k] initially counts permutations whose smallest admissible i is i.
    bins = [[[0]*(n*(n-1)//2+1) for _ in range(max(1,n-1))] for n in range(limit+1)]

    def visit(word, inversions, threshold, needed):
        n = len(word)
        bins[n][needed][inversions] += 1
        if n == limit:
            return
        for v in range(threshold+1,n+1):
            # Prepending v to the standardized suffix adds v inversions.
            # Find the largest bottom of a new 213 beginning at v.
            above = False
            bottom = -1
            for x in reversed(word):
                if x >= v:
                    above = True
                elif above and x > bottom:
                    bottom = x
            new_needed = needed+1 if needed else int(bottom >= 0)
            if n+1 == limit:
                bins[limit][new_needed][inversions+v] += 1
            else:
                child = (v,) + tuple(x + (x >= v) for x in word)
                visit(child, inversions+v, max(threshold,bottom), new_needed)

    visit((),0,-1,0)
    for rows in bins:
        for i in range(1,len(rows)):
            rows[i] = [a+b for a,b in zip(rows[i],rows[i-1])]
    return bins


def controls():
    bins = distributions(5)
    assert bins[4][-1] == [1,2,5,6,5,3,1]
    assert bins[5][-1] == [1,2,5,10,16,20,20,15,9,4,1]
    assert sum(bins[5][0]) == 42  # Av(213) automatically avoids 1324.


def samples(through):
    for n in range(1,through):
        for i in range(n):
            yield through,n,i


def violation(sample):
    limit,n,i = sample
    rows = distributions(limit)
    before = rows[n][min(i,len(rows[n])-1)]
    after = rows[n+1][i]
    for k,(a,b) in enumerate(zip(before,after)):
        if b < a:
            return {"inversions":k, "before":a, "after":b}
