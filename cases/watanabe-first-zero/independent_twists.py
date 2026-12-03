"""Certify all second-edge couplings on dyadic slices of the first edge."""
from itertools import product

from certify_weak_intervals import certify
from weak_twists import controls, source, statement

scope = ("For both bases and layouts fix the first cut weight to every reduced "
         "dyadic fraction of denominator at most 2^bound in (0,1). "
         "Certify strict root ordering for every second cut weight in (0,1).")


def samples(through):
    for exponent in range(1,through+1):
        denominator = 2**exponent
        for numerator in range(1,denominator,2):
            for base,layout in product(('cube','K44'),('adjacent','disjoint')):
                yield base,layout,numerator,denominator


def violation(sample):
    base,layout,num,den = sample
    certify(base,layout,(num,den))
    # Any failed certificate aborts the report; manual inspection would follow.
    return None
