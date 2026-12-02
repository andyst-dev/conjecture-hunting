# Log-concavity of Ooms spectra

For coprime positive block sizes a and b, take the sequence of eigenvalue multiplicities of a principal element in the type-A Frobenius maximal parabolic W(a,b), ordered by eigenvalue. The conjecture predicts that every internal coefficient squared is at least the product of its neighbours. Coll proves strict internal log-concavity for every smaller block through 128, and log-concavity for signed residues 1, 2 and 3 for arbitrarily large blocks. [Coll, arXiv:2609.27153v1](https://arxiv.org/html/2609.27153v1)

Run `python3 cases/ooms-log-concavity/search.py` from the repository root. The script reproduces the published spectrum for W(5,3). It compares the Euclidean recursion with explicit matrix-entry enumeration for every coprime pair with 1 ≤ b ≤ 12 and b ≤ a < 30. For the main search it also checks the dimension against the sum of multiplicities.

All 7,938 coprime pairs with 129 ≤ b ≤ 160, b ≤ a ≤ 4b, and a modulo b outside 0, ±1, ±2, ±3 satisfy the strict inequality at every internal index. All arithmetic uses Python integers. This finite screen leaves the unrestricted conjecture open. AI-assisted, unrefereed computation.
