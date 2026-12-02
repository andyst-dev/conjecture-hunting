"""Unimodality along the even degrees of the ordinary subsum numerator."""
from functools import cache
from flint import fmpz_poly

statement = "BBFM Conjecture 3: the even-degree coefficient subsequence of num(n,x) is unimodal."
source = "https://arxiv.org/html/2605.10512v1#S3"
scope = "Every ordinary partition numerator from n=1 through the inclusive bound, using consecutive even degrees."
x = fmpz_poly([0,1])


@cache
def denominator(n):
    result = fmpz_poly([1])
    for d in range(1,n+1):
        result *= fmpz_poly.cyclotomic(2*d)**(n//d)
    return result


@cache
def numerator(n,k):
    if n == 0:
        return fmpz_poly([1])
    if k == 0:
        return fmpz_poly()
    if k > n:
        return numerator(n,n)
    factor, rem = divmod(denominator(n), denominator(n-k)*(1+x**k))
    assert not rem
    return numerator(n,k-1) + factor*numerator(n-k,k)


def controls():
    assert numerator(2,2) == 2*(1+x+x*x)
    assert list(numerator(4,4)) == [5,8,15,14,24,20,24,14,15,8,5]


def samples(through):
    return range(1,through+1)


def violation(n):
    p = numerator(n,n)
    descent = None
    for i in range(2,len(p),2):
        if p[i-2] > p[i] and descent is None:
            descent = i-2
        elif p[i-2] < p[i] and descent is not None:
            return {"drop_degrees": [descent,descent+2], "rise_degrees": [i-2,i],
                    "drop": [int(p[descent]),int(p[descent+2])],
                    "rise": [int(p[i-2]),int(p[i])]}
