"""Cross-check of the float screen (screen.py: numpy eigvalsh) against exact arithmetic.
For random connected graphs, the float lambda_2 and mu_1 are bracketed exactly: with integer
char. polys (python-flint) and Descartes sign counts on p(x+q) (exact for real-rooted p),
#eig(A) > lambda_2 - eps >= 2, #eig(A) > lambda_2 + eps <= 1 (when lambda_2 is simple), and
#eig(L) > mu_1 - eps >= 1, #eig(L) > mu_1 + eps = 0.  Also R, rank and radius are rechecked."""
import random, math
from fractions import Fraction as F
import networkx as nx, flint
from screen import inv

def above(poly, q):
    # number of roots > q of real-rooted integer poly, via sign changes of poly(x+q) over Q
    x = flint.fmpq_poly([flint.fmpq(q.numerator, q.denominator), 1])
    s = flint.fmpq_poly(poly)(x)
    c = [t for t in s.coeffs() if t != 0]
    return sum(1 for a, b in zip(c, c[1:]) if (a > 0) != (b > 0))

def exact_check(G, eps=F(1, 10**6)):
    n = len(G); H = nx.convert_node_labels_to_integers(G)
    A = flint.fmpz_mat(n, n, [int(H.has_edge(i, j)) for i in range(n) for j in range(n)])
    D = [H.degree(i) for i in range(n)]
    L = flint.fmpz_mat(n, n, [(D[i] if i == j else -int(H.has_edge(i, j))) for i in range(n) for j in range(n)])
    pA, pL = A.charpoly(), L.charpoly()
    x = inv(G)
    l2 = F(x['l2']).limit_denominator(10**9); m1 = F(x['m1']).limit_denominator(10**9)
    ok = above(pA, l2 - eps) >= 2 and above(pL, m1 - eps) >= 1 and above(pL, m1 + eps) == 0
    # lambda_2 simple? then also upper bracket
    if abs(x['l1'] - x['l2']) > 1e-4:
        ok &= above(pA, l2 + eps) <= 1
    ok &= A.rank() == x['rk']
    R = sum(1/math.sqrt(D[u]*D[v]) for u, v in H.edges())
    ok &= abs(R - x['R']) < 1e-12 and nx.radius(H) == x['rad']
    return ok

if __name__ == '__main__':
    rng = random.Random(20261201)
    bad = 0; tested = 0
    while tested < 400:
        n = rng.randint(2, 14); G = nx.gnp_random_graph(n, rng.uniform(0.15, 0.9), seed=rng.randrange(10**9))
        if not nx.is_connected(G): continue
        tested += 1; bad += not exact_check(G)
    from_fam = 0
    for k in range(4, 9):
        for p in range(0, 6):
            G = nx.complete_graph(k); G.remove_edge(0, 1); H = nx.disjoint_union(G, G)
            nx.add_path(H, [0] + list(range(2*k, 2*k+p)) + [k]); bad += not exact_check(H); from_fam += 1
    print(f'{tested} random + {from_fam} family graphs: {bad} mismatches')
    assert bad == 0
