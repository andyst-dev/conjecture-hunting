# Jiang Zeng, Conjecture 12.8 on polynomial Narayana matrices

**Status:** no negative coefficient in any minor of the four leading 9 × 9 blocks or the two additional index selections below for each matrix. Tested on 2026-12-02. AI-assisted, unrefereed.

Conjecture 12.8 asks whether every finite minor of four infinite matrices has only nonnegative coefficients as a polynomial in q. For n,k ≥ 0, let G(n,k) be the Gaussian binomial coefficient (zero for k>n). The two triangles have entries A(n,k)=G(n+1,k)G(n,k)/(1+q+⋯+qᵏ) and B(n,k)=G(n,k)². The two squares have entries A(n+k,k) and B(n+k,k). Row and column indices in a minor are each taken in increasing order. Zeng proves the conjecture through order two in Theorem 12.12. A targeted search by author, conjecture number and matrix family found no general resolution. [Zeng, arXiv:2610.28691v2, §12.2–12.3](https://arxiv.org/pdf/2610.28691v2)

## Reproduction and coverage

The two order-three examples with rows (1,2,3) and columns (0,1,2) match the polynomials printed in §12.2. We also reproduce all 11,564 nonnegative results for minors of orders 2–4 in the four leading 7 × 7 blocks.

All 48,619 nonempty minors of the leading 9 × 9 block pass for each matrix. We also checked all 923 minors for each of two 6 × 6 blocks per matrix:

| Rows | Columns |
|---|---|
| 0, 1, 3, 6, 12, 24 | 0, 1, 3, 6, 12, 24 |
| 12, 13, 15, 18, 22, 28 | 0, 2, 4, 6, 9, 12 |

Counting each (matrix, row set, column set) once, the three blocks cover 201,572 minors. This includes the earlier 51,476 minors on indices 0 through 7 and adds 150,096. The computation uses integer polynomial arithmetic in FLINT, checks division remainders, and inspects coefficients of the determinants directly.

Run `python3 check.py` with python-flint installed. The script reports coverage per matrix and stops at the first negative coefficient with its row and column indices.
