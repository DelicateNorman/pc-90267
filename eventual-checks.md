# Implementation and finite diagnostics for the all-sizes result

Use Python 3.12.3 with assertions enabled, standard library only. See [proof](eventual.pdf), [generator](eventual.py), [audit](eventual_audit.py) and [output](check_output.txt).

~~~sh
python3 -B eventual.py 2
python3 -B eventual.py 2 25234196 1 25234195
python3 -B eventual_audit.py
~~~

With one argument, the generator prints $F+1$ for the specified number $d\ge2$ of labels. With four arguments it also generates a source given the target size $N$, zero-based label and zero-based row. Sizes at or below $F$ are accepted if the decomposition works. Rejection says nothing about alternative constructions.

Runs of identical sheets are stored as multiplicities. Within each sheet [sharing.py](sharing.py) and [recover.py](recover.py) use the strong-port mode: inner step one and outer step two. The port part of a child becomes the second part of its parent. Marks use the first position of consecutive cells of residue zero. The final synchronization uses the reserved ports of layer zero and step one. The parity bit is least significant. Inverse path queries reverse this last move using the same sheet table and then the separate inverse for the underlying triples.

## Checks independent of the proof

* To check the size rule, compute the shortest sum for each residue modulo the smallest summand by a shortest-path search. Adding more copies of that summand reaches every larger number in the residue class, so the largest gap is the largest distance minus this summand. Compared with the exact formula, also checking representability around the gap. The set for $d=2$ gives 215,441 residue classes. The very large threshold for this palette is not intended for small sizes in practice.
* Enumerated every 8-edge subset after synchronizing two two-label examples with part sizes 3 and 5. Their edges are $(j,j+h,j-h)$ modulo the sheet size for $h=0,1$. Exact $B,C$ force a single label there: moving from $B$ to $C$ either stays or subtracts two, generating one cycle. Thus all $A$ positions are strong ports. This argument also excludes errors in $A$; by the analogous $A,B$ and $A,C$ cycle tests the leaves are robust. The test finds just two accepted selections and exhibits a single-error mixed selection if the second word changes only one bit.
* For a separate larger test use two sheets with parameters $(L;q_0,q_1,q_2)=(9;5,7,11)$ and $(11;5,7,11)$. These satisfy the needed run property by directly checking every pair of deleted layers, and each zero class has room for four ports at the one doubling step. Both lengths are odd, and the remaining inputs are single matchings. Check **all** selections by the [cut argument](sharing-checks.md) at $N=7700$, using [cut.py](cut.py), and invert every generated coordinate of each label.
* Test the generator at $F,F+1,F+2,F+M$ and a much larger size, including labels just beyond powers of two, plus a single summand. Check port crossings between unequal sheets and sampled paths by inversion. These tests do not enumerate all subsets at large sizes.

The general theorem is analytic. No finite search or extrapolation is needed.
