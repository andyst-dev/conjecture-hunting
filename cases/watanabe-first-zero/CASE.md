# Watanabe's first Lee–Yang zero under covers

**Status.** The strict inequality is certified on the full open two-weight square for four specified lifts, and holds in all 1,536 seeded comparisons. Exact computation, AI-assisted and unrefereed, 2026-12-03.

For a finite connected graph G with positive edge couplings, let t_G be the least positive t for which the uniform imaginary-field Ising partition function vanishes. Conjecture 1 predicts t_H ≤ t_G for any finite cover H with pulled-back couplings, with equality precisely for disjoint copies of G. Besides double covers and their towers and the t_G ≥ π/4 regime, Theorem C proves the statement for cycle rank at most four and certain small graphs. Appendix D describes substantial prior searches, including three-sheeted covers. [Watanabe v1, §1 and Appendix D.5](https://arxiv.org/html/2612.02542v1)

We used the cube (K₄,₄ minus a perfect matching, cycle rank 5) and K₄,₄ (cycle rank 9). Each has eight vertices and each lift has 24. For seeds 1–256 on each base we independently assign an S₃ permutation to each edge using the seeded generator, rejecting disconnected draws. Each draw has three profiles of b_e = exp(−2J_e): constant 2/3, two-block weights 1/3 and 15/16, and a periodic assignment from {1/3,2/3,4/5,7/8}. The script specifies every edge weight and pulls it back to the lift. Exact root counts place all six weighted bases below π/4. The ranges of other sufficient criteria have not been classified here. Counts refer to draws with profiles; we did not deduplicate isomorphic weighted covers.

For k spins in the selected state, the activity coefficient is the sum of products of b_e over cut edges, up to a common positive scale. Enumerate the spins on the left part; conditional on them the right vertices contribute independent linear factors. Integer digit packing recovers the complete coefficient row exactly: the packing base exceeds 2 to the vertex count times the product of edge denominators, an upper bound on the sum of coefficients after scaling. For the palindromic row of even degree 2d, divide its polynomial by z^d and rewrite in x=z+1/z=2cos(2t). The largest real root corresponds to the first zero. Joint rational isolation of the base and cover roots also detects an exact tie.

The independent base check enumerates all 256 spin assignments on each weighted base. For three disjoint copies of the cube the computed polynomial is exactly the cube of the base polynomial and the largest root is shared, reproducing the trivial equality in the source. The first 16 seeds are contained in the extended run. [Full report](data/through-256.jsonl)

```sh
.venv/bin/python -m unittest discover -s cases/watanabe-first-zero
.venv/bin/python -m math_hunt replay watanabe-first-zero cases/watanabe-first-zero/data/through-256.jsonl
```

## Four continuous coupling families

For each of the cube and K₄,₄, label a base edge by its left and right indices in 0,…,3 (the cube omits the diagonal). Give (0,1) the sheet transposition (01) and either (0,2) or (2,3) the transposition (12). Every other edge preserves its sheet. Deleting the two marked edges leaves the base connected. The two swaps generate a transitive group, hence the lift is connected. All unmarked edges have cut weight 2/3. Both marked edges have the same variable cut weight b=exp(−2J). For each of these four lifts the exact certificate establishes t_H < t_G for **every** 0 < b < 1. This covers one coupling parameter per lift. Priority relative to other sufficient criteria has not been established.

To reconstruct both activity polynomials, enumerate the spins of an eight-vertex sheet and group by the four marked endpoint spins. Multiply the one-sheet contributions and collect each term by its total number of cut marked edges across the swaps. The base and cover cosine polynomials P and H have degrees 4 and 12 in x and degrees at most 2 and 6 in b. The two checks at b=2/3 and b=1 compare against the original 24-spin cover algorithm and three decoupled sheets respectively.

The resultant in x has b-degree at most 12·2+4·6=48. The script interpolates it exactly from 49 integer values, checking the x-degrees at those points. Each leading x-coefficient comes from fully aligned spins and stays positive. All cosine roots are real by Lee–Yang, so their largest roots vary continuously. Outside isolating brackets for the real resultant zeros, their order is fixed and one rational test point per component suffices. There are respectively 5, 1, 5 and 0 interior brackets (cube adjacent, cube disjoint, K₄,₄ adjacent, K₄,₄ disjoint). Inside each bracket the script certifies a rational separator s: every coefficient of P(s+x) is positive throughout, while H(s) is negative throughout. Thus a cover root exceeds s and every base root is below it, even where smaller roots coincide.

The [pointwise report](data/weak-through-128.jsonl) also checks b=1−2^(−r) at r=1,2,4,…,128. The smallest observed cosine-root gap, on the cube with adjacent swaps at r=128, is approximately 1.764 × 10⁻²⁰ and has a strictly positive rational lower bound. The report scores the difference in x=2cos(2t), not the angular difference.

```sh
.venv/bin/python cases/watanabe-first-zero/certify_weak_intervals.py
.venv/bin/python -m math_hunt replay cases/watanabe-first-zero/weak_twists.py cases/watanabe-first-zero/data/weak-through-128.jsonl
```

## Two independently weighted twists

Write b₁ and b₂ for the cut weights on the (01) and (12) swaps. For each of the four connected lifts above, we certified strict first-zero ordering on every segment

    b₁ = j/16,  j = 1,…,15,    0 < b₂ < 1.

This gives 60 full segments across the four parameter squares. In particular the second coupling J₂ can approach zero or grow arbitrarily large while J₁ is fixed. The final section extends this slice calculation to the entire open square.

The transfer calculation keeps separate counts of cuts on each marked edge type. For fixed b₁, the cosine polynomials of the base and cover have degree at most 1 and 3 in b₂ respectively. The resultant therefore has degree at most 12·1 + 4·3 = 24. We interpolate at 25 integer values and use the root-order certificate above on each component and each interior root bracket. A failed assertion aborts the run. As an independent control, the full cover activity polynomial at (1/4,7/8) was also computed by conditioning on one bipartition for each lift. All coefficients agreed. [Report for the 60 segments](data/independent-dyadic-4.jsonl)

```sh
.venv/bin/python -m math_hunt replay cases/watanabe-first-zero/independent_twists.py cases/watanabe-first-zero/data/independent-dyadic-4.jsonl
```

## Full two-parameter square

**Computer-assisted result, 2026-12-03.** For each of the four connected lifts specified above, the first zero of the cover is strictly earlier than the first zero of the base for every pair of independently chosen positive couplings on the two marked edges. The other edges retain cut weight 2/3. Equivalently, both marked cut weights a and b vary independently throughout (0,1). The following certificate covers the gaps between the previously checked segments.

Let P(x,a,b) and H(x,a,b) be the base and cover cosine polynomials reconstructed from the two cut counts, with x=2cos(2t). Their leading coefficients in x are positive constants from the two fully aligned configurations. The largest zero of P is greater than 1/2. Indeed, P(1/2,a,b) is bilinear in the cut weights and strictly negative at the four corners of the closed square, hence strictly negative everywhere on it. Also P(2,a,b)>0 by the positive zero-field partition function. By Lee–Yang all the cosine roots lie in [−2,2].

Exact polynomial division and factorization of the remainder give the identity

    H = Q P − (1−a)(1−b) S.

At the largest base root, H is therefore strictly negative if S is positive there. The certificate establishes the stronger inequality S>0 throughout the box [1/2,2] × [0,1]². It substitutes x=(1+3u)/2 and expands S in the tensor Bernstein basis on the unit cube. The basis functions are nonnegative and sum to 1. Consequently the smallest exact coefficient is a uniform lower bound on S.

| Base | Twisted edges | Coefficients | Smallest Bernstein coefficient |
|---|---|---:|---:|
| Cube | adjacent | 100 | 10,267,306,350,000 |
| Cube | disjoint | 100 | 655,330,500,000 |
| K₄,₄ | adjacent | 144 | 5,641,554,801,690,000,000 |
| K₄,₄ | disjoint | 144 | 9,210,874,566,096,000,000 |

Since H(2)>0, H has a root strictly between the largest base root and 2. The larger cosine root corresponds to an earlier first positive zero, proving the assertion. The numerical sizes in the last column depend on the common positive scaling used to clear the ordinary edge denominators.

```sh
.venv/bin/python cases/watanabe-first-zero/certify_square.py
.venv/bin/python -m unittest discover -s cases/watanabe-first-zero
```
