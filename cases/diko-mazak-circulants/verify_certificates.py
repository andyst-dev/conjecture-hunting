"""Independently check the five even-cycle classes and coverage, using only Python."""
import json
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path


def verify(n, steps, classes):
    expected = {(u, v) for u, v in combinations(range(n), 2)
                if min(v - u, n - (v - u)) in steps}
    assert len(expected) == 4 * n and len(classes) == 5
    for edges in classes:
        adj = defaultdict(set)
        assert edges
        for u, v in edges:
            expected.remove((u, v))
            adj[u].add(v)
            adj[v].add(u)
        assert all(len(neighbors) == 2 for neighbors in adj.values())
        pending = set(adj)
        while pending:
            stack = [pending.pop()]
            length = 0
            while stack:
                v = stack.pop()
                length += 1
                neighbors = adj[v] & pending
                pending.difference_update(neighbors)
                stack.extend(neighbors)
            assert length >= 4 and length % 2 == 0
    assert not expected


if __name__ == "__main__":
    remaining = {(n, s) for n in range(9, 26, 2)
                 for s in combinations(range(1, (n + 1) // 2), 4) if gcd(n, *s) == 1}
    totals = Counter()
    path = Path(__file__).parent / "data" / "certificates.jsonl"
    with path.open() as stream:
        for line in stream:
            record = json.loads(line)
            n, steps = record["n"], tuple(record["steps"])
            remaining.remove((n, steps))
            verify(n, steps, record["classes"])
            totals[n] += 1
    assert not remaining
    print(sorted(totals.items()), "checked:", sum(totals.values()))
