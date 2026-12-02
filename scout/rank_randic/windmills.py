"""Screen the remaining open rank/Randić entries on joined matchings and hubs."""
import argparse
import json
from pathlib import Path

import numpy as np
from hunt import catalog, screen

BASELINE = Path(__file__).resolve().parents[2] / "cases/cazenave-rank-randic-sweep/data"


def invariants(samples):
    n, h = np.array(samples, dtype=float).T
    if np.any(n < 2) or np.any(n % 2) or np.any(h < 1):
        raise ValueError("require positive even n and positive h")
    order = n+h
    degrees = np.stack((h+1, n))
    weights = np.stack((1/(h+1), 1/np.sqrt(n*(h+1))))
    # On the two constant blocks the adjacency eigenvalues solve x²-x-nh=0.
    # The matching also contributes +1 (n/2-1 times) and -1 (n/2 times).
    return dict(rank=n+1, randic=n/2*weights[0]+n*h*weights[1],
                l1=(1+np.sqrt(1+4*n*h))/2,
                l2=np.where(n>=4, 1, np.where(h>1, 0, -1)),
                mu1=order, mu2=np.maximum(h+2, np.where(h>1, n, 0)),
                rad=np.where((h==1)|(n==2),1,2), diam=np.where(order==3,1,2),
                trace=n+2*n*h, adjtrace=0*n, laprank=order-1,
                degree=degrees, temp=degrees/(order-degrees), weight=weights)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("csv", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    known = {json.loads(line)["id"] for name in ("hits.jsonl", "hits-wave2.jsonl")
             for line in (BASELINE/name).read_text().splitlines()}
    groups = {key: [(i,s) for i,s in entries if i not in known]
              for key,entries in catalog(args.csv).items()}
    groups = {key: entries for key,entries in groups.items() if entries}
    samples = sorted(((n,h) for n in range(2,101,2) for h in range(1,33)),
                     key=lambda g: (sum(g),g))
    rows = screen(groups, samples, invariants)
    count = 0
    with args.output.open("x", encoding="utf-8") as out:
        for row in rows:
            if row["hits"]:
                for i,s in row["entries"]:
                    print(json.dumps(dict(id=i, statement=s, graphs=[samples[j] for j in row["hits"]]),
                                     ensure_ascii=False), file=out)
                    count += 1
    print(f"{sum(map(len,groups.values()))} entries, {len(samples)} graphs, {count} flagged IDs")


if __name__ == "__main__":
    main()
