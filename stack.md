# Synchronizing old labels

Take $L$ robust systems (sheets), each with $d$ labels and $t$ designated ports in part $A$. Port numbers are $1,\ldots,t$ within each sheet. Use $d$ distinct even-parity words of length $t$, one per label, with the same assignment on all sheets; take $2^{t-1}\ge d$. Use the odd $L$ and cycles of the preceding lemma. We will also use the construction with the part names permuted.

For each edge leave $B,C$ unchanged. Move an $A$ coordinate at port $i$ of sheet $y$ to port $i$ of sheet $P_i(y)$ if bit $i$ of its label is one. Otherwise keep it. This permutes $A$ for each label. A robust system has no two edges sharing two vertices: in a prescribed matching replace one such edge by the other, leaving only one hole. Consequently the unchanged pair $B,C$ identifies each original edge. In particular the matchings are still disjoint.

**Synchronization lemma.** The resulting stack is robust.

## Bookkeeping for the proof

Attribute an edge to the sheet of its unchanged pair. For any selected subset, let $n_i(y)$ count the selected incidences at port $i$ of $y$ before the move and $b_i(y)$ those after. Let $f_i(y)$ count incidences leaving that port. Then
$$
 n_i(y)-b_i(y)=f_i(y)-f_i(P_i^{-1}(y)). \tag{1}
$$
The outgoing and incoming counts are nonnegative. In particular $f_i$ is binary if all $b_i$ for this index are at most one. If the difference is zero except possibly on one sheet it is zero everywhere by summation, and $f_i$ is constant.

Call a sheet good for this subset if its $B,C$ and its nonport $A$ counts are all one. Port counts after moves are not part of this test. In a good sheet the port hypothesis gives $n_i=1$ throughout. By robustness the projected edges form one prescribed matching there. Thus the $f_i$ at this sheet are exactly its label word. In particular they have even parity. If all sheets are good and all the $f_i$ constant then the chosen matching is the same label everywhere.
