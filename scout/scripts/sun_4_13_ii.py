"""Pilot target for Sun, Conjecture 4.13(ii)."""
from fractions import Fraction
from functools import lru_cache
from math import comb, isqrt

statement = "For primes p > 5 and n >= 1, (F(p*n)-p*F(n))/(p*n)^2 is p-integral."
source = "Zhi-Wei Sun, arXiv:2505.02767, Conjecture 4.13(ii)."
scope = "All primes p > 5 and positive n with p*n at most the inclusive bound."


@lru_cache(maxsize=None)
def scaled(k):
    # 15^(2k) S_k^(2)(8/15), using symmetry in i and j.
    weights = [comb(k, i)**2 * 8**i * 15**(k-i) for i in range(k+1)]
    return sum(w * (w * comb(2*i, i) + 2 * sum(weights[j] * comb(i+j, j)
                                               for j in range(i)))
               for i, w in enumerate(weights))


def controls():
    x = Fraction(8, 15)
    for k in range(6):
        direct = sum(comb(k,i)**2 * comb(k,j)**2 * comb(i+j,i) * x**(i+j)
                     for i in range(k+1) for j in range(k+1))
        assert Fraction(scaled(k), 225**k) == direct
    assert Fraction(scaled(1), 225) == 1 + 2*x + 2*x*x


def samples(through):
    for p in range(7, through+1):
        if all(p % d for d in range(2, isqrt(p)+1)):
            for n in range(1, through//p+1):
                yield p, n


def violation(sample):
    p, n = sample
    pn = p*n
    modulus = 1
    while pn % p == 0:
        modulus *= p*p
        pn //= p
    inverse = pow(225, -1, modulus)
    power = 1
    total = 0
    for k in range(p*n):
        if k == n:
            prefix = total
        total = (total + (2244*k+1147) * (scaled(k) % modulus) * power) % modulus
        power = power * inverse % modulus
    residue = (total - p*prefix) % modulus
    if residue:
        return {"modulus": modulus, "residue": residue}
