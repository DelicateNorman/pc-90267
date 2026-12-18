"""Boolean test on both minority cases, optional. Pass a path to CaDiCaL."""

import sys

from audit import groups
from double import small
from occupancy import check

if __name__ == "__main__":
    rows = groups(small())
    for e in (0, 1):
        mixed = [row[:] for row in rows]
        mixed[0][0], mixed[2][0] = mixed[2][0], mixed[0][0]
        assert check(mixed, sys.argv[1], 1, 2)
        print("control witness verified", flush=True)
        assert not check(rows, sys.argv[1], 1, 2)
        print("one edge from family", 1 - e, "and A,B exact: UNSAT", flush=True)
        rows = rows[2:] + rows[:2]
