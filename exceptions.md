# A single exceptional new edge

Suppose the $x_y$ are not all equal. By (2) the defects are in distinct layers, in $B$ or $C$. There are exactly two jumps, by $+1$ and $-1$. Consequently, besides the value $0$ or $m$ found on the run, there is a single cyclic interval with the other value $1$ or $m-1$, respectively.

Both moduli exceed one and divide $m$, so this other value fails (3) in **every** layer. A $B$ error leaves (3) valid everywhere and is impossible. For a $C$ error in every layer of the exceptional interval we must have a defect, hence a jump $x_y\ne x_{y+1}$ there by (2). Only the last layer of the interval has that jump. Thus the interval consists of one layer $v$. Put $u=v-1$.

## One omitted new edge

If $x_v=m-1$ and all others are $m$, the selection replaces one new edge by one old edge. Since $A,B$ are correct, the replacement must share the omitted $A$ vertex in $v$ and its $B$ vertex in $u$. But an old edge from $u$ has its $A$ coordinate either in $u$ or in $P_i(u)$, never in $v$. This excludes the replacement.

## One selected new edge

If $x_v=1$ and all others are zero, remove this new edge. Among the remaining old edges the actual $A$ counts are one except for one hole in $v$. The $B$ counts are one except for one hole in $u$. For $C$, (2) gave a double in $v$ and a hole in $u$ before removal. The removed $C$ vertex need not have been the double. We need only that all layers outside $u,v$ are correct in all three parts.

Use (1) for these remaining old edges in the outer stack. Outside $u,v$ the layers are good and all differences vanish. At $u$ the projection has $m-1$ edges by its $B$ count, yet every actual $A$ count there is one. Thus $\sum_i(n_i(u)-b_i(u))=-1$. As all actual port counts are at most one, each summand is $0$ or $\pm1$. An odd number are nonzero. The two-sheet assertion forbids this because $u,v$ are consecutive. This completes the robustness proof.
