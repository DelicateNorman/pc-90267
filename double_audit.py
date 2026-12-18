"""Read back paths, charges and untouched cells in the four-label example."""

from collections import defaultdict
from itertools import combinations, product
from double import small, construct
from audit import groups


def readback(node):
    rows = groups(node)
    n, m = node.n, 525
    assert n == 9 * m
    for row in rows:
        assert all(sorted(x) == list(range(n)) for x in zip(*row))
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for row in rows for e in row}) == 4 * n
    moved = [set(), set()]
    links = [defaultdict(set), defaultdict(set)]

    def cell(v):
        y, pos = divmod(v, m)
        return y, pos // (3 if y % 2 else 5)

    def charge(v):
        y, pos = divmod(v, m)
        return pos // (21 if y % 2 else 25)

    for h, row in enumerate(rows):
        e = h // 2
        for x, b, c in row:
            w, y = x // m, c // m
            assert b // m == (y - e) % 9
            links[e][cell(x)].add(cell(c))
            if w != y:
                moved[e].add(cell(x))
                assert charge(x) == 0 and (w - y) % 9 not in (0, 1, 8)
            assert (charge(x) - charge(c)) % (25 if y % 2 else 21) == e

    assert len(moved[0]) == len(moved[1]) == 18
    assert not moved[0] & moved[1]
    for e in (0, 1):
        reserve = {cell(x) for x in node.ports}
        assert len(reserve) == len(node.ports) == 1
        assert not reserve & moved[e]
        for a in moved[1 - e] | reserve:
            (dest,) = links[e][a]
            assert dest[0] == a[0]
            assert all(dest not in v for k, v in links[e].items() if k != a)
    print("18900 edges: permutations, pairs, charges and both untouched-cell maps OK")


def profiles():
    length, m = 9, 525
    totals = set()
    count = 0
    for part, hole, double, start in product(
        "ABC", range(length), range(length), range(m + 2)
    ):
        count += 1
        x = [start]
        for y in range(length):
            delta = (y == double) - (y == hole)
            x.append(x[-1] + delta * ((part == "B") - (part == "C")))
        assert x.pop() == start
        if min(x) < 0 or max(x) > m + 1 or sum(x) > length * m:
            continue
        if any(
            u % (25 if y % 2 else 21)
            for y, u in enumerate(x)
            if part == "B" or y not in (hole, double)
        ):
            continue
        totals.add((part, sum(x)))
    assert totals == set(product("ABC", (0, 4725))) | {("C", 1), ("C", 4724)}
    print(count, "profiles including possible local overcount:", sorted(totals))


if __name__ == "__main__":
    readback(small())
    profiles()
    for d in range(1, 34):
        node = construct(d)
        assert d <= node.d < 2 * d
        for h in range(d):
            for j in (0, 1, node.n // 3, node.n // 2, node.n - 1):
                assert all(0 <= x < node.n for x in node.edge(h, j))
    print("random access and size checks through 33 requested labels")
