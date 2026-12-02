"""Cross-check: the two C cop-win tests agree graph by graph (all connected graphs, n <= 9),
and both agree with a slow pure-Python game solver on all connected graphs with n <= 7.
Run from this directory after `sh build.sh`."""
import subprocess, itertools, networkx as nx

def run(prog, n):
    g6 = subprocess.run(["./geng", "-cq", str(n)], capture_output=True, check=True).stdout
    out = subprocess.run([prog, "-v"], input=g6, capture_output=True, check=True).stdout.split()
    return g6.split(), [int(x) for x in out]

def py_copwin(G):
    V = list(G); N = {v: set(G[v]) | {v} for v in V}
    W = {(c, r) for c in V for r in V if c == r}          # robber to move, cop wins
    changed = True
    while changed:
        changed = False
        for c, r in itertools.product(V, V):
            if (c, r) in W: continue
            if all(r2 == c or any((c2, r2) in W for c2 in N[c]) for r2 in N[r]):
                W.add((c, r)); changed = True
    return any(all(any((c2, r) in W for c2 in N[c]) for r in V) for c in V)

for n in range(1, 10):
    g6, a = run("./dismantle", n)
    _, b = run("./copgame", n)
    assert len(a) == len(b) == len(g6) and a == b, n
    if n <= 7:
        py = [int(py_copwin(nx.from_graph6_bytes(s))) for s in g6]
        assert py == a, n
    print(n, len(g6), sum(a), "agree" + (" (+python)" if n <= 7 else ""))
