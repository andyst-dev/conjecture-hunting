"""Float screen of Conj. 2 on two families; writes data/family_c2.jsonl.
 - barbell B(k,p): two K_k joined by a path with p internal vertices (tight but never negative);
 - D(k,p): two copies of K_k - e, the path attached at an endpoint of the missing edge (counterexamples)."""
import json, networkx as nx
from screen import inv
def D(k, p):
    G = nx.complete_graph(k); G.remove_edge(0, 1)
    H = nx.disjoint_union(G, G); nx.add_path(H, [0] + list(range(2*k, 2*k+p)) + [k]); return H
with open('data/family_c2.jsonl', 'w') as fh:
    for fam, f in (('barbell', nx.barbell_graph), ('D', D)):
        for k in range(3, 41):
            for p in range(0, 9):
                if k > 12 and p not in (0, 1, 8): continue
                x = inv(f(k, p)); s = x['m1'] - 2 - x['l2']
                fh.write(json.dumps(dict(family=fam, k=k, p=p, n=x['n'], l2=x['l2'], mu1=x['m1'], slack=s)) + '\n')
rows = [json.loads(l) for l in open('data/family_c2.jsonl')]
for fam in ('barbell', 'D'):
    r = [x for x in rows if x['family'] == fam]
    neg = [x for x in r if x['slack'] < 0]
    print(fam, len(r), 'graphs; min slack %.3e' % min(x['slack'] for x in r), '; negative:', len(neg),
          '; smallest n with negative slack:', min((x['n'] for x in neg), default=None))
