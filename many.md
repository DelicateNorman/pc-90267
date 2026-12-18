# A choice of many layer types

Fix $k$ as in the theorem, $H=(k+3)^3$, $r=k+1$. For every $0\le j\le k$ we construct a robust $2^j$-label system with $r$ ports and part size equal to the product of **any** $3j+1$ distinct primes greater than $H$. For $j=0$ take a single perfect matching. Any $r$ positions in one part are then ports.

Suppose $j\ge1$. Of the $3j+1$ primes, designate one as $L$. Write the others in any order $p_0,\ldots,p_{b-1}$, $b=3j$, with subscripts modulo $b$. Put $m=\prod_i p_i$. The final part size in this step is $Lm$. In every stack use $t=j$ bits for $2^{j-1}$ labels, choosing all the even words.

## Inside a layer

A layer of type $i$ has part size $m$ and uses a stack of $p_i p_{i+1}$ sheets called cells, moving $B$. For each cell use the induction hypothesis with
$$
 s_i=m/(p_i p_{i+1}).
$$
This works since $s_i$ has $3(j-1)+1$ prime factors. Use $t$ of its ports in $B$. Both the inner length $p_i p_{i+1}$ and outer length $L$ satisfy the parity lemma, since every factor exceeds $H>(t+1)\sum_{a=2}^{t+1}a$.

The layer is robust. Each edge has $A,C$ in one cell. Group the cells evenly into residues modulo $p_i$, with $p_{i+1}$ cells per residue. Give the $A,C$ vertices the residue of their cell. In distinct zero cells mark $2t+r$ vertices of $A$, one per cell, possible since $p_{i+1}>H>2t+r$. They are ports: correct $C$ counts force the correct $A$ total in each cell and hence the only undetermined position there.

## Order of the layers

Use layers $y=0,\ldots,L-1$ of types $y\bmod b$. In cyclic order any run of $2b$ consecutive layers contains every type: even across the seam at least $b$ consecutive terms lie on one side. After excluding up to two layers some run of $2b$ always remains since $L>H>4b+2$.
