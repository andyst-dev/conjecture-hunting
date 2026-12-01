"""Standalone exact verifier for a counterexample to Conjecture 2 (#20829) of
T. Cazenave, "Lemmas and Conjectures in Spectral Graph Theory", arXiv:2611.03879:
    lambda_2 <= mu_1 - 2      for every connected graph,
lambda_2 = second largest adjacency eigenvalue, mu_1 = largest Laplacian eigenvalue.

Does not import any search code. Exact arithmetic only (integers / Fractions):
 * characteristic polynomials by exact Faddeev-LeVerrier over Q (cross-checked with sympy);
 * the char. poly of a real symmetric matrix is real-rooted, so by Descartes' rule the
   number of eigenvalues > q (with multiplicity) equals the number of sign changes of the
   coefficients of p(x+q) (exact for real-rooted polynomials).
Certificate: a rational q with  #{eig(A) > q} >= 2  and  #{eig(L) > q+2} = 0,
hence lambda_2 > q >= mu_1 - 2.
"""
from fractions import Fraction as F
from math import comb
import sys

def graph(k, p):
    """Two copies of K_k minus the edge {a,b}; vertex a of each copy joined by a path with p internal vertices."""
    E = set()
    for off in (0, k):
        for i in range(k):
            for j in range(i+1, k):
                if (i, j) != (0, 1):
                    E.add((off+i, off+j))
    chain = [0] + list(range(2*k, 2*k+p)) + [k]
    for u, v in zip(chain, chain[1:]):
        E.add((min(u, v), max(u, v)))
    return 2*k+p, sorted(E)

def charpoly(M):
    """Faddeev-LeVerrier: returns c[0..n] with det(xI - M) = sum c[i] x^(n-i)."""
    n = len(M)
    c = [F(1)]
    Mk = [[F(0)]*n for _ in range(n)]          # M_0 = 0
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(1, n+1):
        # M_k = M (M_{k-1} + c_{k-1} I)
        B = [[Mk[i][j] + c[-1]*I[i][j] for j in range(n)] for i in range(n)]
        Mk = [[sum(M[i][t]*B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(Mk[i][i] for i in range(n))
        c.append(-tr / k)
    return c

def shift(c, q):
    """coefficients (highest first) of p(x+q) where p has coefficients c (highest first)."""
    n = len(c) - 1
    a = [F(0)]*(n+1)          # a[j] = coefficient of x^j
    for i, ci in enumerate(c):  # term ci * (x+q)^(n-i)
        d = n - i
        for j in range(d+1):
            a[j] += ci * comb(d, j) * q**(d-j)
    return a[::-1]

def eig_above(c, q):
    s = [x for x in shift(c, q) if x != 0]
    return sum(1 for u, v in zip(s, s[1:]) if (u > 0) != (v > 0))

def check(k, p, q):
    n, E = graph(k, p)
    A = [[F(0)]*n for _ in range(n)]
    for u, v in E:
        A[u][v] = A[v][u] = F(1)
    # connectivity
    seen, st = {0}, [0]
    while st:
        u = st.pop()
        for v in range(n):
            if A[u][v] and v not in seen:
                seen.add(v); st.append(v)
    assert len(seen) == n, "not connected"
    L = [[(sum(A[i]) if i == j else -A[i][j]) for j in range(n)] for i in range(n)]
    cA, cL = charpoly(A), charpoly(L)
    try:
        import sympy
        x = sympy.symbols('x')
        for M, c in ((A, cA), (L, cL)):
            ref = sympy.Matrix(M).charpoly(x).all_coeffs()
            assert [F(int(r)) for r in ref] == c, "charpoly mismatch with sympy"
        xcheck = "sympy charpoly agrees"
    except ImportError:
        xcheck = "sympy not available (cross-check skipped)"
    # sanity: total eigenvalue counts
    assert eig_above(cA, F(-10**6)) == n and eig_above(cL, F(-1)) == n
    nA = eig_above(cA, q)
    nL = eig_above(cL, q + 2)
    # distinct eigenvalues of A above q: same count on the squarefree part p/gcd(p,p')
    import sympy
    x = sympy.symbols('x')
    pA = sympy.Poly([sympy.Rational(c.numerator, c.denominator) for c in cA], x)
    sq = sympy.quo(pA, sympy.gcd(pA, pA.diff(x)))
    sqc = [F(int(sympy.fraction(c)[0]), int(sympy.fraction(c)[1])) for c in sq.all_coeffs()]
    nAd = eig_above(sqc, q)
    print(f"  distinct adjacency eigenvalues above q: {nAd} (so lambda_1 > lambda_2 > q under either reading)" if nAd >= 2 else f"  distinct eigenvalues above q: {nAd}")
    ok = nA >= 2 and nL == 0
    print(f"k={k} p={p}: n={n}, m={len(E)}, edges={E}")
    print(f"  q={q}: #eig(A) > q = {nA}  (need >= 2);  #eig(L) > q+2 = {nL}  (need 0);  {xcheck}")
    print("  => lambda_2 > q >= mu_1 - 2: COUNTEREXAMPLE to Conj. 2" if ok else "  => certificate FAILED")
    return ok

if __name__ == "__main__":
    cases = [(4, 3, F(263, 100)), (5, 2, F(365, 100)), (6, 1, F(469, 100))]
    allok = all(check(*c) for c in cases)
    sys.exit(0 if allok else 1)
