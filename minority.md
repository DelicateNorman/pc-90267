# Excluding a mixed selection

Let $x_y$ count selected family 1 edges based in layer $y$. For a selection with at most one double and hole, $x_y$ need **not** be at most $m$ a priori, because family 1 can have multiple labels. But it never exceeds $m+1$, by total $C$ count in the layer. As before,
$$
 C_y-B_y=x_y-x_{y+1}.
$$
Whenever the $A,C$ counts in layer $y$ are exact, $K_y\mid x_y$. In the residue sum $A-C$ for this layer, family 0 contributes zero. Family 1 contributes one per edge based here: even when its $A$ moves out, that $A$ has residue zero and the $C$ has residue $-1$. A moved $A$ arriving from another layer contributes zero.

On a run of three correct layers the value is constant, in $[0,m]$ and divisible by $a,b$, hence $0$ or $m$ as on page 6. If $x$ is constant, only a single family is used, which settles this case. Otherwise there are two jumps by one. The other value is $1$, $m-1$ or $m+1$. None passes the local test, so defects are in $C$ and only one exceptional layer is possible, as on page 7. The value $m+1$ would give more than $Lm$ edges in family 1 alone. Thus a mixed selection has exactly one minority edge.

## Where the holes go

Let the lone edge have family $e$, base layer $y$, and put $z=y+1-2e$. Its $B$ belongs to layer $y-e$, used by dominant family $1-e$ as the $B$ part of base $z$. Removing the edge leaves one missing $B$ in base $z$ in dominant coordinates. Its $A$ leaves a hole at a layer $w$, either $y$ or $P_i(y)$. In either case $w\ne z$.

The dominant $C$ counts are exact outside $y,z$: indeed before removal the dominant edges based at $z$ number $m-1$ and the others number $m$ per base, by exact $B$. Thus the double is in $y$ and the hole in $z$. Removing the minority edge need not remove the double.
