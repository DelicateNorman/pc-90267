# Proof of the synchronization lemma

We use the following consequence of (1), also needed later.

**Two exceptional sheets.** Suppose $u\ne v$, all other sheets are good, all actual port counts are at most one, and the differences $n_i-b_i$ vanish outside $u,v$. Put $S=\{i:n_i(u)\ne b_i(u)\}$. If $|S|$ is odd, then $|S|=1$ and $u,v$ cannot be consecutive in the natural order.

Indeed, $f_i$ is binary and for $i\in S$ it changes exactly on arrival at $u$ and at $v$. Off those two sheets it is the indicator of $I_i(u,v)$ or its complement. Every other bit is constant. The parity of the word is constant on the good sheets, so the cyclic order lemma gives the assertion.

## Exhaustion of false acceptances

Take a selection with no error or one double and one hole.

* If all sheets are good, (1) gives $\sum_y b_i(y)=L$ for each $i$. Any two defects must then be at the same port index. The unaffected bits are constant by (1), so even parity makes the last one constant too. Thus the selection is prescribed.
* If the error is in $B$ or $C$, both defects are on one sheet because the two totals on each sheet agree. All actual $A$ counts are correct. Each difference in (1) is supported on at most that sheet and therefore vanishes. This leaves the original single error after projection, forbidden by robustness there.
* Suppose there is an error involving nonport $A$ positions on just one sheet. For each port index without an actual error, (1) again forces the projected port counts to be correct. At most one index remains. As the projected total on that sheet is its part size, the remaining index compensates a lone nonport defect if needed. In either case the projection has a single double and hole on this sheet, impossible.
* Finally suppose the double and hole occur at nonport $A$ positions on distinct sheets $u,v$, respectively. All actual port counts are one. At $u$ the differences in (1) sum to $-1$, as its projected total is unchanged. Each is $0$ or $\pm1$, so $|S|$ is odd. By the two-sheet assertion it equals one. But then this one projected port hole and the nonport double violate robustness on $u$.

This proves the lemma for arbitrary sheet sizes and arbitrary systems with the specified ports.
