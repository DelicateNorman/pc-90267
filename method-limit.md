# Growth and a limitation of the method

To bound $F$, recall an elementary prime count. For even $X$, the central binomial coefficient satisfies
$$
 2^X/(X+1)\le {X\choose X/2}\le X^{\pi(X)} .
$$
It is the largest binomial coefficient, and the exponent of a prime $p$ in it is at most $\lfloor\log_p X\rfloor$: in the factorial quotient each power of $p$ contributes at most one by taking floors. Thus $\pi(X)\ge X/(2\log_2 X)$ for large $X$. Taking $X$ the next even integer above $100 k\log_2 k$ gives more than $12k+2+s$ primes for large $k$. The $s$ chosen primes are therefore each between $12k+2$ and $O(k\log k)$. Since $M\le F\le sM$, the stated estimate follows.

## A restricted lower bound

Consider doubling schemes with these size constraints at every level $j$ building $2^j$ labels:

1. There are $L$ layers of size $m$ per part, total $Lm$. One modulus $K_y\mid m$ per layer suffices collectively in the sense that $\operatorname{lcm}_y K_y=m$.
2. In layer $y$, a set of $m/K_y$ positions in one part contains at least $j$ disjoint cells, each containing the corresponding part of a recursive input of level $j-1$. Leaf sizes are at least one.

These conditions allow unequal inputs, arbitrary moduli and arbitrary $L$. Our main induction satisfies them by using the zero residue. The final addition of sizes is not a doubling step.

Let $n_j$ be the minimum total part size under these constraints. We have $m\ge j n_{j-1}$, hence $m\ge j!$. For $K=\max K_y$, both $K!$ and $\prod_y K_y$ are multiples of $m$. Therefore
$$
 K\ge j,\qquad L\log K\ge\log(j!).
$$
For $j\ge3$, monotonicity of $x/\log x$ gives $LK\ge(j/\log j)\log(j!)\ge c j^2$. But in the largest-modulus layer $m\ge K j n_{j-1}$. Thus $n_j\ge c j^3 n_{j-1}$, implying $\log n_k\ge 3k\log k-O(k)$ by summing logs and comparing with the integral. This explains the leading coefficient for this method only. It leaves polynomial size for general networks open here.
