from itertools import combinations
from unittest import TestCase

from sympy import Matrix, cancel, prod, symbols
from hunt_target import polynomials, samples


class PolygonTest(TestCase):
    def test_printed_matrix(self):
        # Example 4. Flip arcs 1 through 5 in their crossing order.
        B = Matrix([[0,-1,0,0,0], [1,0,1,0,0], [0,-1,0,1,0],
                    [0,0,-1,0,1], [0,0,0,-1,0], [-1,1,0,-1,0]])
        q = symbols("q")
        variables = [1]*5 + [q]
        for k in range(5):
            column = list(zip(variables, B[:,k]))
            variables[k] = cancel((prod(x**max(0,b) for x,b in column)
                                   + prod(x**max(0,-b) for x,b in column)) / variables[k])
            B = Matrix(6, 5, lambda i,j: -B[i,j] if k in (i,j) else
                       B[i,j] + max(B[i,k],0)*max(B[k,j],0) - max(-B[i,k],0)*max(-B[k,j],0))
        self.assertEqual(variables[4], 2*q**2 + 5*q + 2)

    def test_all_quadrilaterals(self):
        # Unnormalize at t=2, q=1/4 and check ordinary Ptolemy even when
        # both crossing diagonals are outside the initial triangulation.
        from fractions import Fraction
        for n, diagonals, (i,j) in samples(7):
            values = {}
            for (a,b), poly in polynomials(n, diagonals, (i,j)).items():
                value = sum(int(c)*Fraction(1,4)**k for k,c in enumerate(poly))
                values[a,b] = value * 2**((i<a<=j) != (i<b<=j))
            for a,b,c,d in combinations(range(n),4):
                self.assertEqual(values[a,c]*values[b,d],
                                 values[a,b]*values[c,d] + values[a,d]*values[b,c])

    def test_restrict_to_crossed_triangles(self):
        from crossing_strips import expand
        for n, diagonals, pair in samples(7):
            values = polynomials(n, diagonals, pair)
            for (start, end), expected in values.items():
                crossed = [(a,b) for a,b in diagonals
                           if a < start < b < end or start < a < end < b]
                if not crossed:
                    self.assertEqual(list(expected), [1])
                    continue
                vertices = {start, end}
                for e in crossed:
                    vertices.update(e)
                ordered = sorted(vertices, key=lambda x: (x-start) % n)
                sides = {tuple(sorted((ordered.index(a), ordered.index(b)))) for a,b in crossed}
                a,b = 1,len(ordered)-1
                word = []
                self.assertIn((a,b), sides)
                while b-a > 2:
                    if (a+1,b) in sides:
                        a += 1
                        word.append("L")
                    else:
                        b -= 1
                        self.assertIn((a,b), sides)
                        word.append("R")
                inside = [pair[0] < v <= pair[1] for v in ordered]
                ends = tuple(i for i in range(len(inside)) if inside[i-1] != inside[i])
                # Cut positions are the edges preceding the sign changes.
                clipped = sorted((i-1) % len(inside) for i in ends) or (0,0)
                self.assertEqual(expand("".join(word), clipped), list(expected))
