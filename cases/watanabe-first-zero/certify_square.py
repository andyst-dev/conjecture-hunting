"""Certify strict first-zero ordering on the full open square of marked cut weights."""
from itertools import product
from math import comb

from flint import fmpq_mpoly_ctx, fmpq

from weak_twists import controls, cosine_poly, cut_counts

ctx = fmpq_mpoly_ctx.get(('x','a','b'), ordering='lex')
x,a,b = ctx.gens()


def symbolic(base,layout,lifted):
    terms = {}
    for (i,j), activity in cut_counts(base,layout,lifted).items():
        row = [int(activity[k]) for k in range(25 if lifted else 9)]
        for (k,),c in cosine_poly(row).terms():
            terms[k,i,j] = int(c)
    return ctx.from_dict(terms)


def reduced(base,layout):
    p = symbolic(base,layout,False)
    h = symbolic(base,layout,True)
    # The leading coefficient in x is constant, so multivariate lex division
    # agrees with Euclidean division in x over the parameter polynomial ring.
    q,r = divmod(h,p)
    assert h == q*p+r and r.degrees()[0] < 4
    factor = (1-a)*(1-b)
    s,rem = divmod(-r,factor)
    assert not rem
    return p,s


def bernstein(poly):
    """Tensor Bernstein coefficients on 1/2 <= x <= 2 and 0 <= a,b <= 1."""
    unit = poly.compose((1+3*x)/2,a,b)
    degrees = tuple(map(int,unit.degrees()))
    monomials = unit.to_dict()
    for index in product(*(range(d+1) for d in degrees)):
        value = fmpq(0)
        for powers, c in monomials.items():
            for i,k,d in zip(index,powers,degrees):
                if k > i:
                    break
                c = c * fmpq(comb(i,k),comb(d,k))
            else:
                value += c
        yield value


def certify(base,layout):
    p,s = reduced(base,layout)
    assert p.degrees() == (4,1,1)
    assert all(p(fmpq(1,2),u,v) < 0 for u,v in product((0,1),repeat=2))
    coeffs = list(bernstein(s))
    assert min(coeffs) > 0, min(coeffs)
    return len(coeffs), min(coeffs)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to execute certificate checks.')
    controls()
    for base,layout in product(('cube','K44'),('adjacent','disjoint')):
        print(base,layout,certify(base,layout))
