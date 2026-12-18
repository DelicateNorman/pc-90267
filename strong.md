# Synchronizing with a single cycle

A set $R$ of **strong ports** in part $A$ has this property: for any edge subset and any $U\subseteq A$ with $|U|\le1$, counts one outside $R\cup U$ force all counts to be one. Fewer ports still work. Part names may be permuted.

**Lemma.** Take robust systems (sheets) with the same $h$ labels, possibly different sizes, each with $t$ strong ports in $A$, $2^{t-1}\ge h$. Give the labels distinct even-parity $t$-bit words. Fix any one cycle $P$ through all sheets. In each edge leave $B,C$ alone. If its $A$ position is port $i$ in sheet $y$ and label bit $i$ is one, move this hit to port $i$ in sheet $P(y)$. The resulting system is robust.

Each label still permutes $A$. No two edges of a robust system agree on a pair: swapping one for the other in a prescribed matching would give a single hole. Thus the unchanged $B,C$ identify each original edge, preserving disjointness.

Attribute edges to their original sheets. For a selection let $n_i(y)$ count port $i$ hits before moving, $b_i(y)$ after, and $f_i(y)$ the number sent on. Then
$$
 n_i(y)-b_i(y)=f_i(y)-f_i(P^{-1}(y)). \tag{1}
$$
If the difference is supported on at most one sheet, summation makes it zero and $f_i$ constant. In a sheet with exact $B,C$ and exact nonport $A$, the port property and robustness force a prescribed matching before movement. Thus $n_i=1$ and the $f_i$ are exactly its label word.

Consider a selection with no error or one double and one hole.

* For a $B$ or $C$ error both defects lie in one sheet, by equal totals there. The differences in (1) vanish elsewhere and thus everywhere. Undoing the moves leaves a forbidden single error there.
* For an $A$ error a sheet with just one wrong nonport count is impossible by strong ports. If both defects are nonports of one sheet, (1) again has zero differences off that sheet, so the projected error contradicts its robustness.
* Otherwise every sheet projects to a prescribed matching. The actual totals for each port index equal the number of sheets, so any two port defects have the same index. All other bits are constant by (1); even parity forces this bit constant too. With no defects all bits are constant directly. The common word determines one label, proving the lemma.
