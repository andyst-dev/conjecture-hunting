"""Run a trusted Python target on a specified finite search space."""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile

CASES = Path(__file__).resolve().parents[1] / "cases"


def load_target(name):
    path = Path(name) if Path(name).suffix == ".py" else CASES / name / "hunt_target.py"
    path = path.resolve()
    if not path.is_file():
        raise ValueError(f"No target at {path}. Use 'list' to see installed targets.")
    # Each CLI process loads one target. Case modules may import sibling libraries.
    sys.path.insert(0, str(path.parent))
    module = runpy.run_path(str(path))
    for key in ("statement", "source", "scope"):
        if not isinstance(module.get(key), str) or not module[key].strip():
            raise ValueError(f"{path} requires a nonempty {key} string")
    for key in ("controls", "samples", "violation"):
        if not callable(module.get(key)):
            raise ValueError(f"{path} requires a {key} function")
    module["target_digest"] = hashlib.sha256(path.read_bytes()).hexdigest()
    return module


def records(target, through):
    if target["controls"]() is not None:
        raise ValueError("controls must raise on failure and return None on success")
    yield dict(type="run", version=1, through=through, **{
        k: target[k] for k in ("statement", "source", "scope", "target_digest")})
    closest = []
    margin = target.get("margin")
    count = hits = 0
    for sample in target["samples"](through):
        count += 1
        detail = target["violation"](sample)
        if detail is not None:
            if not isinstance(detail, dict) or not detail:
                raise ValueError("violation must return None or a nonempty evidence dictionary")
            hits += 1
            yield dict(type="candidate", index=count, sample=sample, evidence=detail)
        elif margin is not None:
            gap = margin(sample)
            if gap is None:
                continue
            if type(gap) not in (int, Fraction) or gap < 0:
                raise ValueError("passing margin must be a nonnegative int, Fraction or None")
            closest.append((gap, count, sample))
            closest.sort(key=lambda entry: entry[:2])
            del closest[5:]
    for gap, index, sample in closest:
        yield dict(type="closest", index=index, sample=sample, margin=str(gap))
    if count == 0:
        raise ValueError("empty search domain for this bound")
    yield dict(type="coverage", tested=count, candidates=hits)


def write_report(target, through, dest):
    dest = dest.resolve()
    if dest.exists():
        raise FileExistsError(f"report already exists: {dest}")
    # Publish only after completing controls, enumeration and serialization.
    out = tempfile.NamedTemporaryFile(dir=dest.parent, mode="w", encoding="utf-8", delete=False)
    temp = Path(out.name)
    try:
        with out:
            for record in records(target, through):
                print(json.dumps(record, ensure_ascii=False, allow_nan=False), file=out)
        os.link(temp, dest)  # exclusive even if a concurrent run just finished
    finally:
        temp.unlink(missing_ok=True)
    return record


def replay(target, path):
    with path.open(encoding="utf-8") as stream:
        header = json.loads(stream.readline())
        through = header["through"]
        if type(through) is not int or through < 1:
            raise ValueError("invalid search bound")
        stream.seek(0)
        for line, expected in enumerate(records(target, through), 1):
            actual = stream.readline()
            # Canonical JSON also distinguishes true from 1 and permits tuple inputs.
            canonical = json.dumps(expected, sort_keys=True, allow_nan=False)
            if not actual or json.dumps(json.loads(actual), sort_keys=True, allow_nan=False) != canonical:
                raise ValueError(f"report mismatch at line {line}")
        if stream.readline():
            raise ValueError("unexpected records after coverage")
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="show available case IDs")
    listing.add_argument("--all", action="store_true", help="include cases with standalone workflows")
    run = commands.add_parser("run", help="check a bounded domain and write a JSONL report")
    verify = commands.add_parser("replay", help="recompute every sample and compare the whole report")
    for sub in (run, verify):
        sub.add_argument("target", help="case ID or path to a trusted Python target")
        sub.add_argument("report", type=Path, help="JSONL report path")
    run.add_argument("--through", required=True, type=int, help="inclusive target-specific bound")
    args = parser.parse_args()
    if args.command == "list":
        if args.all:
            for doc in sorted(CASES.glob("*/CASE.md")):
                mode = "run/replay" if (doc.parent / "hunt_target.py").is_file() else "standalone"
                print(f"{doc.parent.name}\t{mode}\t{doc.relative_to(CASES.parent)}")
            return
        for file in sorted(CASES.glob("*/hunt_target.py")):
            print(file.parent.name)
        return
    if not __debug__:
        parser.error("run without -O so that target controls execute")
    if args.command == "run" and args.through < 1:
        parser.error("--through must be positive")
    try:
        target = load_target(args.target)
        if args.command == "run":
            summary = write_report(target, args.through, args.report)
        else:
            summary = replay(target, args.report)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    print(f"{args.command}: {summary['tested']} samples, {summary['candidates']} candidates")


if __name__ == "__main__":
    main()
