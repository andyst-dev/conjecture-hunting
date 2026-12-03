"""Exact scout for arXiv:2612.03860v1, Conjecture 7.2."""
from itertools import accumulate
import networkx as nx


def gaps(transmissions):
    row = sorted(transmissions)
    return list(accumulate(row[-1-i] - row[i] for i in range(len(row)//2)))


def check(n):
    path = gaps(i*(i+1)//2 + (n-1-i)*(n-i)//2 for i in range(n))
    count = 0
    for count, tree in enumerate(nx.nonisomorphic_trees(n), 1):
        # Moving across an edge shortens distances to its child subtree by one
        # and lengthens every other distance by one.
        parent = {child: p for p, child in nx.bfs_edges(tree, 0)}
        sizes = [1]*n
        for child, p in reversed(parent.items()):
            sizes[p] += sizes[child]
        tr = [0]*n
        tr[0] = sum(sizes[child] for child in parent)
        for child,p in parent.items():
            tr[child] = tr[p] + n - 2*sizes[child]
        if count == 1 or n <= 9:
            assert tr == [sum(nx.single_source_shortest_path_length(tree,i).values()) for i in range(n)]
        for k,(value,bound) in enumerate(zip(gaps(tr), path),1):
            if value > bound:
                raise ValueError((n,k,value,bound,list(tree.edges())))
    print(n, count, count*(n//2))


if __name__ == "__main__":
    for order in range(2,18):
        check(order)
