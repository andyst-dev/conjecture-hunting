"""Screen the pinned open rank/Randić corpus on bipartite cores with leaves."""
import argparse
import ast
import csv
from collections import defaultdict
from functools import lru_cache, reduce
import hashlib
import json
import operator
from pathlib import Path

import numpy as np
from family import invariants

DIGEST = "0fe17238cd725ea6237bb24d18c6da48e9d17488b26d79c682ed8c8bcad46aec"
SPELLINGS = {"rank(A)": "rank", "rank(L)": "laprank", "tr(L)": "trace",
             "tr(A)": "adjtrace", "Randić": "randic", "λ1": "l1", "λ2": "l2",
             "μ1": "mu1", "μ2": "mu2", "deg(v)": "degree", "temp(v)": "temp",
             "w(u,v)": "weight", "max_uv∈E[": "maxe(", "max_v[": "maxv(",
             "]": ")", "^": "**"}
BINARY = {ast.Add: "+", ast.Mult: "*", ast.Sub: "-", ast.Div: "/", ast.Pow: "^"}
OPS = {"+": operator.add, "*": operator.mul, "-": operator.sub,
       "/": operator.truediv, "^": np.power}
ATOMS = set("rank laprank trace adjtrace randic l1 l2 mu1 mu2 degree temp weight rad diam".split())


def expression(source):
    """Whitelist the corpus grammar. Fold integer sums/products and sort their factors."""
    for before, after in SPELLINGS.items():
        source = source.replace(before, after)

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return ("int", node.value)
        if isinstance(node, ast.Name) and node.id in ATOMS:
            return ("var", node.id)
        if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            op = BINARY[type(node.op)]
            args = [visit(node.left), visit(node.right)]
            if op in ("+", "*"):
                flat = [x for arg in args for x in (arg[1:] if arg[0] == op else [arg])]
                ints = [x[1] for x in flat if x[0] == "int"]
                args = [x for x in flat if x[0] != "int"]
                if ints:
                    args.append(("int", reduce(OPS[op], ints)))
                args.sort()
                if len(args) == 1:
                    return args[0]
            return (op, *args)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("log", "sqrt", "maxv", "maxe") and len(node.args) == 1 and not node.keywords:
                return (node.func.id, visit(node.args[0]))
        raise ValueError(f"unsupported expression: {source}")
    return visit(ast.parse(source.strip(), mode="eval").body)


def catalog(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("corpus digest mismatch; review the source version")
    groups = defaultdict(list)
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            s = row["enonce"]
            if row["statut"] == "ouverte" and "rank(A)" in s and "Randić" in s:
                left, right = s.split(" ≤ ")
                groups[expression(left), expression(right)].append((int(row["id"]), s))
    return groups


def evaluator(values):
    @lru_cache(None)
    def evaluate(expr):
        op, *args = expr
        if op == "int":
            return np.float64(args[0])
        if op == "var":
            return values[args[0]]
        parts = [evaluate(x) for x in args]
        if op in OPS:
            result = reduce(OPS[op], parts)
        elif op in ("maxv", "maxe"):
            result = np.max(parts[0], axis=0) if np.ndim(parts[0]) == 2 else parts[0]
        else:
            result = (np.log if op == "log" else np.sqrt)(parts[0])
        return np.where(np.isfinite(result), result, np.nan)
    return evaluate


def screen(groups, samples, invariant_fn=invariants):
    evaluate = evaluator(invariant_fn(samples))
    rows = []
    with np.errstate(all="ignore"):
        for (left, right), entries in groups.items():
            x, y = np.broadcast_arrays(evaluate(left), evaluate(right))
            # Scale first to avoid overflow when subtracting large finite sides.
            scale = np.maximum(1, np.maximum(abs(x), abs(y)))
            margin = x/scale - y/scale
            valid = np.flatnonzero(np.isfinite(margin))
            hits = [int(i) for i in valid if margin[i] > 1e-8]
            best = int(valid[np.argmax(margin[valid])]) if len(valid) else None
            rows.append(dict(entries=entries, evaluated=len(valid), hits=hits, best=best,
                             margin=float(margin[best]) if best is not None else None))
    return sorted(rows, key=lambda r: (r["margin"] is None, -(r["margin"] or 0), r["entries"][0][0]))


def positive_list(arg):
    numbers = sorted(set(map(int, arg.split(","))))
    if min(numbers) < 1:
        raise argparse.ArgumentTypeError("sizes must be positive")
    return numbers


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("csv", type=Path)
    cli.add_argument("output", type=Path, help="new JSON report (exclusive creation)")
    cli.add_argument("--a", type=positive_list, default=positive_list("1,2,3,5,8,13,15,24,35"))
    cli.add_argument("--b", type=positive_list, default=positive_list("1,2,3,5,8,15,24,48,99,171,195,399,999"))
    cli.add_argument("--leaves", type=positive_list, default=[1, 2, 4])
    args = cli.parse_args()
    samples = sorted(((a,b,t) for a in args.a for b in args.b if a <= b for t in args.leaves),
                     key=lambda g: ((g[0]+g[1])*(1+g[2]), g))
    if not samples:
        cli.error("empty graph grid")
    groups = catalog(args.csv)
    rows = screen(groups, samples)
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(dict(csv_sha256=DIGEST, samples=samples, groups=rows), out,
                  ensure_ascii=False, allow_nan=False)
    print(f"{sum(map(len,groups.values()))} entries, {len(rows)} groups, {len(samples)} graphs, "
          f"{sum(bool(r['hits']) for r in rows)} groups with screening hits")


if __name__ == "__main__":
    main()
