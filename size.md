# An explicit size bound

Here is one concrete budget for the complete construction with $d$ labels and no initial port request. Write $N$ for the final number of vertices **per part**. We may take
$$
 \log_2 N \le (2d+8)(2^{d+1}-3).
$$
The dependence on $d$ is large. This is only an upper bound on the size needed for existence.

In the induction, when going from $h$ to $h+1$ labels use $t=1+\lceil\log_2 h\rceil$, encoding labels $0,\ldots,h-1$ by their binary digits padded to length $t-1$, plus one parity bit. Then $2^{t+1}\le8d$ and $t\le d$. All requests for ports are at most $d$. Use separate primes greater than $8d+9$ for all leaf sizes and for all factors $p,q,L$ at the internal nodes. This ensures every inequality in the construction and makes sibling sizes coprime.

The recursion has $2^{d-1}$ leaves and $2^{d-1}-1$ internal nodes. Thus it uses $2^{d+1}-3$ primes, and $N$ is their product. To see that enough primes are available below $X=2^{2d+8}$, let $\pi(X)$ count the primes at most $X$. For even $X$,
$$
 2^X/(X+1)\le {X\choose X/2}\le X^{\pi(X)}.
$$
The lower bound uses the largest binomial coefficient. For the upper bound, in the factorial quotient each power $p^j\le X$ contributes at most one unit to the exponent of $p$, since $\lfloor X/p^j\rfloor-2\lfloor X/(2p^j)\rfloor$ is zero or one. Thus the full power of any prime in this coefficient is at most $X$.

Consequently $\pi(X)\ge X/(4d+16)>8d+9+2^{d+1}$ for $d\ge1$. The first inequality uses $\log_2(X+1)\le X/2$. For the second, check $d=1$ and note the left expression $X/(4d+16)$ grows by more than a factor of two per increment while the right grows by at most two. This proves the size estimate.
