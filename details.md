# PC-90267: checking the two local steps

Supplement to the [seven-page proof, as submitted](https://github.com/DelicateNorman/pc-90267/blob/e71076406fbb78cde02d30ff074e03398799db0d/eventual.pdf) in [#2668](https://github.com/OpenRSI-Foundation/physics-commons/issues/2668). This expands the proof without changing the statement, construction or bound.

## Which error is covered?

The [posted question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) and the [Commons statement](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90267) use $m$ where the theorem uses $N$. Below, $m$ is instead the size of a **layer**, with $N=Lm$ in one doubling step.

Each source is binary. The quantifier is over subsets, not sequences with repetition. An accepted record has $3N$ counts. Moving a count preserves this number, so exactly $N$ sources must have fired. Each part then has $N$ counts before the move. With no hole the selection is already a perfect matching. With one hole the total excess above one on occupied paths is one; the unique double is in the same part as the hole. Transferring one count from the double to the hole suffices. With two or more holes one transfer cannot fill them all. Thus the required rejection condition is exactly coverage at most $3N-2$ for every $N$-element subset other than the prescribed matchings. Moving counts between parts is allowed but cannot assist false acceptance. Equal nonzero source amplitudes give the same coefficient for each prescribed branch by [Li and Liu, (2.1)–(2.3)](https://arxiv.org/pdf/2611.32673v1). This is a false acceptance test; there is no decoding or recovery premise.

## Strong ports, first use (pp. 2–3)

Suppose a robust layer is partitioned into matched pairs of blocks $A_D,C_D$ of equal sizes. Every edge hits $A_D$ if and only if it hits $C_D$. Let $R$ contain at most one $A$ vertex per block. We prove that $R$ is strong: for any edge subset and $U\subseteq A$ of size at most one, exact counts outside $R\cup U$ force all counts to be one. In particular the hypothesis includes exact $B$ and $C$.

Write $c(v)$ for the selected incidence count, and $H_D=A_D\cap(R\cup U)$. Counting edges in the two blocks, **without** assuming the unknown counts are binary, gives
$$
 \sum_{v\in H_D} c(v)
 =\sum_{v\in C_D}c(v)-|A_D\setminus H_D|
 = |H_D|.
$$
A block with one unknown therefore has that count equal to one. At most one block can have two unknowns. This requires a new vertex of $U$ in a block already containing a mark. There the nonnegative integer possibilities are $(1,1),(0,2),(2,0)$. Either unequal pair would be the only two wrong counts in the entire layer. The subset has the right number of edges by exact $C$. No prescribed matching has those counts, and such a subset would leave precisely one hole, contradicting robustness. This also covers $U=\varnothing$, $U\subseteq R$ and unmarked blocks.

In the inner synchronization only $B$ moves between cells, so the required paired blocks really are the $A,C$ blocks of each cell. Layer robustness has already been obtained from the child systems by the synchronization lemma. No assertion about robustness of the two-family union is needed at this stage.

## Why the interval has length one (pp. 4–5)

Index layers in their **natural** cyclic order for this count, not the step-two order for moving ports. In layer $y$ let $u_y,x_y$ count selected edges based there from families zero and one, respectively. They give the actual layer totals
$$
 C_y=u_y+x_y,\qquad B_y=u_y+x_{y+1},\qquad C_y-B_y=x_y-x_{y+1}.
$$
In particular $0\le x_y\le C_y$, which can be $m+1$. At each layer with all $A,C$ counts exact its prime $q$ divides $x_y$: subtract the $C$ residue sum from the $A$ sum modulo $q$. The two full sums coincide, and before moving $A$ each family-one edge adds one, each family-zero edge zero. Every moving incidence has residue zero in its source and target, including when their primes differ. A $B$ error does not affect this test.

**A baseline.** Exclude the layers containing a hole or double, at most two. For two distinct exclusions the two intervening runs have total length $L-2>4b$; with fewer exclusions a run of length $2b$ is immediate. In a clean run of that length the successive $x_y$ agree and are at most $m$. All $b$ types occur: if the run wraps, at least $b$ consecutive terms are on one side of the seam. Thus every distinct prime dividing the squarefree product $m$ divides this value. Call it $a$, either $0$ or $m$. If $x$ is constant its sum is zero or $Lm$, and only one family occurs.

**Localizing the other value.** Nonconstant $x$ requires nonzero differences. An $A$ error, or both defects in one layer, leaves every difference zero. Otherwise there are exactly two nonzero differences, one $+1$ and one $-1$. Cutting the natural cycle at these two links gives two constant arcs; the value on the arc other than the baseline differs by one. It belongs to $\{1,m-1,m+1\}$ and so fails the divisibility test at *every* layer of that arc, since each local prime divides $m$ and is greater than one. A $B$ error would leave the test valid everywhere. Hence it is $C$ that is wrong in two different layers and $A,B$ are exact.

Every layer of the exceptional arc must now have a $C$ defect. Its total there is $m\pm1$ because the other defect is in a different layer. Thus at each such $y$, $C_y-B_y\ne0$, so **the outgoing link** $y\to y+1$ must change the value. In any nonempty proper cyclic interval only its last element has an outgoing link leaving the interval. This proves the singleton assertion even when the interval crosses the seam. If the exceptional value were $m+1$, the sum would be $Lm+1$, impossible.

For clarity the remaining patterns are below. All indices are modulo $L$. The minority edge's base need not be the singleton index $v$.

| Baseline and $x_v$ | Minority family | Minority base $y$ | $C$ double layer | $C$ hole layer $z$ |
|---|---|---|---|---|
| $0,1$ | 1 | $v$ | $v$ | $v-1$ |
| $m,m-1$ | 0 | $v-1$ | $v-1$ | $v$ |

Indeed $u_y=m-x_{y+1}$ by exact $B$. The table gives $z=y+1-2e$ for minority family $e$. Removing its edge leaves $m-1$ dominant edges based at $z$ and $m$ elsewhere. We do not assume that its $C$ vertex was doubled.

## Closing the two cases (p. 5)

If the minority edge moved its $A$ hit to $y+2$, its removal creates the only $A$ hole there. This is neither $y$ nor $z$. That marked cell is untouched by the dominant family's moves since the mark sets use disjoint cells. Its paired $C$ cell (possibly shifted within that layer) is full. Equal cell totals are impossible.

Otherwise remove the minority edge and undo the dominant family's final $B,C$ permutations. For the dominant selection let $f_i(w)$ denote the number of hits sent on at port $i$. Its projected count minus its actual count there is $f_i(w)-f_i(w-2)$. At every $w$ outside $y,z$, exact $B,C$ and nonport $A$ imply a prescribed projected matching by strong ports and layer robustness. Actual $A$ is exact too, so $f(w)=f(w-2)$ and that vector is an even word. The two arcs of the step-two cycle beginning at $y,z$ and stopping just before the other endpoint each contain a nonexceptional layer: $y,z$ differ by one, not by $\pm2$ modulo the odd $L>3$. Each vector is constant along its arc, including its initial endpoint, since the equality is imposed **at the arrival layer**. Thus both $f(z)$ and $f(z-2)$ have even sums. But at $z$ the projected total is $m-1$ and the actual $A$ total is $m$, with only ports changed. The difference of those sums is $-1$, impossible.

## Strong ports, second use (p. 6)

Now the union is known to be robust. Take the reserved $R$ in layer zero, and again allow one additional unknown $A$ count. Exact $B,C$ force $x$ constant. Excluding layer zero and the layer of the extra position, if any, still leaves the baseline run above. Therefore only one family is used. In each reserved cell that family's moves touch no $A$ vertex. Its paired $C$ cell is full, so the displayed block identity applies **to the reserved cells**. If the extra unknown is inside one of them, the possible pair is dealt with by robustness of the union. If outside, all reserved counts are forced individually; the one remaining count is one by the global total from $B$. No block identity for a moving cell is being assumed. This proves the induction without using its conclusion as an input.

See [finite checks and scope](checks-supplement.md) and [the development record](trace/README.md).
