# Shape of binary subsum numerators

**No counterexample through n = 1,024** for either Conjecture 6 or Conjecture 7 in the journal version of Ballantine, Beck, Feigon and Maurischat. AI-assisted, unrefereed computation, 2026-12-02.

## Statement and version

For a partition λ of n into powers of two, let mⱼ count the parts of size 2ʲ. Its subsum polynomial is the product of (1+x^(2ʲ))^mⱼ over j. Write Sₙ for the sum of the reciprocals of these polynomials. The authors’ binary numerator is Pₙ = Dₙ Sₙ, where Dₙ is the product of (1+x^(2ʲ))^floor(n/2ʲ) for 2ʲ ≤ n.

- Journal Conjecture 6 predicts that the coefficient sequence of Pₙ weakly increases and then weakly decreases for every n ≥ 2.
- Journal Conjecture 7 predicts that each internal coefficient b satisfies b² ≥ ac, with a and c its neighbors, for every n ≥ 6.

The arXiv v1 combined both assertions with the lower bound n ≥ 2. The published counterexample to that earlier log-concavity assertion occurs at n = 4. A targeted literature search on 2026-12-02 found no general resolution of the two journal statements. [Journal article, §4](https://doi.org/10.1007/s11139-026-01419-0) · [Original arXiv version](https://arxiv.org/html/2605.10512v1#S4) · [Published counterexample polynomial](https://arxiv.org/html/2605.21718v1)

## Calculation and checks

Partitions containing a one contribute Sₙ₋₁/(1+x). When n is even, partitions containing no one contribute Sₙ/₂ evaluated at x², by halving all parts. Clearing denominators gives P₀ = 1, P₂ₘ₊₁ = P₂ₘ, and, for even n ≥ 2,

$$P_n(x)=P_{n-1}(x)\prod_{1\le j\le v_2(n)}(1+x^{2^j})+(1+x)^n P_{n/2}(x^2).$$

The checker uses integer polynomial arithmetic. It reproduces P₄ with coefficients (4,10,18,18,20,18,18,10,4), including the published failure 18² < 18·20. A separate check sums over the part multiplicities directly for every 1 ≤ n ≤ 48.

| Journal conjecture | Inclusive range | Inputs | Result |
|---|---|---:|---|
| 6, unimodality | 2–1,024 | 1,023 | No decrease followed by an increase |
| 7, log-concavity | 6–1,024 | 1,019 | All 4,204,529 internal coefficient inequalities hold |

The input counts include odd orders; their polynomials coincide with the preceding even order. The inequality count sums deg(Pₙ)−1 over the indicated range, where deg(Pₙ) = deg(Dₙ)−n. The finite result places no restriction on failures beyond the bound.

## Replay

From the repository root with python-flint installed:

```sh
.venv/bin/python -m unittest discover -s cases/bbfm-binary-shape
.venv/bin/python -m math_hunt replay bbfm-binary-shape cases/bbfm-binary-shape/data/through-1024.jsonl
```

The [saved report](data/through-1024.jsonl) records both statements as individual (conjecture number, n) samples.
