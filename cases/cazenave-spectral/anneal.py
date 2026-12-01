"""Simulated annealing (float screen) minimising the slack of a conjecture over connected graphs on n vertices."""
import sys, json, random, math
import numpy as np, networkx as nx
from screen import inv, CONJ
def run(key, n, iters, seed):
    rng = random.Random(seed)
    G = nx.gnp_random_graph(n, rng.uniform(0.2,0.7), seed=rng.randrange(10**9))
    while not nx.is_connected(G):
        G = nx.gnp_random_graph(n, 0.5, seed=rng.randrange(10**9))
    f = lambda H: CONJ[key](inv(H))
    cur = f(G); best = (cur, list(G.edges()))
    T0 = 0.5
    for it in range(iters):
        T = T0*(1-it/iters)+1e-4
        u, v = rng.sample(range(n), 2)
        H = G.copy()
        if H.has_edge(u,v): H.remove_edge(u,v)
        else: H.add_edge(u,v)
        if not nx.is_connected(H): continue
        s = f(H)
        if s < cur or rng.random() < math.exp(-(s-cur)/T):
            G, cur = H, s
            if s < best[0]: best = (s, list(G.edges()))
    return best
if __name__ == '__main__':
    key, n, iters, restarts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    out = []
    for r in range(restarts):
        s, E = run(key, n, iters, 1000*n+r)
        out.append(s)
        if s < -1e-9:
            with open('data/anneal_hits.jsonl','a') as fh:
                fh.write(json.dumps(dict(conj=key, n=n, seed=1000*n+r, slack=s, edges=E))+'\n')
    print(key, n, 'min slack %.5f'%min(out), 'hits', sum(1 for s in out if s < -1e-9), '/', restarts, flush=True)
