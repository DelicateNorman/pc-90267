# Unbounded GHZ dimension with rejection of one count reassignment

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90267 / 18 December 2026 UTC

## Result

**The answer is yes.** For every positive integer $d$ there is a finite tripartite triple system with $m\ge2$ vertices per part and $d$ edge-disjoint perfect matchings, such that *every* other set of $m$ edges from their union covers at most $3m-2$ vertices.

In the binary source model of [PC-90267, proposal #2601](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601), each edge is a triplet source. Its label is the index of the matching. A count reassignment preserves the total. With $m$ selected edges, each part gets $m$ counts. A false acceptance therefore requires either a mixed perfect matching or a single hole and a single double in the same part. We call a system excluding both **robust**. This gives the required $d$ equal-amplitude branches under the assumptions of the question. It is not a claim about recovering corrupted events.

## Strengthening for induction

In one part call a set of vertices **ports** if any edge subset whose counts are one everywhere outside that set also has counts one on the set. There is no bound imposed on the counts at ports. The other two parts already force the subset size. Permuting the three parts allows the port part to be chosen.

We will get arbitrarily many ports and can simultaneously avoid any finite set of primes as divisors of $m$. First we synchronize many systems with the same labels. We do this twice, moving different parts. Then we add **one new matching**, using two coprime divisibility conditions on its selected counts. The last step would be insufficient for robustness without an extra argument for a single selected or omitted new edge.

[Li and Liu](https://arxiv.org/pdf/2611.32673v1) introduced the underlying optical model and proved unboundedness for ideal acceptance. We use their marked-coordinate idea (Supplement S4) and the parity test from our [earlier six-label construction](https://github.com/DelicateNorman/robust-six-triplets/tree/5d1487e262439975ac24c1955b2c85a415c529ac). Here we prove a general cyclic order lemma and an induction increasing the number of labels. No finite seed search is required.
