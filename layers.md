# Two kinds of layer

Suppose we have two robust $d$-label systems of coprime part sizes $s_1,s_2$, each having $t$ ports. Orient their port parts as $B$. Use the same $t$ and code as in the synchronization lemma. We want a new system with at least $r$ ports in $A$.

Choose odd multiples $a=s_1 p$ and $b=s_2 q$ that are coprime. Here $s_1,s_2$ will be odd and $p,q$ are odd primes exceeding $t+r$, different from each other and not dividing $s_1s_2$. Make them large enough that $a,b>2^{t+1}$. Put $m=ab$.

## Inner stacks

Construct two types of robust layers of part size $m$ by the synchronization lemma, **moving $B$**. Call their constituent sheets cells. Each $A,C$ pair of an edge stays in one cell.

| Type | Cell size | Number of cells | Modulus $K$ | Cells per residue |
|:---:|:---:|:---:|:---:|:---:|
| 1 | $s_1$ | $p b$ | $b$ | $p$ |
| 2 | $s_2$ | $q a$ | $a$ | $q$ |

Partition the cells evenly into the residue classes modulo $K$. Assign to each $A,C$ vertex the residue of its cell. Thus both parts have $m/K$ vertices of each residue and each edge has equal $A,C$ residues.

In each layer choose $t+r$ vertices of $A$ in **different** cells of residue zero. They are ports: if $C$ counts are one then each cell must have the correct total $A$ count, so a single undetermined position in that cell is forced. Use $t$ of these ports for the outer moves; keep $r$ in reserve.

## Outer stack

Take odd $L\ge9$ with $L>2^{t+1}$. Arrange $L$ layers in natural cyclic order $0,\ldots,L-1$, alternating type 1, type 2, starting and ending with type 1. Synchronize these layers, this time **moving $A$**. The old $d$ labels now form a robust system of part size $Lm$. A moved vertex always has residue zero at both ends, even though the moduli can differ.
