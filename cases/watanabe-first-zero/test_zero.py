from itertools import product
from unittest import TestCase

from hunt_target import base_poly, coefficients, cosine_poly, graph, intervals, weight


class ZeroTest(TestCase):
    def test_all_base_spins(self):
        for base,profile in product(('cube','K44'),('uniform','blocks','varied')):
            edges = graph(base,1,1)
            row = [0]*9
            for spins in product((0,1), repeat=8):
                value = 1
                for u,v,e in edges:
                    cut, aligned = weight(e,profile)
                    value *= cut if spins[u] != spins[4+v] else aligned
                row[sum(spins)] += value
            self.assertEqual(coefficients(edges,4,profile), row)

    def test_trivial_three_cover(self):
        edges = [(3*u+s,3*v+s,e) for u,v,e in graph('cube',1,1) for s in range(3)]
        p = base_poly('cube','uniform')
        lifted = cosine_poly(coefficients(edges,12,'uniform'))
        self.assertEqual(lifted,p**3)
        self.assertEqual(set(intervals([p,lifted])[-1][1]),{0,1})

    def test_independent_couplings(self):
        from unittest.mock import patch
        from weak_twists import geometry, polynomial
        for base,layout in product(('cube','K44'),('adjacent','disjoint')):
            ordinary, twists = geometry(base,layout)
            lift = []
            for u,v in ordinary + list(twists):
                perm = (1,0,2) if (u,v) == twists[0] else (0,2,1) if (u,v) == twists[1] else (0,1,2)
                lift.extend((3*u+s,3*(v-4)+p,(u,v)) for s,p in enumerate(perm))
            weights = {e:(2,3) for e in ordinary}
            weights.update(zip(twists, [(1,4),(7,8)]))
            with patch('hunt_target.weight', lambda edge, _: weights[edge]):
                direct = cosine_poly(coefficients(lift,12,None))
            self.assertEqual(direct, polynomial(base,layout,True,7,8,(1,4)))

    def test_full_square_polynomials(self):
        from flint import fmpq
        from certify_square import bernstein, certify, reduced, symbolic
        from math import comb
        from weak_twists import polynomial
        for base,layout in product(('cube','K44'),('adjacent','disjoint')):
            count, lower = certify(base, layout)
            self.assertGreater(lower, 0)
            for lifted in (False,True):
                symbolic_poly = symbolic(base, layout, lifted)
                direct = polynomial(base,layout,lifted,7,8,(1,4))
                sheets = 3 if lifted else 1
                for coord in range(direct.degree()+1):
                    self.assertEqual(symbolic_poly(coord,fmpq(1,4),fmpq(7,8)) * 32**sheets,
                                     int(direct.eval(coord)))
            _,s = reduced(base,layout)
            degrees = tuple(map(int,s.degrees()))
            basis = []
            for d,at in zip(degrees,[fmpq(1,3),fmpq(2,5),fmpq(3,7)]):
                basis.append([comb(d,i)*at**i*(1-at)**(d-i) for i in range(d+1)])
            terms = list(bernstein(s))
            self.assertEqual(count, len(terms))
            self.assertEqual(sum(c*u*v*w for c,(u,v,w) in zip(terms,product(*basis))),
                             s(1,fmpq(2,5),fmpq(3,7)))
