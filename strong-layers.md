# Layers with strong ports

Fix $k$ and put $r=k+1$. For $0\le j\le k$ we will realize $2^j$ labels with $r$ strong ports and part size the product of **any** $3j+1$ distinct primes above $12k+2$. For $j=0$ a single perfect matching suffices: the $B$ counts alone determine all edges.

For $j\ge1$ distinguish one prime $L$. Denote the others by $q_i$, $0\le i<b=3j$, with indices modulo $b$, and put $m=\prod_i q_i$. In the step the part size will be $Lm$. Each application of the previous lemma uses all the even words of length $t=j$, for $2^{j-1}$ labels.

## Inside a layer of type i

Take $q_i q_{i+1}$ sheets called cells. Each has part size
$$
 s_i=m/(q_i q_{i+1}).
$$
The induction hypothesis applies, since the product has $3(j-1)+1$ primes. Use $t$ strong ports of each cell in part $B$, rotating the part names if necessary. Synchronize the cells by moving $B$ with the cycle of step one. This gives a robust layer of size $m$ per part, with $A,C$ of each edge in one cell.

Assign residues modulo $q_i$ to the cells evenly, $q_{i+1}$ cells per residue. Give each $A,C$ vertex its cell's residue. In distinct cells of residue zero choose $2t+r$ vertices of $A$, one per cell; this is possible since $q_{i+1}>12k+2$.

**These are strong ports.** With $C$ correct the $A$ total is fixed in each cell. If only the chosen vertices and at most one more $A$ vertex are unknown, all but at most two counts are forced. Two undetermined counts must lie in one cell and sum to two. A double and hole are forbidden by layer robustness, so these counts are one too.

## Outer order

Use layers $y=0,\ldots,L-1$ of types $y\bmod b$. Any cyclic run of $2b$ consecutive layers contains every type: even at the seam at least $b$ consecutive terms lie on one side. After excluding up to two layers there is such a run since $L>4b+2$. Use outer cycle $P(y)=y+2$ modulo $L$, a single cycle since $L$ is odd.
