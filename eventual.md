# Robust triplet sources at every sufficiently large size

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90267 / 18 December 2026 UTC

**Theorem.** The answer to [PC-90267](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) is yes, even if for each dimension we require **every sufficiently large integer** as the number of paths per group.

Specifically, fix $d\ge2$, $k=\lceil\log_2 d\rceil$ and $s=3k+2$. Let $p_1,\ldots,p_s$ be the first $s$ primes greater than $12k+2$. Put
$$
 M=\prod_{i=1}^s p_i,\qquad
 F=(s-1)M-\sum_{i=1}^s M/p_i .
$$
For every integer $N>F$ we construct $d$ edge-disjoint perfect matchings of triples on three parts of size $N$. Any other set of $N$ edges of their union covers at most $3N-2$ vertices. The sufficient threshold satisfies
$$
 \log F=3k\log k+O(k\log\log k)\qquad(k\to\infty)
$$
with natural logarithms. We do not claim a necessary threshold for unrestricted networks. One label is trivial at every size.

In the binary triplet model, an edge is a source and its matching is its internal label. Any selection that could pass after one count reassignment has $N$ edges by total count. Each part gets $N$ hits, so at worst there is one hole and one double in the same part. The theorem excludes all such false acceptances. Only the prescribed equal-amplitude branches survive ideal postselection. We call this property **robustness**.

We use the optical model and marked-row idea of [Li and Liu, §2 and Supplement S4](https://arxiv.org/pdf/2611.32673v1). This proof strengthens our [shared-factor construction](https://github.com/DelicateNorman/pc-90267/blob/cf730e116ac14319a2919b3120dde911569f512e/sharing.pdf) and is self-contained. A stronger condition on the marked positions lets us use one cycle for all bits. We then synchronize systems of different sizes to fill every large size. The last page explains a limitation of this method.
