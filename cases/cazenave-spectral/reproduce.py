"""Reproduce values stated in arXiv:2611.03879 (exact where the value is algebraic and checkable)."""
import math, numpy as np, networkx as nx
from screen import inv
import sympy as sp
rows = []
def rec(what, paper, ours, ok):
    rows.append((what, paper, ours, ok)); print(('OK  ' if ok else 'FAIL'), what, '| paper:', paper, '| ours:', ours)

# Theorem 1 equality for stars: lambda2 = 0, mu2 = 1
for n in range(3, 9):
    x = inv(nx.star_graph(n-1)); rec(f'Thm1 star S{n}: lambda2, mu2', '0, 1', f"{x['l2']:.12f}, {x['m2']:.12f}", abs(x['l2'])<1e-9 and abs(x['m2']-1)<1e-9)
# Conj 3 equality for K_{a,b}: rk=2, lambda1 = R = sqrt(ab)
for a, b in [(1,1),(1,4),(2,3),(3,5),(4,4)]:
    x = inv(nx.complete_bipartite_graph(a,b)); s = math.sqrt(a*b)
    rec(f'Conj3 K{a},{b}: rk, lambda1, R', f'2, {s:.6f}, {s:.6f}', f"{x['rk']}, {x['l1']:.6f}, {x['R']:.6f}",
        (x['rk']==2 or (a,b)==(1,1) and x['rk']==2) and abs(x['l1']-s)<1e-9 and abs(x['R']-s)<1e-9)
# Conj 4 equality K2; Conj 5 equality K2, K3, P4; Conj 6(iv) both equal at K2; Conj 6(ii) equality stars
x = inv(nx.complete_graph(2)); rec('Conj4 K2: lambda1 = R + mu2', 'equality', f"{x['l1']:.6f} vs {x['R']+x['m2']:.6f}", abs(x['l1']-x['R']-x['m2'])<1e-9)
for nm, G in [('K2', nx.complete_graph(2)), ('K3', nx.complete_graph(3)), ('P4', nx.path_graph(4))]:
    x = inv(G); rec(f'Conj5 {nm}: mu2 + rk = 2m', 'equality', f"{x['m2']+x['rk']:.6f} vs {2*x['m']}", abs(x['m2']+x['rk']-2*x['m'])<1e-9)
x = inv(nx.complete_graph(2))
rec('Conj6(iv a) K2', 'equality', f"{x['R']:.6f} vs {2/3*math.sqrt(x['m'])+1/3:.6f}", abs(x['R']-2/3-1/3)<1e-12)
rec('Conj6(iv b) K2', 'equality', f"{x['R']:.6f} vs {1.5*math.sqrt(x['rk'])+1-1.5*math.sqrt(2):.6f}", abs(x['R']-(1.5*math.sqrt(2)+1-1.5*math.sqrt(2)))<1e-12)
for n in range(3, 9):
    x = inv(nx.star_graph(n-1)); rec(f'Conj6(ii) star S{n}', 'equality', f"{x['m2']**2:.6f} vs {4*x['l2']+1:.6f}", abs(x['m2']**2-4*x['l2']-1)<1e-9)
# Conj 7 equality for even paths: R = rad + sqrt2 - 3/2
for n in [2,4,6,8,10]:
    x = inv(nx.path_graph(n)); rec(f'Conj7 P{n}', 'equality', f"{x['R']:.9f} vs {x['rad']+math.sqrt(2)-1.5:.9f}", abs(x['R']-x['rad']-math.sqrt(2)+1.5)<1e-9)
# Conj 1: two K_80 joined by an edge: R - lambda2 - 1 = 0.012
G = nx.disjoint_union(nx.complete_graph(80), nx.complete_graph(80)); G.add_edge(0, 80)
x = inv(G); v = x['R']-x['l2']-1; rec('Conj1 2K80+e: R - lambda2 - 1', '0.012', f'{v:.5f}', round(v,3)==0.012)
# Conj 2 asymptotically tight on paths: lambda2 -> 2, mu1 -> 4
x = inv(nx.path_graph(400)); rec('Conj2 P400: lambda2, mu1', '->2, ->4', f"{x['l2']:.5f}, {x['m1']:.5f}", abs(x['l2']-2)<1e-3 and abs(x['m1']-4)<1e-3)
# #799714 refuted on complete binary tree with 255 vertices: R ~ 116.1, diam*mu1 ~ 78.6
T = nx.balanced_tree(2, 7); x = inv(T)
rec('#799714 binary tree n=255: R, diam*mu1', '116.1, 78.6', f"{x['R']:.2f}, {x['diam']*x['m1']:.2f} (n={x['n']})", round(x['R'],1)==116.1 and round(x['diam']*x['m1'],1)==78.6)
# Prop 20(f) equality K_n and C4: lambda1 + rad = n
for nm, G in [('K5', nx.complete_graph(5)), ('C4', nx.cycle_graph(4))]:
    x = inv(G); rec(f'Prop20(f) {nm}: lambda1 + rad = n', 'equality', f"{x['l1']+x['rad']:.6f} vs {x['n']}", abs(x['l1']+x['rad']-x['n'])<1e-9)
# Sec 5 equality cases
x = inv(nx.path_graph(3)); rec('#118503 P3: lambda2 = 2(R - sqrt2)', 'equality', f"{x['l2']:.6f} vs {2*(x['R']-math.sqrt(2)):.6f}", abs(x['l2']-2*(x['R']-math.sqrt(2)))<1e-9)
x = inv(nx.complete_graph(2)); rec('#721942 K2: lambda2 = 2 mu2 - 1', 'equality', f"{x['l2']:.6f} vs {2*x['m2']-1:.6f}", abs(x['l2']-2*x['m2']+1)<1e-9)
x = inv(nx.cycle_graph(4)); rec('#869836 C4: rad = rk - log(rad/2)', 'equality', f"{x['rad']} vs {x['rk']-math.log(x['rad']/2):.6f}", abs(x['rad']-x['rk']+math.log(x['rad']/2))<1e-12)
rec('#1356167 C4: rad = 1 + rk - rad/2', 'equality', f"{x['rad']} vs {1+x['rk']-x['rad']/2}", x['rad']==1+x['rk']-x['rad']/2)
# exact check of the star / K_{a,b} spectra with sympy
lam = sp.Matrix(nx.to_numpy_array(nx.complete_bipartite_graph(2,3)).astype(int)).charpoly().as_expr()
rec('K2,3 adjacency charpoly (exact)', 'x^3 (x^2-6)', str(sp.factor(lam)), sp.simplify(lam - sp.Symbol('lambda')**3*(sp.Symbol('lambda')**2-6))==0)
print(sum(r[3] for r in rows), '/', len(rows), 'agree')
