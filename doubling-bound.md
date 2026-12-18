# Finishing the doubling step

If the minority edge moved its $A$ vertex, the hole is at one of its own family's ports in layer $w\notin\{y,z\}$. This cell is untouched by the dominant family's outer moves. Hence the dominant $A$ total there must equal the total on the corresponding $C$ cell in layer $w$, which is full. One $A$ hole and no other deviation contradict this.

Otherwise $w=y$. Undo the dominant family's part permutations and use (1) on its outer stack. Outside $y,z$ all sheets are good and the differences vanish. At $z$ all actual $A$ counts are one, while the projected total is $m-1$ by the missing $B$. Thus the port differences sum to $-1$ and each is $0$ or $\pm1$. The two-sheet assertion on page 4 prohibits an odd number of changes at consecutive $y,z$. This proves robustness.

## Next step and size

The $r$ reserved vertices of layer zero remain ports. Even with arbitrary counts on them, exact $B,C$ forces $x$ constant; correct layers away from zero give both divisibilities, so only one family is used. For either family each reserved cell has no outer move, and its $A$ total equals the full total of its corresponding $C$ cell. This forces each reserved count.

Iterate from one label to $D$ by doubling. If $d<D$ keep any $d$ labels. No unwanted selection becomes possible by deletion: the omitted matchings use disjoint edges. The recursion on sizes has $D$ leaves and $D-1$ internal nodes, since the two families reuse the **same** two input systems at each node. At each internal node both input sizes support half its label count.

Assign distinct primes larger than $8D+9$ to the leaves and the three factors $p,q,L$ per internal node. We have $t,r\le D$ and $2^{t+1}\le8D$ whenever a step is needed. The assignment therefore suffices and the final part size is the product of $4D-3$ primes. Put $X=256D^2$. The page 9 binomial estimate gives
$$
 \pi(X)\ge X/(4\log_2 D+16)>8D+9+4D-3.
$$
Indeed at $D=1$ the lower bound is $16>14$, and on doubling $D$ it more than doubles. This proves the strengthened size bound.
