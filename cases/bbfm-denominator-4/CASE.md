# Log-concavity of ordinary subsum denominators

**No counterexample through n = 256.** The scan tested all 252 eligible positive integers in this range and all 3,771,477 internal coefficient inequalities. AI-assisted, unrefereed computation, 2026-12-02.

## Statement and status

For each partition λ of n, let its subsum polynomial be the product of (1 + xᵏ) over all parts k, including repeated parts. Write Dₙ for the monic least common multiple of these polynomials in ℤ[x]. This is the authors’ den(n,x), since cancelling the common divisor of the individual numerator summands from their common denominator gives precisely this LCM. Conjecture 4 predicts that the consecutive coefficients of Dₙ satisfy cᵢ² ≥ cᵢ₋₁ cᵢ₊₁ at every internal index, except for n = 3, 5, 6, 7. [Ballantine, Beck, Feigon and Maurischat, §3, Conjecture 4](https://arxiv.org/html/2605.10512v1#S3)

A May 2026 follow-up listed this conjecture as open. Its reported counterexample concerns Conjecture 6, a binary-partition numerator. A targeted search by author, polynomial and conjecture number on 2026-12-02 found no later general resolution of Conjecture 4. Priority for the finite search range is unverified. [Status table](https://arxiv.org/html/2605.21718v1)

## Computation

In the cyclotomic factorization of a subsum polynomial, Φ₂d occurs once for each part that is an odd multiple of d. A partition of n has at most ⌊n/d⌋ such parts, and that maximum is attained by taking that many copies of d and filling the remainder with ones. Hence Dₙ contains Φ₂d to exactly that power. From n−1 to n the exponent increases by one precisely for divisors d of n.

Write n = 2ᵃm with m odd. Grouping those divisors by their power of two gives Dₙ/Dₙ₋₁ = ∏ⱼ (1 + x^(2ʲm)), for 0 ≤ j ≤ a: each displayed factor contains exactly the cyclotomic factors Φ_(2^(j+1)e) for e dividing m. Starting with D₀ = 1, each multiplication is one shift and addition of integer polynomials. The checker compares three adjacent coefficients using arbitrary-precision integers. The degree reaches 43,946 at n = 256.

## Controls and replay

For n = 4 the computed polynomial matches the published factorization (1+x)³(1+x²)²(1+x³)(1+x⁴). Among n = 1 through 8 the checker flags exactly the four exceptions. A separate implementation enumerates partitions and computes the polynomial LCM directly for every n through 20. [Published example](https://arxiv.org/html/2605.21718v1#S1.SS1.SSS2)

From the repository root:

```sh
.venv/bin/python -m unittest discover -s cases/bbfm-denominator-4
.venv/bin/python -m math_hunt replay bbfm-denominator-4 cases/bbfm-denominator-4/data/through-256.jsonl
```

The [saved report](data/through-256.jsonl) records the target digest and finite coverage. To extend the search, use `math_hunt run` with a fresh report path and a larger inclusive bound.
