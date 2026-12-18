# Short cyclic orders

Let $t\ge1$, $m=t+1$, and $L>m\sum_{a=2}^m a$ be coprime to each $2,\ldots,m$. To ensure nonadjacency also require $L>m+1$. On $\mathbb Z/L$ let order $a$ have step $1/a$ (modular inverse). For $u\ne v$ take the open interval from $u$ to $v$ in each order. Below, $P_i$ means the step permutation with denominator $a=i+1$, and $I_i(u,v)$ its open interval, for $1\le i\le t$.

**Parity lemma.** For any odd set $S$ of at least three orders the parity of membership in those intervals is nonconstant off $u,v$. The same holds for a singleton when $v=u\pm1$, because steps $1/a$ cannot be $\pm1$.

Translate $u$ to zero and write $v=z$. For each $a$ let $F_a$ be the half-open interval from zero inclusive to $z$ exclusive in its order. Let $D_a=\{j/a:0\le j<a\}$, the half-open interval from zero to one. Use indicators modulo two, with $T$ shifting sets forward by one. Then
$$
 (1+T)F_a=(1+T^z)D_a.
$$
Indeed with $X=T^{1/a}$ and $h=|F_a|$, both sides apply
$(1+X)\left(\sum_{j=0}^{a-1}X^j\right)\left(\sum_{j=0}^{h-1}X^j\right)$ to the singleton zero.

Let $F,D$ denote the symmetric differences over $S$. Both contain zero; $F$ omits $z$ and $D$ omits one. If parity is constant off $0,z$, then $F$ is $\{0\}$ or the complement of $\{z\}$. Consequently
$$
 (1+T^b)D=\{0,1\}\quad\text{for }b=z\text{ or }-z
$$
(in the second case translate the equation by $-z$). The left side has even size on each orbit of $T^b$, so zero and one belong to the same orbit and $b$ generates the group. The only membership changes on advancing by $b$ are at zero and one. Thus $D$ is the progression from zero inclusive to one exclusive, of length $R=|D|$, with $Rb=1$.

Hence $D=D_R$, using the same definition for the invertible denominator $R$. But $R\le\sum_{a=2}^m a$. Fractions in $[0,1)$ with denominators in $S\cup\{R\}$ have identical modular values only if equal as rationals: for distinct denominators the absolute cross difference is less than their product, at most $m\sum_{a=2}^m a<L$. For equal denominators the assertion is immediate. The grids for distinct denominators are independent under symmetric difference: the largest denominator $q>1$ has $1/q$ absent from all smaller grids, and $D_1=\{0\}$ alone is nonempty. Thus $D=D_R$ is impossible for $|S|\ge3$.
