"""Print the strongest signals or closest strict misses in a hunt report."""
import argparse
import json
from pathlib import Path


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("report", type=Path)
    cli.add_argument("--exclude", type=Path, nargs="+", help="verified JSONL whose entry IDs to omit")
    cli.add_argument("--near", action="store_true", help="show groups with best margin below zero")
    cli.add_argument("--limit", type=int, default=10)
    args = cli.parse_args()
    if args.limit < 1:
        cli.error("--limit must be positive")
    known = set()
    if args.exclude:
        known = {json.loads(line)["id"] for path in args.exclude for line in path.read_text().splitlines()}
    report = json.loads(args.report.read_text())
    count = 0
    for group in report["groups"]:
        entries = [(i,s) for i,s in group["entries"] if i not in known]
        margin = group["margin"]
        if not entries or margin is None:
            continue
        if (args.near and margin >= 0) or (not args.near and not group["hits"]):
            continue
        ids = ",".join(str(i) for i,_ in entries)
        graph = report["samples"][group["best"]]
        print(f"{ids}  {entries[0][1]}  (a,b,t)={tuple(graph)}  margin={margin:.6g}")
        count += 1
        if count == args.limit:
            break
    if not count:
        print("No matching groups.")


if __name__ == "__main__":
    main()
