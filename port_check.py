"""Small independent tests for the two local arguments. Python 3.12, no imports from the generator."""

from itertools import combinations, product
from math import lcm


def layer():
    # Two cells, two labels. Shift B and C oppositely inside each cell;
    # for label one exchange B positions 0,1 between the two cells.
    vertices = range(6)

    def triple(v, label):
        cell, i = divmod(v, 3)
        b = (i + label) % 3
        other = cell ^ int(label == 1 and b < 2)
        return v, 3 * other + b, 3 * cell + (i - label) % 3

    rows = [tuple(triple(v, h) for v in vertices) for h in (0, 1)]
    assert all(len(set(col)) == 6 for row in rows for col in zip(*row))
    pool = rows[0] + rows[1]
    assert len(set(pool)) == 12
    marks = [set(pair) for pair in product(range(3), range(3, 6))]
    near = []
    wrong = []
    count = 0
    for subset in combinations(pool, 6):
        count += 1
        a, b, c = zip(*subset)
        if sum(len(set(col)) for col in (a, b, c)) >= 17:
            near.append(subset)
        if len(set(b)) == len(set(c)) == 6:
            bad = {v for v in vertices if a.count(v) != 1}
            if bad:
                assert all(len(bad - r) >= 2 for r in marks)
                wrong.append((bad, subset))
    assert count == 924 and near == rows
    # If distinct cells are not required, take R={1,2,4} and U={5}.
    bad, witness = next((b, w) for b, w in wrong if b == {1, 2, 4, 5})
    print(count, "selections;", len(marks), "one-per-cell sets; robust, all strong")
    print("Repeated cell, R={1,2,4}, U={5}:", witness)


def profiles(mods, part, hole, double, skip=None):
    """Join adjacent pairs (number of family 0 and family 1 edges) by B margins."""
    n, m = len(mods), lcm(*mods)
    delta = [int(y == double) - int(y == hole) for y in range(n)]
    b = [m + (part == "B") * d for d in delta]
    c = [m + (part == "C") * d for d in delta]
    states = []
    for y, q in enumerate(mods):
        test = y != skip and (part == "B" or y not in (hole, double))
        states.append({v: c[y] - v for v in range(0, c[y] + 1, q if test else 1)})
    for start in states[0]:
        x = [start]
        for y in range(1, n):
            entry = b[y - 1] - states[y - 1][x[-1]]
            if entry not in states[y]:
                break
            x.append(entry)
        if len(x) == n and states[-1][x[-1]] + start == b[-1]:
            yield tuple(x)


def check(n):
    mods = tuple((2, 3, 5)[y % 3] for y in range(n))
    m = lcm(*mods)
    const = {(0,) * n, (m,) * n}
    assert set(profiles(mods, "-", -1, -1)) == const
    total = 2
    for part, a, b in product("ABC", range(n), range(n)):
        found = set(profiles(mods, part, a, b))
        expected = set()
        if part == "A" or a == b:
            expected = const
        elif part == "C":
            if (b - a) % n == 1:
                expected.add(tuple(int(y == b) for y in range(n)))
            if (a - b) % n == 1:
                expected.add(tuple(m - int(y == a) for y in range(n)))
        assert found == expected
        for x in found - const:
            u = [m - x[(j + 1) % n] for j in range(n)]
            assert sum(u) + sum(x) == n * m
            if sum(x) == 1:
                e, v, y = 1, x.index(1), x.index(1)
                assert (y, b, a) == (v, v, (v - 1) % n)
            else:
                assert sum(u) == 1
                e, v, y = 0, x.index(m - 1), u.index(1)
                assert (y, b, a) == ((v - 1) % n, (v - 1) % n, v)
            assert a == (y + 1 - 2 * e) % n
            assert (y + 2) % n not in (a, b)
        total += len(found)
    assert total == 2 + 2 * n**2 + 6 * n
    # Drop the divisibility test at y=0. A two-layer island now passes
    # the other aggregate conditions (not a claim of edge realization).
    island = (1, 1) + (0,) * (n - 2)
    assert island in set(profiles(mods, "C", n - 1, 1, skip=0))
    print(n, "layers;", 1 + 3 * n**2, "inputs;", total, "profiles; omission detected")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    layer()
    for size in (15, 17, 19):
        check(size)
