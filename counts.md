# A new label and two divisibility tests

Add the following matching. In each layer $y$ biject its $C$ vertices to its $A$ vertices so that
$$
 \text{residue of }A=\text{residue of }C+1\pmod{K_y}.
$$
This is possible by the equal class sizes. Pair these $m$ pairs arbitrarily and bijectively with $B$ in layer $y-1$. The new matching partitions the vertices. Each of its edges has $B,C$ in consecutive layers, while all old edges have them in the same layer. This proves disjointness.

For any selection let $x_y$ be its number of new edges with $C$ in layer $y$. Let $B_y,C_y$ denote totals of counts in that layer, including all selected edges. Since an old edge contributes equally to these totals,
$$
 C_y-B_y=x_y-x_{y+1},\qquad 0\le x_y\le m. \tag{2}
$$

**Local test.** If all $A,C$ counts in layer $y$ are one, then
$$
 K_y\mid x_y . \tag{3}
$$
In fact subtract the sum of the $C$ residues in the layer, with multiplicities, from the corresponding sum for $A$. The result is zero. Each unmoved old edge contributes zero modulo $K_y$. Old edges crossing to or from another layer have zero residue at the crossing port and also at their $C$ vertex, so contribute zero even when only one endpoint is in this layer. Each new edge based here contributes one.

**Global consequence.** Suppose at most one double and one hole occur. Discard the layers containing either defect, at most two. Among the remaining layers there is a run of at least three consecutive layers (for two discarded layers use $L-2\ge7$). Throughout this run $x_y$ is constant by (2). Both types occur because no three consecutive layers have the same type. Hence $a$ and $b$ both divide this value by (3). Since they are coprime and $m=ab$, the run has value $0$ or $m$.

If all the $x_y$ are equal this settles robustness: either the robust old system is used alone or every edge of the new matching is used and there is no room for any other edge.
