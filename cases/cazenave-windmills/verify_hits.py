"""Rebuild every flagged graph and certify the four corpus inequalities."""
import argparse
from collections import Counter
import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from flint import arb, ctx, fmpz_mat
import networkx as nx

PREFIX = {
    234066: "<= rank Adj * + 2 IndRand Adj sqrt sqrt rank Adj",
    1150409: "<= rank Adj * IndRand Adj ^ + 1 2 rad Adj",
    1161391: "<= rank Adj * + 1 2 ^ IndRand Adj rad Adj",
    1220031: "<= rank Adj ^ * IndRand Adj + 1 2 rad Adj",
}
ctx.prec = 128


@lru_cache(None)
def measure(n,h):
    assert n >= 2 and n % 2 == 0 and h >= 1
    g = nx.complete_bipartite_graph(n,h)
    g.add_edges_from((i,i+1) for i in range(0,n,2))
    assert nx.is_connected(g)
    rank = fmpz_mat(nx.to_numpy_array(g,dtype=int).tolist()).rank()
    products = Counter(g.degree[u]*g.degree[v] for u,v in g.edges)
    randic = sum(count/arb(product).sqrt() for product,count in products.items())
    return rank, randic, nx.radius(g)


def verify(entry,n,h):
    rank,r,radius = measure(n,h)
    bounds = {234066: (2+r)*arb(rank).sqrt().sqrt(), 1150409: r*3**radius,
              1161391: 3*r**radius, 1220031: (3*r)**radius}
    if not arb(rank) > bounds[entry]:
        raise ValueError((entry,n,h,rank,bounds[entry]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--csv",type=Path)
    args = cli.parse_args()
    data = Path(__file__).parent / "data/hits.jsonl"
    rows = [json.loads(line) for line in data.read_text().splitlines()]
    assert len(rows) == len(PREFIX) and {r["id"] for r in rows} == PREFIX.keys()
    if args.csv:
        assert hashlib.sha256(args.csv.read_bytes()).hexdigest() == "0fe17238cd725ea6237bb24d18c6da48e9d17488b26d79c682ed8c8bcad46aec"
        with args.csv.open(encoding="utf-8",newline="") as f:
            source = {int(r["id"]):r for r in csv.DictReader(f) if int(r["id"]) in PREFIX}
        for row in rows:
            record = source[row["id"]]
            assert (record["enonce"],record["formule_prefixe"],record["statut"]) == (
                row["statement"],PREFIX[row["id"]],"ouverte")
    # Generalized windmill Wm(6,1) from Akbari et al., Proposition 7.
    assert measure(10,3)[1].overlaps(arb(5)/4 + 3*arb(10).sqrt()/2)
    for row in rows:
        assert row["graphs"] and len(set(map(tuple,row["graphs"]))) == len(row["graphs"])
        for n,h in row["graphs"]:
            verify(row["id"],n,h)
        print(row["id"],len(row["graphs"]),"certified")
