# Single-lamination log-concavity on a disk

**Status.** No counterexample for any arc with at most 14 crossings, including all polygons through 17 sides. Larger strips sampled through 48 sides. AI-assisted and unrefereed, 2026-12-02.

Conjecture 1 asks whether the coefficients of every arc's c-polynomial on an unpunctured disk with one lamination curve satisfy the internal inequalities c[k]^2 ≥ c[k-1]c[k+1]. We use one unweighted curve and specialize the initial mutable variables to 1 and the single frozen variable to q. [Source, v4, Definition 20 and Conjecture 1](https://arxiv.org/pdf/2508.04396v4#page=22)

## Objects and computation

Number vertices cyclically from 0. Boundary edge i runs from i to i+1 modulo n. A simple lamination curve in a disk is determined up to isotopy by its two boundary edges. Distinct nonadjacent edges give the admissible pairs (same or adjacent edges cut off an unmarked or once-marked disk). Each sample specifies n, the initial triangulation's diagonals and the two boundary-edge indices. Each violating record would also give the target diagonal, index and full coefficient row.

For any chord e, let I(e) be 1 when its endpoints are separated by the lamination and 0 otherwise. Multiply its normalized variable by t^I(e), where t=q^(-1/2), to recover ordinary lambda lengths satisfying Ptolemy. Removing and restoring ears lets each new chord be computed across an initial diagonal. Both normalized products then have a multiplier of either 1 or q. All polynomial coefficients are exact integers. [Fomin–Thurston, chapters 14–15](https://arxiv.org/abs/1210.5569)

## Calibration

* Figure 16, Example 5 gives coefficients (7,6,1) in ascending degree. The reconstructed diagram agrees exactly.
* Figure 15, Example 4 prints (1,2,4,2). The diagram calculation gives (2,5,2). Independently mutating the example's own extended matrix at arcs 1 through 5 gives the same (2,5,2). Both rows are log-concave.
* The earlier [Figure 17 audit](../../scout/scripts/cluster_figure17.py) found a failed inequality in the printed row. The reconstructed row from the visible triangulation satisfies the inequality. We count neither example discrepancy as a refutation.
* A separate consistency test checks ordinary Ptolemy for every four vertices at q=1/4 on every generated instance through seven sides, including crossing pairs outside the triangulation.

## Coverage and replay

For n = 4 through 8, recursive splitting at the triangle incident to boundary side (0,n-1) generates each labeled triangulation once. The resulting 3,383 triangulation/lamination pairs cover all 62,299 internal-diagonal checks. For each n from 9 through 32 we made 100 reproducible draws, choosing a uniform split vertex at each recursive split and a uniform admissible lamination pair. This sampling is nonuniform over triangulations and allows repetitions. Checking every internal diagonal yields 488,000 additional arc checks. Initial diagonals with constant polynomial 1 are included.

```sh
.venv/bin/python -m unittest discover -s cases/cluster-single-lamination
.venv/bin/python -m math_hunt replay cluster-single-lamination cases/cluster-single-lamination/data/through-32.jsonl
```

## Exact reduction to the triangles crossed by one arc

Draw a convex polygon with straight arcs. A target diagonal crossing m ≥ 1 triangulation diagonals visits m+1 triangles in sequence. Their union is a convex subpolygon: consecutive triangles share one side, and the triangulation's dual is a tree. Equivalently, the subpolygon is the intersection of the original polygon with the inward half-planes along the exposed sides of the union. Each triangle after the first introduces one vertex, giving m+3 vertices. All exposed sides are boundary or initial edges and hence have normalized value 1. Ptolemy inside this subpolygon therefore computes the original target using only local edges. A target crossing no diagonal has value 1.

The single lamination restricts to at most one segment by convexity. If it misses the subpolygon or clips off a single vertex, every opposite-side pairing in the normalized Ptolemy identity has equal total intersection number. All q-exponents then vanish and the polynomial is constant. Otherwise restriction gives an admissible pair of boundary edges in the subpolygon.

Number its vertices cyclically starting at the target's initial endpoint 0. The first crossed edge is (1,n−1). Each next triangle advances either the left or the right endpoint of the crossed edge by one vertex. After n−4 such decisions, the last triangle contains the other endpoint of the target. Consequently all binary words of length n−4 and all n(n−3)/2 admissible lamination pairs suffice. Across n = 4 through 17 this gives 1,720,320 inputs. The reduction covers every diagonal in every triangulated polygon through 17 sides, and every arc with at most 14 crossings in a larger polygon.

The direct recurrence tracks only the arcs from 0 to the two frontier vertices. Controls compare its coefficients against the full polygon algorithm. A separate test reconstructs the strip and clips the lamination for every target through order seven, explicitly including the cases with no curve or a peripheral segment.

```sh
.venv/bin/python -m math_hunt replay cases/cluster-single-lamination/crossing_strips.py cases/cluster-single-lamination/data/strips-through-48.jsonl
```

The [strip report](data/strips-through-48.jsonl) records zero violations across the 1,720,320 exhaustive inputs and 26,523 additional samples at orders 18–48. The latter include periodic and seeded turn words with selected laminations. These counts describe strip inputs and should not be added to the original arc count as distinct geometries.

## The alternating family with aligned lamination endpoints

The closest sample at 48 sides suggested the word (LR)^k with n=2k+4 and boundary-edge pair (0,k+2). Its c-polynomial P_k is strictly log-concave at every internal degree for every k ≥ 0.

Indeed, start the two frontier polynomials at (A,B)=(1,1). At each L step the new left vertex is inside the cut interval 1,…,k+2, while the right endpoint stays outside. Normalized Ptolemy replaces A by A+qB. At the following R step the new right vertex is outside, and B becomes A+B using the updated A. The last triangle gives P_k=A+qB. One full pair thus acts by the matrix with rows (1,q) and (1,1+q). Its trace is 2+q and determinant is 1. Hence P_{k+2}=(2+q)P_{k+1}−P_k with P_0=1+q and P_1=1+3q+q².

The generating function in k is (1−z+q)/((1−z)²−qz). Its q⁰ coefficient is 1/(1−z), and its qʲ coefficient for j≥1 is z^(j−1)/(1−z)^(2j+1). Therefore the coefficient a_j in P_k is binom(k+j+1,2j) for 0≤j≤k+1. For 0≤j≤k the ratio a_{j+1}/a_j is

    ((k+2)(k+1) − j(j+1)) / ((2j+2)(2j+1)).

The positive numerator decreases and the positive denominator increases strictly. Consecutive ratios therefore decrease strictly, proving the claimed inequalities. This argument fixes both the alternating word and its lamination endpoints.

We also checked 16,125 settings on 32, 64, 96, 128 and 160 sides. At each size the search used the unmodified word, every single-letter change and every pair of changes among nine evenly spaced positions, testing 25 endpoint placements per word. No strict violation occurred. The smallest relative margin was 195227/2900898 (about 6.73%) for the unmodified aligned family at 160 sides. The controls compare the coefficient formula against polygon expansion at k=0,…,80. [Saved report](data/near-alternating-160.jsonl)

```sh
.venv/bin/python -m math_hunt replay cases/cluster-single-lamination/near_alternating.py cases/cluster-single-lamination/data/near-alternating-160.jsonl
```

## Arbitrary turns with the aligned lamination

The aligned family admits a stronger result. For **every** turn word, if the lamination ends on boundary edges 0 and tip (where tip = 2 + number of L turns), the polynomial has only negative real roots. Thus its coefficients are strictly log-concave at every internal index. This also applies after relabeling the entire configuration.

Here is a determinant proof. With this cut, at every frontier the left vertex is inside the cut interval and the right vertex is outside. Normalized Ptolemy acts as L: A ← A+qB and R: B ← B+A; the other entry is unchanged. The evaluation starts at (1,1) and ends by taking A+qB. Equivalently, start at (1,0), prepend one R to the word and append one L, and take the final A. Group this augmented word into successive pairs of runs R^r_i L^l_i with both lengths positive. After pair i the updates are B_i=B_(i−1)+r_i A_(i−1) and A_i=A_(i−1)+q l_i B_i. Initially A_0=1 and B_0=0.

Set P_i=A_i/(l_1⋯l_i). Then P_0=1 and P_1=1/l_1+q r_1. Eliminating B gives, for i≥2,

    P_i = (1/l_i + 1/l_(i−1) + q r_i) P_(i−1) − P_(i−2)/l_(i−1)^2.

This is the leading-minor recurrence of the symmetric tridiagonal matrix H+qD, with D=diag(r_i), H_11=1/l_1, H_ii=1/l_i+1/l_(i−1) for i≥2, and off-diagonal H_(i,i+1)=−1/l_i. At q=0 every A_i equals 1, so every leading principal minor of H is positive. Thus H is positive definite, as is the diagonal D. The zeros of the final determinant are the negatives of the eigenvalues of D^(-1/2) H D^(-1/2), all strictly negative. Newton's inequalities give strict ordinary log-concavity at internal degrees because all coefficients are positive and the binomial normalization factor is strictly log-concave.

### Moving the endpoints

We checked 50,134 settings at orders 32, 64, 96, 128, 160 and 192. Each word alternates constant runs of lengths drawn from 4, 8, 16 and 32 with short zigzags, repeating then truncating at the requested length. Endpoint choices include run boundaries and seeded samples around the polygon. The [report](data/blocks-192.jsonl) recorded zero violations. The smallest observed relative margin was about 8.49%, at order 192 and boundary-edge pair (1,97). It occurred for the truncated repetition of L⁴(RL)³R⁴(LR)³. The determinant proof above concerns the specified aligned endpoints; the other placements in this experiment have finite coverage.

```sh
.venv/bin/python -m math_hunt replay cases/cluster-single-lamination/block_strips.py cases/cluster-single-lamination/data/blocks-192.jsonl
```
