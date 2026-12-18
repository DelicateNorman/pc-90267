# Recovering the ports and filling all large sizes

## Strong ports for the next step

Keep the $r$ reserved $A$ vertices in layer zero. Suppose all counts off them and at most one further $A$ position are correct. The subset has $Lm$ edges and $x_y$ is constant by exact $B,C$. Outside at most two layers all $A$ counts are correct, so the remaining run tests all moduli. The constant is zero or $m$ and only one family is used.

Each reserved $A$ cell is untouched by that family's outer moves, with total forced by its corresponding $C$ cell. If the additional position is outside the reserved cells, all reserved counts are forced and then so is this last one. Otherwise only two unknowns can remain, in one cell; they sum to two. A double and hole are forbidden by robustness. This establishes the strong property and completes the induction.

## A final synchronization with unequal sizes

Return to the $s=3k+2$ primes from page 1. Each $w_i=M/p_i$ supports $2^k$ labels and $k+1$ strong ports by the induction. For $N>F$ choose integers $a_i$ by
$$
 0\le a_i<p_i,\qquad a_i w_i\equiv N\pmod{p_i}.
$$
These exist uniquely since $p_i\nmid w_i$. For $S=\sum a_i w_i$ we have $S\equiv N\bmod M$, and
$$
 S\le\sum_i(p_i-1)w_i=F+M.
$$
Consequently $S-N<M$ and is a multiple of $M$, hence $S\le N$. Add $(N-S)/M$ batches of $p_1$ copies of size $w_1$ to the $a_i$ copies of the respective sizes. Synchronize these systems with $k+1$ bits by the lemma on page 2, or use the single system if only one is needed. Keep any $d$ labels. Their union contains no edge of a deleted matching, so cannot acquire an unwanted selection.

In fact $F$ cannot be written as a nonnegative combination of these $w_i$: each coefficient would have to be $-1$ modulo $p_i$, making the total at least $F+M$. This only concerns these particular summands. It does not rule out a network of size $F$.
