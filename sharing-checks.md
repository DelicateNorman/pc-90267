# Smaller construction: implementation and checks

The theorem uses none of these computations. All coordinates, labels, cells and layers in the programs start at zero. Use Python 3.12.3 with assertions enabled, standard library only.

~~~sh
python3 -B sharing.py 37 33 12345
python3 -B sharing_audit.py
python3 -B cut.py
~~~

[Generator](sharing.py): choose the smallest admissible primes in increasing order. At each level take the first remaining prime as layer count. The layer type selects two cyclically consecutive primes in the remaining list. In a layer of type $i$, put the $p_{i+1}$ cells of each residue consecutively. Moving a $C$ vertex down one class preserves its cell offset and position within the cell. The outer marks are the first vertices in the first $2t+r$ cells. The reserved marks are the last $r$ of these in layer zero. Exchange child parts $A,B$ before the inner moves. The even word has parity bit first, followed by the bits of the label within its family, least significant first.

[Inverse](recover.py): given the prime list, label, part and vertex, undo the permutations from the outside in. The child's first part becomes the parent's second part, and vice versa. When undoing an $A$ move, the source cell can have a different size from the destination cell. The marked vertex remains the initial position of the same numbered cell. This inverse calculates the modular steps by scanning numerators rather than calling the generator.

[Tests](sharing_audit.py): the walk test covers all endpoint separations and all required odd subsets at four lengths per bit width from one to eight, including lengths just above the bound. Length 7 with orders 2,3,4 and endpoints 0,3 fails, as a control. The inverse tests include layer seams, marked coordinates, random paths and label truncation. They are samples, not an exhaustive expansion.

For two choices of moduli, the program also solves the **aggregate** count restrictions independently for every pair of defect locations by layer (including coincident ones). The cases count initial values $0,\ldots,m+1$ times the three possible parts times all pairs of layers. Each bit in a Python integer tracks one initial value. Propagate the observed difference $C_y-B_y$, limit each family 1 count by the available $C$ total and require divisibility wherever neither $A$ nor $C$ can have a defect. This counts profiles, not selections of sources. It checks the reduction to the two extreme and two minority cases; the proof excludes the latter.

## A separate exact coverage check

[Cut test](cut.py) uses the two-label instance with factors $17;5,7,11$. These satisfy the actual one-step inequalities directly: the outer length is greater than $4\cdot3+2$, cell counts and lengths suffice, and both cycle lengths and the layer length are odd and exceed four. The uniform prime threshold in the paper is not necessary.

Make a bipartite graph with one side per label, one vertex per source and one edge per path between its two sources. A mixed selection with at most one hole gives a nontrivial cut of size at most two: take the omitted sources of the first label together with the selected sources of the second. Exactly the empty and double paths cross. See also our [original two-label observation](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/801bb00811c4ec6b30ba924d7a48df16259ca3b4/triplets/tests.md).

For each graph edge record the fundamental cycles containing it, relative to a spanning tree. For a nontree edge this is just its own bit; for a tree edge these are precisely the nontree edges with one endpoint in the descendant subtree. A cycle meets a cut evenly. Thus if the graph is connected and the records are nonzero and pairwise distinct there is no one- or two-edge cut. This checks all selections at this size. Replacing the layer types by 5 and 7 alone leaves the within-layer index modulo 11 unchanged in both families; choose the second family on residue zero and the first elsewhere. The program verifies the resulting mixed perfect matching.

[Outputs](check_output.txt) record the checks. These are author diagnostics, not a platform verdict.
