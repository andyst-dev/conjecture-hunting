"""Certify parameter intervals on which the largest cosine roots cannot cross."""
from sympy import Poly, Rational, intervals, symbols

from weak_twists import polynomial, controls, grouped, cosine_poly

b = symbols("b")


def resultant(base, layout, fixed=None):
    # Sylvester determinant: 12 coefficients from the degree-four polynomial
    # and four from the degree-twelve one, each of b-degree at most 2 or 6.
    degree = 48 if fixed is None else 24
    values = []
    for k in range(degree+1):
        p,h = [polynomial(base, layout, lifted, k, 1, fixed) for lifted in (False,True)]
        assert (p.degree(), h.degree()) == (4,12)
        values.append(p.resultant(h))
    result = Poly(0,b,domain='QQ')
    basis = Poly(1,b,domain='QQ')
    for j in range(degree+1):
        result += basis*values[0]
        values = [y-x for x,y in zip(values,values[1:])]
        basis = basis * Poly(b-j,b,domain='QQ') * Rational(1,j+1)
    return result


def ordered(base, layout, point, fixed=None):
    p,h = [polynomial(base, layout, lifted, point.p, point.q, fixed) for lifted in (False,True)]
    assert set(intervals([p,h])[-1][1]) == {1}
    return p,h


def certify_bracket(base, layout, lo, hi, fixed=None):
    # Select a rational between the largest cover root and all base roots
    # and the second-largest cover root. Then certify the whole b-bracket.
    p,h = ordered(base, layout, (lo+hi)/2, fixed)
    pr = p.intervals(eps=Rational(1,10**9))
    hr = h.intervals(eps=Rational(1,10**9))
    lower = max(pr[-1][0][1], hr[-2][0][1])
    upper = hr[-1][0][0]
    assert lower < upper
    split = (lower+upper)/2
    for lifted in (False, True):
        terms = [cosine_poly([int(row[k]) for k in range(25 if lifted else 9)])
                 for row in grouped(base,layout,lifted,fixed)]
        # h(split)<0 guarantees a larger real root. All coefficients of
        # p(split+x)>0 guarantee that p has no root at or above split.
        terms = [poly.to_field().shift(split)
                 for poly in terms]
        for j in (range(1) if lifted else range(5)):
            coeffs = [term.nth(j) for term in terms]
            lows = [min(c*lo**i,c*hi**i) for i,c in enumerate(coeffs)]
            highs = [max(c*lo**i,c*hi**i) for i,c in enumerate(coeffs)]
            if lifted:
                assert sum(highs) < 0
            else:
                assert sum(lows) > 0


def certify(base, layout, fixed=None):
    r = resultant(base,layout,fixed)
    assert not r.is_zero
    roots = r.intervals(eps=Rational(1,10**9), inf=0, sup=1)
    previous = Rational(0)
    interior = [(lo,hi) for (lo,hi),_ in roots if (lo,hi) not in [(0,0),(1,1)]]
    for lo,hi in interior:
        ordered(base,layout,(previous+lo)/2, fixed)
        certify_bracket(base,layout,lo,hi,fixed)
        previous = hi
    ordered(base,layout,(previous+1)/2, fixed)
    return len(interior)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to execute certificate checks.')
    controls()
    for base in ('cube','K44'):
        for layout in ('adjacent','disjoint'):
            print(base, layout, certify(base,layout), 'interior brackets certified; strict throughout (0,1)')
