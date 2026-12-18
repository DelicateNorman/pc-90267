# Cyclic orders for the ports

Let $t\ge1$ and let $L>2^{t+1}$ be odd. On $\mathbb Z/L$ use the $t$ cycles
$$
 P_i(y)=y+2^{-i},\qquad 1\le i\le t,
$$
where inverses are modular. Given distinct $u,v$, let $I_i(u,v)$ be the points strictly between them going forward in $P_i$.

**Lemma.** For any odd set $S$ of at least three indices the parity of membership in the intervals $I_i(u,v)$, $i\in S$, is nonconstant off $u,v$. This holds also for a singleton if $v=u\pm1$: then the two points are not adjacent in $P_i$, since $2\le 2^i<L-1$.

## Proof for three or more indices

Translate $u$ to zero and write $k=v-u$. Work with sets under symmetric difference, or their indicators modulo two. Let $T$ shift a set by $+1$. Write $F_i$ for the half-open interval from $0$ inclusive to $k$ exclusive in $P_i$, and
$$
 D_i=\{j/2^i:0\le j<2^i\}.
$$
These are both initial segments in the same cycle. Taking a difference at the two ends of each segment gives
$$
 (1+T)F_i=(1+T^k)D_i .
$$
Indeed, if the step operator is $X=T^{2^{-i}}$ and $F_i$ has length $h$, the identity is
$(1+X^{2^i})\sum_{j<h}X^j=(1+X^h)\sum_{j<2^i}X^j$ on the singleton zero.

Let $F,D$ be the respective symmetric differences over $S$. Then $F$ contains zero and omits $k$. If constant elsewhere, it is either $\{0\}$ or the complement of $\{k\}$. Hence for $b=k$ or $-k$,
$$
 (1+T^b)D=\{0,1\}.
$$
The two endpoints are in the same orbit (the left side has even size on each orbit), so $b$ generates the group. Since $0\in D$ and $1\notin D$, the set is precisely the progression from $0$ to $1$ with step $b$, excluding $1$.

Put $M=2^{\max S}$. The sets $D_i$ are nested, so $R=|D|$ is the alternating sum of the selected powers of two in decreasing order. Thus $M/2<R<M$. Multiply the progression, including its endpoint, by $M$. All terms lie in $[0,M]$ as ordinary representatives, since $D\subset D_{\max S}$. Its first step is in $[1,M]$, so no step wraps modulo $L>2M$. It reaches $M$ in $R$ equal steps. This would give $R\mid M$, impossible.
