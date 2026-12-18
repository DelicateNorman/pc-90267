# Closing the induction and counting primes

Keep the $r$ reserved $A$ vertices of layer zero. If all other counts are correct, the selected size is $Lm$ by the $B$ counts, and the $x_y$ are constant by the $B,C$ totals. All layers other than zero satisfy the local divisibilities, covering every prime once or more. Thus only one family is used. For that family each reserved $A$ cell is untouched by the outer moves and has the correct total by its corresponding $C$ cell. Only one position in each can have been undetermined. This proves the required port property even without any bound on the number of errors at those positions.

This completes the induction for all $j$ from zero through $k$. Keep any $d$ labels of the final $2^k$ if necessary. An unwanted selection would have been one in the larger system, since a deleted matching has no edge in the retained union.

## Size estimate

Put $X=4H^2$ with $H=(k+3)^3$. We need $3k+1$ distinct primes in $(H,X]$. For the central binomial coefficient we have
$$
 2^X/(X+1)\le {X\choose X/2}\le X^{\pi(X)},
$$
where $\pi(X)$ counts primes up to $X$. The lower bound uses the largest term. In the factorial quotient each power $p^j\le X$ contributes either zero or one unit to the exponent of $p$, since this contribution equals
$\lfloor X/p^j\rfloor-2\lfloor X/(2p^j)\rfloor$. Thus each prime contributes a factor at most $X$.

It follows that
$$
 \pi(X)\ge X/(2\log_2 X)=H^2/\log_2(2H)>2H,
$$
since $\log_2(X+1)\le X/2$ and $\log_2(2H)<H/2$ for $H\ge27$. There are enough primes, since $H>3k+1$. The product of the chosen primes is at most
$$
 X^{3k+1}=\big(2(k+3)^3\big)^{6k+2}.
$$
For $d=1$ the same budget includes the one-matching construction. The count is an upper bound only. No numerical verification or external optimization theorem is required.
