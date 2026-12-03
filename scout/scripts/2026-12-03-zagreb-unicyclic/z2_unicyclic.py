"""Float screen: largest eigenvalue of the second Zagreb matrix (entry d_i*d_j on edges) over all unicyclic graphs
read as graph6 from `geng -cq n n:n`. Prints the two largest values with graph6 and the cycle-vertex degrees.
Screening only (numpy eigvalsh); used to test the conjecture of Jiang-Zuo-Wang-Jahanbani, MATCH 97 (2027) 733-736.
Usage (from this folder): ../../../cases/copwin-count-a220840/geng -cq 12 12:12 | python3 z2_unicyclic.py 12"""
import sys, numpy as np, networkx as nx
n = int(sys.argv[1]); res = []; cnt = 0
for line in sys.stdin:
    cnt += 1
    G = nx.from_graph6_bytes(line.strip().encode()); A = nx.to_numpy_array(G); d = A.sum(1)
    res.append((np.linalg.eigvalsh(A * np.outer(d, d))[-1], line.strip()))
res.sort(reverse=True)
for r, g in res[:2]:
    G = nx.from_graph6_bytes(g.encode()); cyc = nx.cycle_basis(G)[0]
    print(n, cnt, round(float(r), 6), g, 'cycle_length', len(cyc), 'cycle_degrees', sorted(G.degree(v) for v in cyc), flush=True)
