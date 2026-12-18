# Independent finite checks

None of the finite calculations are assumptions of the theorem. They check small realizations of the same induction step. See [build.py](build.py), [audit.py](audit.py), [occupancy.py](occupancy.py) and [outputs](check_output.txt). The two shortened test instances use these parameters:

| Old labels | $t$ | $s_1,s_2$ | $p,q$ | $a,b$ | $L$ | Final part size |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 1,1 | 5,7 | 5,7 | 9 | 315 |
| 2 | 2 | 3,5 | 3,5 | 9,25 | 9 | 2025 |

Only the stack lengths, enough ports, and coprimality of $a,b$ matter in the induction step. The prime choices in the size proof are sufficient, not necessary. The size-one leaves here are single triples. The two-label leaves at sizes $s=3,5$ use $(j,j+h,j-h)$ modulo $s$ for $h=0,1$; enumeration checks robustness. Any two vertices in one part are ports of a robust system: deviations there would be a single double and hole.

We checked all vertex permutations, pair uniqueness and both residue systems directly on generated triples. Enumerating integer count profiles using only (2), the applicable congruences (3), the bounds on $x_y$ and every possible defect location by layer leaves only the two constant extremes or the two exceptional cases. This does not use the consecutive-run argument.

**Boolean check.** Use one variable per source and require an omission in every label. At most one path may be empty and at most one may have multiple hits. These constraints force the size: too few or too many edges would respectively require a hole or an overload in each of three parts. With the correct size they exactly encode unwanted acceptance.

For 315 the complete search was unsatisfiable. For 2025 we checked the two exceptional cases with exact $A,B$ counts separately: both were unsatisfiable. The unrestricted search at 2025 was stopped by a time limit and supplies no evidence. Swapping two label assignments gives satisfiable controls; the returned selections were checked directly. Separate tests dropping coprimality and dropping the parity requirement produced, respectively, a mixed perfect matching and a single-error selection.
