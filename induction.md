# Retaining ports and completing the induction

In layer zero designate the $r$ reserved $A$ vertices as ports for the next induction step. Their cells are distinct from all cells of the outer moving ports in that layer.

Suppose all counts outside these $r$ vertices are correct, without imposing any error budget on these vertices. Every $B,C$ count is one, so the total size is $Lm$ and (2) gives a constant $x_y$. All layers other than zero pass (3) and both types occur there. Again the common value is zero or $m$.

* For $m$ we have the entire new matching.
* For zero there are only old edges. In each reserved cell $A,C$ totals agree because no outer move uses the cell, and the inner moves only change $B$. The sole possibly unknown $A$ count there is therefore one.

Hence the designated set is indeed a port set. This is stronger than just protecting against one reassignment.

## Sizes

Induct on $d$ with the assertion: for every $r\ge0$ and every finite set of forbidden primes there exists a robust system with $d$ labels, at least $r$ ports and odd part size at least two divisible by none of those primes.

For one label take a single perfect matching of any sufficiently large prime size avoiding the forbidden primes. Every subset of $A$ is a port set, since each $B$ vertex has only one incident edge.

Given the assertion for $d$, choose $t\ge1$ with $2^{t-1}\ge d$. First obtain size $s_1$ with $t$ ports avoiding the forbidden primes. Then obtain $s_2$ with $t$ ports also avoiding every prime divisor of $s_1$. In the two-layer construction choose $p,q$ and the outer length $L$ to be distinct sufficiently large odd primes outside both the original forbidden set and the prime divisors of $s_1s_2$. All stack length and port conditions hold. The new size
$$
 L ab=L s_1 p\,s_2 q
$$
avoids the forbidden primes and is odd. We have proved the assertion for $d+1$.

Taking no forbidden primes and $r=0$ gives the theorem. This argument prioritizes existence. It does not approach the best size known for the ideal problem, or give a useful experimental size estimate.
