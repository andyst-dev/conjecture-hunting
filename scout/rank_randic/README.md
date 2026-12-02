# Rank–Randić corpus search

Start here to extend a search on complete bipartite cores with private leaves. The input is the authors’ CSV. The default run takes the rows marked `ouverte` whose printed statement contains both `rank(A)` and `Randić`. The [first run and verified witnesses](../../cases/cazenave-rank-randic-sweep/CASE.md) document the baseline.

## Replay from the repository root

Install the [repository requirements](../../requirements.txt) in a Python environment. Use that environment’s Python for the commands below. Download the archive once. The scanner checks the extracted CSV’s SHA-256 before processing any formula.

```sh
curl -L --fail 'https://www.lamsade.dauphine.fr/~cazenave/papers/preuves_spectrales.zip' -o corpus.zip
unzip -p corpus.zip preuves_spectrales/index_conjectures.csv > corpus.csv
python -m unittest discover -s scout/rank_randic
python scout/rank_randic/hunt.py corpus.csv run.json
python scout/rank_randic/shortlist.py run.json --limit 5
python cases/cazenave-rank-randic-sweep/verify_sweep.py --csv corpus.csv --report run.json --output verified.jsonl
```

## Extend the grid

Each sample is a triple (a,b,t). Begin with the complete bipartite graph with part sizes a and b. Give every core vertex t private leaves. The default uses 252 triples. The CLI accepts comma-separated positive integers and keeps a ≤ b. For example:

```sh
python scout/rank_randic/hunt.py corpus.csv next.json --a 8,13,24,35 --b 399,999,1999 --leaves 1,2
python scout/rank_randic/shortlist.py next.json --exclude cases/cazenave-rank-randic-sweep/data/hits*.jsonl
python scout/rank_randic/shortlist.py next.json --near --limit 10
```

`family.py` computes the invariant arrays. `hunt.py` parses the printed statements, combines integer sums and products and groups associative or commutative variants. Other algebraic equivalences can survive grouping. The score is (left − right) / max(1, |left|, |right|). A score above 1e−8 triggers a floating-point signal. Each report retains the exact input digest, ordered graph list, all grouped IDs and statements, indices of every signal, the number of finite evaluations per group, and the best score and graph index. Samples are ordered by vertex count, then by parameter tuple. Undefined or overflowing computations drop out of the finite coverage. A strict near miss only prioritizes follow-up.

The independent verifier reads the authors’ prefix expressions and checks the first signalling graph in each group using explicit graphs or exact edge counts by type. It supports the operators and invariants among the baseline hits for any positive t. A future hit outside this verifier’s coverage needs an additional exact check. Unknown expressions or unsupported witnesses stop the run. Search reports and verified JSONL outputs require fresh paths.

## Reproduce the second grid

```sh
python -m unittest discover -s cases/cazenave-rank-randic-sweep
python scout/rank_randic/hunt.py corpus.csv wave2.json --a 1,2,3,8,15,24,35,48,63,80,99,120,143,195,255 --b 24,99,399,999,1599,2499,4095,9999,19999,39999 --leaves 1,2,4
python cases/cazenave-rank-randic-sweep/verify_sweep.py --csv corpus.csv --report wave2.json --exclude cases/cazenave-rank-randic-sweep/data/hits.jsonl --output wave2-verified.jsonl
```

The standalone verifier replays both saved batches by default.
