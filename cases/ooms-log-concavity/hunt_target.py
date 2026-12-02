from math import gcd
from search import direct, spectrum

statement = "Every internal Ooms multiplicity squared is at least the product of its neighbors."
source = "https://arxiv.org/html/2609.27153v1"
scope = "All positive coprime block sizes b <= a <= the inclusive bound. One spectrum per pair."


def controls():
    assert spectrum(5, 3) == [1, 4, 8, 11, 11, 8, 4, 1]
    for a,b in samples(12):
        assert spectrum(a,b) == direct(a,b)


def samples(through):
    return ((a,b) for a in range(1, through+1) for b in range(1, a+1) if gcd(a,b) == 1)


def violation(sample):
    a,b = sample
    values = spectrum(a,b)
    for i in range(1,len(values)-1):
        x,y,z = values[i-1:i+2]
        if y*y < x*z:
            assert direct(a,b) == values
            return {"index": i, "triple": [x,y,z]}
