"""All normalized monotone submodular integral ranks on four labeled elements."""
from functools import lru_cache
from itertools import combinations, product

statement = "Thawinrak 1.2: the lattice-point support counts divided by binom(4,k) are log-concave."
source = "https://arxiv.org/html/2611.35499v1"
scope = "All integral polymatroid rank functions on four labeled elements with each singleton rank at most the inclusive bound."

BITS = (1, 2, 4, 8)
ORDER = sorted(range(1, 16), key=int.bit_count)
PREDS = {s: [s ^ i for i in BITS if i & s] for s in ORDER}


def samples(through):
    f = [0]*16

    def extend(index):
        if index == len(ORDER):
            yield tuple(f)
            return
        s = ORDER[index]
        pred = PREDS[s]
        low = max(f[p] for p in pred)
        high = through if len(pred) == 1 else min(
            f[p]+f[q]-f[p & q] for p,q in combinations(pred, 2))
        for f[s] in range(low, high+1):
            yield from extend(index+1)
    yield from extend(0)


@lru_cache(maxsize=8)
def masks(bound):
    # Each bit represents a point in [0,bound]^4. Prefix unions encode x(S) <= r.
    support = [0]*5
    limits = [[0]*(s.bit_count()*bound+1) for s in range(16)]
    for index, x in enumerate(product(range(bound+1), repeat=4)):
        flag = 1 << index
        support[sum(v > 0 for v in x)] |= flag
        for s in ORDER:
            limits[s][sum(v for i,v in zip(BITS,x) if s & i)] |= flag
    for s in ORDER:
        for k in range(1,len(limits[s])):
            limits[s][k] |= limits[s][k-1]
    return support, limits


def counts(f):
    bound = max(f[i] for i in BITS)
    support, limits = masks(bound)
    feasible = limits[15][f[15]]
    for s in range(1,15):
        feasible &= limits[s][f[s]]
    return [(feasible & group).bit_count() for group in support]


def violation(f):
    c = counts(f)
    for k in range(1,4):
        left = k*(4-k)*c[k]**2
        right = (k+1)*(5-k)*c[k-1]*c[k+1]
        if left < right:
            return dict(k=k, counts=c, left=left, right=right)


def controls():
    neighborhoods = (6,3,13,10)  # Example 5.9, subsets of the four coordinates
    f = [sum(bool(s & t) for t in neighborhoods) for s in range(16)]
    assert counts(f) == [1,9,24,16,1]
    assert violation(f) is None
