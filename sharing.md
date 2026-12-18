# Smaller robust triplet networks

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90267 / 18 December 2026 UTC

**Theorem.** For $d\ge1$ put $k=\lceil\log_2 d\rceil$. The tripartite system of [PC-90267](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) exists with $d$ labels and $N$ vertices per part, where
$$
 N\le \big(2(k+3)^3\big)^{6k+2}.
$$
Every selection of $N$ distinct edges other than the prescribed matchings leaves at least two vertices empty. In particular the required part size is at most $d^{O(\log\log d)}$ as $d$ grows. We do not know whether a polynomial size suffices.

This strengthens the size bound in our [first doubling construction](https://github.com/DelicateNorman/pc-90267/blob/a3953ffbcff513b448409d286eb924f894f38f82/doubling.pdf). It uses the concept of moving marked coordinates from [Li and Liu, Supplement S4](https://arxiv.org/pdf/2611.32673v1) and the two-sheet parity argument from our [six-label work](https://github.com/DelicateNorman/robust-six-triplets/tree/5d1487e262439975ac24c1955b2c85a415c529ac). We give the argument here in full.

## Two changes

* Use short cycles indexed by consecutive denominators instead of powers of two. Their lengths can grow cubically in the number of bits.
* Use many layer types. Each supplies one prime divisor of the count being tested. The different inputs to the induction can now share most of their factors. A product of just $3k+1$ distinct primes suffices even though the recursion branches.

Call a system **robust** when it has the stated exclusion property. Every prescribed label is a perfect matching, the matchings are pairwise edge-disjoint and there are no other edges. A possible violation has either all counts correct or just one double and one hole in the same part. A set of **ports** in one part means that for any edge subset, counts one off the set force counts one on the set as well. Any subset of a port set has the same property.
