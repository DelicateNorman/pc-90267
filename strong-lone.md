# A single minority edge

Otherwise the differences $x_y-x_{y+1}$ show two jumps of magnitude one, since the error must be in $B$ or $C$ across two layers. Thus there is just one cyclic interval with a second value, one of $1,m-1,m+1$. None is divisible by the prime of **any** layer. Hence the error must be in $C$ (a $B$ error would preserve the divisibilities everywhere). At each layer of this interval the $C$ error must cause a jump. Only its last layer has a jump to the other value, so the interval is a singleton. Its value cannot be $m+1$, which would give more than $Lm$ edges in family 1. This proves there is just one edge of one family.

Let the lone edge have family $e$ and base $y$, and put $z=y+1-2e$. Its $B$ vertex belongs to layer $y-e$, associated with base $z$ of the dominant family $1-e$. Upon removing the edge the dominant selection has one $B$ hole in that base and is otherwise exact in $B$. Thus it has $m-1$ edges based at $z$ and $m$ at every other layer. Before removal $C$ had a double in $y$ and a hole in $z$. After removal $C$ is correct outside those layers; the removed vertex need not be the double.

## If its A vertex moved

The removal leaves one $A$ hole at $w=P(y)$, distinct from $y,z$ since $P(y)=y+2$. This hole is in a cell untouched by the dominant family's outer moves, because the two families use distinct marked cells. The corresponding $C$ cell is full at $w$. Their totals must agree, a contradiction.

## If it did not move

The $A$ hole is in $y$. Undo any final $B,C$ permutations of the dominant family. For this family in the outer synchronization, layers outside $y,z$ have correct $B,C$ and all nonports correct. They project to prescribed matchings with even words. Thus in (1) all differences vanish outside $y,z$.

The vector $f$ is constant along each of the two arcs from one exceptional layer (included) to the other (excluded) in the **same cycle** $P$ for all bits. Both arcs have a nonexceptional layer, since $z=y\pm1$ while the cycle has step two and $L>3$. Therefore both constant vectors have even sums. But at $z$ the projected total is $m-1$ by its $B$ count, while the actual $A$ total is $m$. Only ports move, so (1) gives
$$
 \sum_i f_i(z)-\sum_i f_i(P^{-1}(z))=-1 .
$$
This is impossible. Robustness of the union follows.
