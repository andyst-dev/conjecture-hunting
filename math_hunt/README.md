# Searching a mathematical conjecture

Use one command to enumerate a finite family, check a statement, record every candidate and replay the computation. Run the commands from the repository root with the project’s Python environment.

```sh
.venv/bin/python -m math_hunt list
.venv/bin/python -m math_hunt run zeng-narayana-12-8 minors.jsonl --through 5
.venv/bin/python -m math_hunt replay zeng-narayana-12-8 minors.jsonl
```

Use `list --all` for the full case inventory. Each row gives the case ID, whether it supports `run/replay` or has a standalone workflow, and the path to its reproduction instructions. Plain `list` prints only runnable target IDs.

The example checks all 1,004 nonempty minors across the four leading 5 × 5 blocks of Zeng’s matrices. The bound has a mathematical meaning specific to each target.

| Case ID | One sample | Inclusive bound |
|---|---|---|
| bbfm-binary-shape | One binary numerator and one journal conjecture (6 or 7) | Largest n |
| tamura-asymmetry-trees | One unlabeled tree on at least four vertices | Largest tree order |
| tree-domination-unimodality | One tree | Maximum paths per hub, plus small trees through order min(bound, 10) |
| watanabe-first-zero | One seeded lift and coupling profile | Largest seed, six comparisons per seed |
| thawinrak-support | Integral rank function on four labeled elements | Maximum singleton rank |
| bbfm-even-numerator | Even-degree coefficients of the ordinary numerator | Largest n |
| bbfm-denominator-4 | Ordinary partition denominator polynomial | Largest n, excluding 3, 5, 6, 7 |
| cluster-single-lamination | One triangulation and lamination, checking all diagonals | Largest polygon order (exhaustive through eight sides) |
| boolean-lattice-roots | One Boolean lattice | Maximum rank n |
| cluv-inversion-4-4 | One adjacent-length comparison for a permutation avoidance class | Largest permutation length |
| eliahou-fromentin-depth | One depth-refined Fibonacci inequality for numerical semigroup counts | Largest genus |
| cherukupally-a-n | Integer n with n ≥ 2 | Largest n |
| ooms-log-concavity | Coprime positive block sizes b ≤ a | Largest a |
| zeng-narayana-12-8 | One minor of one polynomial matrix | Leading block size |
| cazenave-rank-randic-1128 | A clique with a private leaf at each vertex | Clique size |

## Add a statement

Create `cases/<case-id>/hunt_target.py` to register a target automatically, or pass a trusted local Python file directly. Translate the mathematical statement and its hypotheses explicitly. For example, this runnable control checks a classical conjecture with a known failure.

```python
from math import isqrt

statement = "Every Fermat number is prime."
source = "Historical calibration example: Euler's factor 641 of F_5."
scope = "F_n for every integer n from 0 through the inclusive bound."

def controls():
    assert [2**(2**n) + 1 for n in range(4)] == [3, 5, 17, 257]

def samples(through):
    return range(through + 1)

def violation(n):
    number = 2**(2**n) + 1
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return {"divisor": divisor, "cofactor": number // divisor}
    return None
```

Save the example as `fermat.py` and run `python -m math_hunt run ./fermat.py fermat.jsonl --through 5`. The witness contains n = 5 and the factors 641 and 6700417. Trial division is suitable for this small control.

A target has three text fields and three functions. Keep the generator deterministic, encode every sample and evidence record using JSON-compatible data, and state whether the generator exhausts its domain or only samples it. Use the generator to enforce hypotheses such as coprimality. For randomized searches, use and record a fixed seed. Controls must raise on failure and return None on success. A checker returns None when the sample passes and a nonempty evidence dictionary when it fails. Exceptions abort the run. Existing case algorithms can be imported from sibling files.

## Read a report

The first JSONL record stores the statement, source, scope, inclusive bound and SHA-256 of the target file. It fingerprints that adapter only. The remaining records give every candidate with its input, followed by a final count of completed samples and candidates. Output uses a fresh file and becomes visible only after the run succeeds. A zero count of candidates applies only to the stated coverage. Replay reruns the controls and every sample, including passing ones, and compares the full report.

A replay checks reproducibility. For a refutation, independently reconstruct and certify a witness with the case’s standalone verifier, following the [repository protocol](../CLAUDE.md). For example, the Randić target also has [an exact graph verifier](../cases/cazenave-rank-randic-1128/verify_1128.py). The engine accepts trusted Python code. Reading a paper, formalizing its definitions, and choosing a useful family remain part of setting up each case.

Targets can optionally define `margin(sample)` for passing samples. Return a nonnegative `int` or `fractions.Fraction` (smaller is closer), or `None` when no comparison exists. Explain the scale in the case write-up. Reports retain five smallest margins with their samples, breaking ties by enumeration order. Replay recomputes the ranking.
