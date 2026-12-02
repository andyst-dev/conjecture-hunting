# BBFM Conjecture 3 on the even part of the ordinary numerator

**Even-degree subsequence: no violation for 1 ≤ n ≤ 60.** AI-assisted, unrefereed, 2026-12-02.

The authors form the sum over ordinary partitions λ of n of 1/sp(λ,x), with sp the product of (1+xʲ) over all parts j. Let Dₙ be the monic LCM of the individual denominators, and Pₙ the sum multiplied by Dₙ. Their Conjecture 3 asks whether the even part of Pₙ is unimodal. We test the sequence of coefficients at degrees 0,2,4,… for a weak rise followed by a weak fall. A May follow-up lists Conjecture 3 as open. A targeted search found no general resolution. [Original statement](https://arxiv.org/html/2605.10512v1#S3) · [Status table](https://arxiv.org/html/2605.21718v1)

**Why specify the degrees?** At n=2 the two denominators are 1+x² and (1+x)². They are coprime, so P₂=2+2x+2x². Its even part 2+2x² has coefficients (2,0,2) when every degree is included, and (2,2) along the even degrees. The former sequence gives an immediate failure under the full-degree convention. The latter is the interpretation used in the search. This distinction alone leaves the substantive shape question unresolved. [Standalone check](verify_literal.py)

For a size cutoff k, multiply the reciprocal sum for partitions with parts at most k by Dₙ to obtain Q(n,k). Splitting on whether a part k occurs gives Q(n,k)=Q(n,k−1)+Q(n−k,k) Dₙ/((1+xᵏ)Dₙ₋ₖ). The quotient is exact because appending k extends every partition of n−k to one of n. The [denominator case](../bbfm-denominator-4/CASE.md) derives the cyclotomic formula used for Dₙ. The computation reproduces the published numerators at n=2 and 4. Direct enumeration of the partitions, followed by polynomial LCM and summation, independently agrees for all n through 16. [Worked example for n=4](https://arxiv.org/html/2605.21718v1)

From the repository root, run `python -m unittest discover -s cases/bbfm-even-numerator` and `python -m math_hunt replay bbfm-even-numerator cases/bbfm-even-numerator/data/through-60.jsonl` with python-flint installed.
