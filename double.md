# Addendum: doubling the number of labels

**Stronger size bound for PC-90267.** Put $D=2^{\lceil\log_2 d\rceil}$. Then we can take
$$
 \log_2 N\le (2\log_2 D+8)(4D-3).
$$
In particular $N=d^{O(d)}$. This replaces the earlier size estimate. We use the cyclic order and synchronization lemmas on pages 2–4 and the two types of inner stack on page 5 of the [main proof](proof.pdf). We now add a **whole second family** of labels at each step.

## Two robust families on the same vertices

Start with two coprime sizes each supporting $h$ labels and $t$ ports, $t=1+\lceil\log_2 h\rceil$. Make the layers as on page 5, requiring $p,q>2t+r$ so we can choose $2t+r$ distinct zero-residue cells per layer. Use the first $t$ for the outer moves of family 0, the next $t$ for family 1 and the last $r$ to carry future ports. In each chosen cell mark just one $A$ vertex. The part size is $N=Lm$, $m=ab$.

Build family 0 by outer synchronization as on page 5. To build family 1, **use the same inner layers** but synchronize with the second set of $t$ marks instead. Then permute the vertices for family 1 alone:

* send $B$ of layer $y$ bijectively to $B$ of layer $y-1$;
* within layer $y$, send each cell's $C$ vertices bijectively onto the $C$ vertices of a cell one residue lower modulo $K_y$, permuting the cells;
* keep $A$ as it is after synchronization.

Each family is robust, since these are partwise bijections. Family $e\in\{0,1\}$ pairs $C$ in layer $y$ with $B$ in $y-e$. Therefore the two families have disjoint edge sets. We call $y$ the base layer of the edge. Within one family we can always undo the permutations when applying the synchronization lemma.

For implementation one may swap the first two sets of $t$ zero cells in $A$ instead of recomputing the inner layers: synchronize on the first set and then perform this swap for family 1. This just relabels the local $A$ cells before using the second set. Each untouched $A$ cell is still paired to a whole $C$ cell in its layer, and residues are unchanged by the swap.
