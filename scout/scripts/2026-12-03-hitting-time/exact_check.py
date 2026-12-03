"""Exact recheck of float-screen winners for A (asymmetry) and HT (hitting time index), against lollipops L(n,k).
Uses cases/tamura-asymmetry-trees/asym.py (exact hitting-time systems, python-flint)."""
import os, sys, networkx as nx
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../cases/tamura-asymmetry-trees'))
from asym import A_and_HT_exact
def lollipop(n,k):
    G=nx.complete_graph(k); 
    for i in range(k-1,n-1): G.add_edge(i,i+1)
    return G
for fn in sys.argv[1:]:
    rows=[l.split() for l in open(fn) if l[0] in 'AH']
    n=None
    for obj,val,g6 in rows[:2]+[r for r in rows if r[0]=='HT'][:2]:
        G=nx.from_graph6_bytes(g6.encode()); n=G.number_of_nodes()
        A,HT=A_and_HT_exact(G)
        lol=[k for k in range(2,n+1) if nx.is_isomorphic(G,lollipop(n,k))]
        print(fn,obj,g6,'float',val,'exact A',A,'HT',HT,'lollipop k' ,lol)
    best={}
    for k in range(2,n+1):
        A,HT=A_and_HT_exact(lollipop(n,k)); best[k]=(A,HT)
    print('max_k A', max(best.items(), key=lambda t:t[1][0]), 'max_k HT', max(best.items(), key=lambda t:t[1][1]))
