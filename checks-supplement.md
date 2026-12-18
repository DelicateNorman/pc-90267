# Diagnostics for the two local steps

Run **python3 -B port_check.py** with Python 3.12.3. This [independent test](port_check.py) imports neither the source generator nor the earlier audit. All computations are integer. The [proof](details.md) does not rely on them.

* At six vertices per part, enumerate all 924 six-edge subsets of two matchings, retaining exactly two selections of coverage at least 17. For strong ports, exact $B,C$ imply six edges, so this enumeration includes every candidate. For each nonexact $A$ profile with $B,C$ exact, there must be at least two wrong positions off any one-per-cell mark set: one extra unknown would not hide both. Test all nine such sets. As a counterexample to allowing arbitrary mark sets, the printed selection has $A$ counts $(1,0,2,1,2,0)$ and exact $B,C$. Taking marks $1,2,4$ and extra position $5$ hides all four defects. This control changes the number and placement of marks.
* Independently join local pairs $(u_y,x_y)$ of nonnegative family counts using the actual $B,C$ totals. Allow $x_y$ up to $C_y$ inclusive. At a given layer we require the local prime to divide $x_y$ exactly when the $A,C$ counts are known correct. Try each possible first state, then the previous $u$ and prescribed $B$ force the next $x$; check the closing link. This enumerates all profiles satisfying these necessary constraints without assuming the number of jumps, a baseline, or the singleton property.
* Test all three defect parts and every ordered pair of layers, including two errors of count (one double and one hole) in the same layer, as well as no defect. With primes 2, 3, 5 and 15, 17, 19 layers all seam remainders occur. These are tests of the count equations only; they need not supply the port capacity of a full construction. Verify the two mixed cases, their orientations, and the third layer for a moved edge. If the test at layer zero is skipped, the values $(1,1,0,\ldots,0)$ pass the remaining equations with a $C$ hole at the last layer and double at layer one. This is a spurious aggregate profile, not a realized edge subset.

~~~text
924 selections; 9 one-per-cell sets; robust, all strong
Repeated cell, R={1,2,4}, U={5}: ((0, 0, 0), (2, 2, 2), (4, 4, 4), (2, 3, 1), (3, 1, 5), (4, 5, 3))
15 layers; 676 inputs; 542 profiles; omission detected
17 layers; 868 inputs; 682 profiles; omission detected
19 layers; 1084 inputs; 838 profiles; omission detected
~~~

The profile counts are summed over the inputs; different inputs can give the same vector. The test says nothing about full enumeration at the much larger sizes of the general theorem.
