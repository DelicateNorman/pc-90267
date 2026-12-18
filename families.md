# Two families on the same vertices

Make the first family by stacking the $L$ layers with the first $t$ marks, moving $A$. Make the second using the next $t$ marks instead, with the same underlying layers. The last $r$ marks in layer zero will be reserved for induction. In family 1 alone (numbering from zero), apply two further permutations:

* send $B$ of layer $y$ bijectively to $B$ of layer $y-1$;
* within layer $y$ send the $C$ cells bijectively to cells one residue lower, taking the whole vertex set of each to the corresponding one.

Each family is robust separately. An edge of family $e$ has its $C$ vertex in its base layer $y$ and its $B$ vertex in $y-e$, proving disjointness. Its $A$ vertex is in $y$ or moved to the same mark of layer $P_i(y)$ for some $i$. For either family, any $A$ cell that contains none of its moving marks still has total count exactly matching one $C$ cell of that layer in any selection from that family.

## Count restrictions

Take $Lm$ selected edges with at most one double and one hole. Write $x_y$ for the number from family 1 based at $y$, and $C_y,B_y$ for the actual layer totals in the two parts. Then
$$
 C_y-B_y=x_y-x_{y+1},\qquad 0\le x_y\le m+1 .
$$

If every $A,C$ count in a layer of type $i$ is one then $p_i\mid x_y$. Indeed the difference of the sums of $A$ and $C$ residues in this layer is zero modulo $p_i$. Without the outer moves, each family 0 edge based there contributes zero and each family 1 edge contributes one, by the permutation of $C$. The moves only remove and add zero residues, even when the layers have different moduli.

On a run of $2b$ defect-free layers the numbers $x_y$ are constant, at most $m$ and divisible by every one of the $b$ distinct primes. Thus this constant is $0$ or $m$. If the whole cycle has that value only one family is used and robustness follows.
