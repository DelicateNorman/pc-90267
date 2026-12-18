"""Diagnostic checks independent of the proof of unboundedness."""

from itertools import combinations, product
from build import Step, Seed, example, construct, bits


def intervals(n, t):
    # Walk the cyclic orders directly; only translate the start to 0.
    bad = []
    cases = 0
    steps = [next(j for j in range(n) if (j * 2**i) % n == 1) for i in range(1, t + 1)]
    paths = [[j * step % n for j in range(n)] for step in steps]
    for k in range(1, n):
        masks = [sum(1 << x for x in a[1 : a.index(k)]) for a in paths]
        full = (1 << n) - 2 - (1 << k)
        for r in range(1 if k in (1, n - 1) else 3, t + 1, 2):
            for group in combinations(masks, r):
                z = 0
                for mask in group:
                    z ^= mask
                cases += 1
                if z in (0, full):
                    bad.append((k, r))
    return cases, bad


def groups(node):
    return [[node.edge(i, j) for j in range(node.n)] for i in range(node.d)]


def coverage(triples):
    return sum(len(set(column)) for column in zip(*triples))


def structural(node):
    n = node.n
    rows = groups(node)
    for row in rows:
        assert all(sorted(col) == list(range(n)) for col in zip(*row))
    edges = sum(rows, [])
    for i, j in combinations(range(3), 2):
        assert len({(e[i], e[j]) for e in edges}) == len(edges)
    # Independently trace the B-C flow and both A-C charge systems.
    m, a, b = node.m, *node.widths
    for h, row in enumerate(rows):
        for x, y, z in row:
            new = h == len(rows) - 1
            i, j, k = x // m, y // m, z // m
            assert (j + new) % node.length == k
            for layer in {i, k}:
                mod = b if layer % 2 == 0 else a
                charge = sum(
                    sign * ((pos % m) * mod // m)
                    for sign, pos in ((1, x), (-1, z))
                    if pos // m == layer
                )
                assert charge % mod == new
    print(n, "vertices per part: permutations, pairs, flow and residues OK")


def projected(node):
    # Enumerate every possible aggregate count profile using only integer
    # totals in the three parts and residue congruences. No run lemma here.
    L, m = node.length, node.m
    found = set()
    cases = 0
    for part, hole, double, start in product("ABC", range(L), range(L), range(m + 1)):
        x = []
        value = start
        for layer in range(L):
            x.append(value)
            delta = (layer == double) - (layer == hole)
            value += delta * ((part == "B") - (part == "C"))
        assert value == start
        if min(x) < 0 or max(x) > m:
            continue
        if any(
            v % node.widths[1 - layer % 2]
            for layer, v in enumerate(x)
            if part == "B" or layer not in (hole, double)
        ):
            continue
        cases += 1
        found.add((part, sum(x)))
    expected = set(product("ABC", (0, L * m))) | {("C", 1), ("C", L * m - 1)}
    assert found == expected
    print(
        L * m,
        "per part:",
        3 * L**2 * (m + 1),
        "profiles tested,",
        cases,
        "survive:",
        sorted(found),
    )


def initial():
    for n in (3, 5):
        pair = groups(Seed(n, 2))
        valid = [e for e in combinations(sum(pair, []), n) if coverage(e) >= 3 * n - 1]
        assert valid == [tuple(line) for line in pair]
    print("two-shift leaves verified by enumeration")


def controls():
    # No coprimality: equal widths 5 give a common coordinate modulo 5.
    try:
        Step(Seed(1), Seed(1), 5, 5, 9, 0)
    except AssertionError:
        pass
    else:
        raise AssertionError("bad widths accepted")
    n = 9 * 25
    mixed = [
        (j, j, j) if j % 5 else (25 * (j // 25) + (j + 5) % 25, (j - 25) % n, j)
        for j in range(n)
    ]
    assert coverage(mixed) == 3 * n
    # Distance one: a single moved port in a two-sheet-label stack.
    base = groups(Seed(3, 2))
    switched = [
        (x + 3 * ((j + (j == 0 and x == 0) * 3) % 5), y + 3 * j, z + 3 * j)
        for j in range(5)
        for x, y, z in base[int(j == 0)]
    ]
    assert coverage(switched) == 3 * len(switched) - 1
    assert (1, 1) in intervals(9, 3)[1]
    print("controls: mixed perfect cover, single error, adjacent cycle failure")


if __name__ == "__main__":
    initial()
    count = 0
    for t in range(1, 8):
        for n in range(2 ** (t + 1) + 1, 2 ** (t + 1) + 24, 2):
            cases, bad = intervals(n, t)
            assert not bad
            count += cases
    print(count, "interval parity tests")
    for d in (2, 3):
        node = example(d)
        structural(node)
        projected(node)
    for d in range(1, 9):
        node = construct(d, 3)
        assert len(node.ports) >= 3
        for h in range(d):
            assert not bits(h).bit_count() % 2
            for j in (0, 1, node.n // 2, node.n - 1):
                assert all(0 <= x < node.n for x in node.edge(h, j))
    print("random access samples through eight labels")
    controls()
