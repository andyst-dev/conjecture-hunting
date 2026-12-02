"""Replay corpus inequalities directly from prefix notation using rigorous Arb balls."""
import argparse
from collections import Counter
import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from flint import arb, ctx
import networkx as nx

ctx.prec = 160
DIGEST = "0fe17238cd725ea6237bb24d18c6da48e9d17488b26d79c682ed8c8bcad46aec"
DATA = Path(__file__).parent / "data/hits.jsonl"


@lru_cache(None)
def graph_values(a, b, t):
    if not (1 <= a <= b and t >= 1):
        raise ValueError("require 1 <= a <= b and t >= 1")
    g = nx.complete_bipartite_graph(a, b)
    core = len(g)
    for u in range(core):
        leaves = range(core + t*u, core + t*(u+1))
        g.add_edges_from((u, v) for v in leaves)
    assert nx.is_connected(g)
    # Leaf equations kill all core coordinates. Each core equation then gives
    # one independent zero-sum condition on its t private leaf coordinates.
    for u in range(core):
        leaves = set(range(core + t*u, core + t*(u+1)))
        assert {v for v in g[u] if v >= core} == leaves
        assert all(set(g[v]) == {u} for v in leaves)
    rank = len(g) - core*(t-1)
    products = Counter(g.degree[u]*g.degree[v] for u,v in g.edges)
    randic = sum(count/arb(product).sqrt() for product,count in products.items())
    # Permuting vertices within a core part permutes their private leaves too.
    ecc = [nx.eccentricity(g, v) for v in (0, a, core, core+t*a)]
    return {"rank Adj": arb(rank), "rank laplac Adj": arb(len(g)-1),
            "IndRand Adj": randic, "rad Adj": arb(min(ecc)), "dia Adj": arb(max(ecc))}


@lru_cache(None)
def orbit_values(a, b, t):
    """Count the three edge orbits directly for large witnesses."""
    if not (1 <= a <= b and t >= 1):
        raise ValueError("invalid core or leaf multiplicity")
    core = a + b
    da, db = b+t, a+t
    randic = (a*b / arb(da*db).sqrt() + a*t / arb(da).sqrt()
              + b*t / arb(db).sqrt())
    # A positive core Perron vector extends with leaf value x_core / rho.
    # The core equation gives rho - t/rho = sqrt(a*b).
    rho = (arb(a*b).sqrt() + arb(a*b + 4*t).sqrt()) / 2
    # Attaching leaves increases the core radius by one and diameter by two.
    return {"rank Adj": arb(2*core), "rank laplac Adj": arb(core*(1+t)-1),
            "IndRand Adj": randic, "rad Adj": arb(2 if a == 1 else 3),
            "dia Adj": arb(3 if core == 2 else 4), "large eigen Adj": rho}


def sides(prefix, values):
    tokens = iter(prefix.split())

    def read():
        op = next(tokens)
        if op in ("1", "2"):
            return arb(int(op))
        if op in ("sqrt", "log"):
            value = read()
            return value.sqrt() if op == "sqrt" else value.log()
        if op in ("+", "-", "*", "/", "^"):
            x, y = read(), read()
            if op == "+": return x + y
            if op == "-": return x - y
            if op == "*": return x * y
            if op == "/": return x / y
            return x ** y
        atom = op + " " + next(tokens)
        if atom in ("rank laplac", "large eigen"):
            atom += " " + next(tokens)
        return values[atom]

    assert next(tokens) == "<="
    x, y = read(), read()
    assert next(tokens, None) is None
    return x, y


def source_rows(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("unexpected CSV digest")
    with path.open(encoding="utf-8", newline="") as stream:
        return {int(r["id"]): r for r in csv.DictReader(stream)
                if r["statut"] == "ouverte" and "rank(A)" in r["enonce"] and "Randić" in r["enonce"]}


def candidates(report, source):
    if report["csv_sha256"] != DIGEST:
        raise ValueError("unexpected report source")
    for group in report["groups"]:
        if group["hits"]:
            graph = report["samples"][group["hits"][0]]
            for entry, statement in group["entries"]:
                row = source[entry]
                assert statement == row["enonce"]
                yield dict(id=entry, statement=statement, prefix=row["formule_prefixe"], graph=graph)


def main():
    if not __debug__:
        raise RuntimeError("run without -O to enable certificate consistency checks")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--csv", type=Path, help="also match each certificate to the pinned source")
    cli.add_argument("--report", type=Path, help="certify a hunt report (requires --csv)")
    cli.add_argument("--exclude", type=Path, nargs="+", help="skip IDs in an earlier certificate file when extending a report")
    cli.add_argument("--output", type=Path, help="write verified JSONL to a new file")
    args = cli.parse_args()
    if args.report and not args.csv:
        cli.error("--report requires --csv")
    if args.exclude and not args.report:
        cli.error("--exclude requires --report")
    source = source_rows(args.csv) if args.csv else {}
    if args.report:
        records = list(candidates(json.loads(args.report.read_text()), source))
    else:
        records = [json.loads(line) for path in sorted(DATA.parent.glob("hits*.jsonl"))
                   for line in path.read_text().splitlines()]
    if args.exclude:
        previous = {json.loads(line)["id"] for path in args.exclude for line in path.read_text().splitlines()}
        records = [r for r in records if r["id"] not in previous]
    assert graph_values(1, 1, 1)["IndRand Adj"].overlaps(arb(2).sqrt()+arb(1)/2)
    seen = set()
    for r in records:
        assert r["id"] not in seen
        seen.add(r["id"])
        if args.csv:
            row = source[r["id"]]
            assert (r["statement"], r["prefix"]) == (row["enonce"], row["formule_prefixe"])
        a, b, t = r["graph"]
        if a*b <= 40_000 and "large eigen Adj" not in r["prefix"]:
            values = graph_values(a, b, t)
        else:
            values = orbit_values(a, b, t)
        x, y = sides(r["prefix"], values)
        if not (x.is_finite() and y.is_finite() and x > y):
            raise ValueError(f"uncertified entry {r['id']}: {x} vs {y}")
    if args.output:
        with args.output.open("x", encoding="utf-8") as out:
            for r in sorted(records, key=lambda row: row["id"]):
                print(json.dumps(r, ensure_ascii=False), file=out)
    print(f"{len(seen)} corpus entries certified")


if __name__ == "__main__":
    main()
