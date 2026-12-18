"""Cross-check the size calculation and the assembled systems. Assertions on."""

from heapq import heappush, heappop
from math import prod
from itertools import combinations
from random import Random
from eventual import pool, gap, decompose, construct, Stack
from cut import signatures
from sharing import mark


def shortest_sums(ps):
    # Minimum representable size in each residue class modulo the least weight.
    m = prod(ps)
    coins = sorted(m // p for p in ps)
    least = coins[0]
    dist = [None] * least
    dist[0] = 0
    todo = [(0, 0)]
    while todo:
        value, u = heappop(todo)
        if value != dist[u]:
            continue
        for w in coins[1:]:
            v = (u + w) % least
            new = value + w
            if dist[v] is None or new < dist[v]:
                dist[v] = new
                heappush(todo, (new, v))
    assert None not in dist
    assert max(dist) - least == gap(ps)
    return dist


def sizes():
    for ps in ((3, 5), (3, 5, 7), (5, 7, 11, 13), pool(2)):
        dist = shortest_sums(ps)
        f = gap(ps)
        print(len(ps), "primes:", len(dist), "residues; largest gap", f)
        for n in range(max(1, f - 1000), f + 1001):
            possible = n >= dist[n % len(dist)]
            try:
                counts = decompose(ps, n)
            except ValueError:
                assert not possible
            else:
                assert possible and min(counts) >= 0
                assert sum(c * (prod(ps) // p) for c, p in zip(counts, ps)) == n


def tiny():
    # Two leaves with different sizes. B,C force the same label throughout
    # a leaf because 2 generates the odd residue group.
    def emitted(bits):
        out = [[], []]
        for h in range(2):
            for y, m in enumerate((3, 5)):
                for j in range(m):
                    a = j + 3 * y
                    if h and j < bits:
                        a = j + 3 * (1 - y)
                    out[h].append((a, 3 * y + (j + h) % m, 3 * y + (j - h) % m))
        return out

    rows = emitted(2)
    found = [
        subset
        for subset in combinations(sum(rows, []), 8)
        if sum(len(set(c)) for c in zip(*subset)) >= 23
    ]
    assert found == [tuple(line) for line in rows]
    broken = emitted(1)
    witness = broken[0][:3] + broken[1][3:]
    assert sum(len(set(c)) for c in zip(*witness)) == 23
    print("unequal leaves: 12870 subsets checked; one-bit control rejected")


def small():
    # Shortened layer counts: with 9 or 11 layers every pair of deleted
    # layers still leaves a contiguous run containing all 3 types.
    for L in (9, 11):
        for bad in combinations(range(L), 2):
            groups = []
            for i in bad:
                run = set()
                j = (i + 1) % L
                while j not in bad:
                    run.add(j % 3)
                    j = (j + 1) % L
                groups.append(run)
            assert max(map(len, groups)) == 3
    network = Stack(2, [((9, 5, 7, 11), 1), ((11, 5, 7, 11), 1)])
    rows = [[network.source(h, j) for j in range(network.n)] for h in (0, 1)]
    assert signatures(rows)
    for h, row in enumerate(rows):
        for j, e in enumerate(row):
            assert all(network.inverse(h, i, x) == j for i, x in enumerate(e))
    print("7700 per part: 23100 cut signatures and all 46200 inverse paths checked")


def seam_checks():
    rng = Random(90267)
    checked = 0
    crossings = 0
    for d in (2, 3, 4, 5, 7, 8, 9, 17, 37, 65, 129, 257):
        ps = pool(d)
        f, m = gap(ps), prod(ps)
        try:
            construct(d, f)
        except ValueError:
            pass
        else:
            raise AssertionError("largest gap unexpectedly filled")
        for n in (f + 1, f + 2, f + m, f + 10**60 * m + 123):
            g = construct(d, n)
            targets = {
                (part, x) for part in range(3) for x in (0, n - 1, rng.randrange(n))
            }
            for p, w, c, _, start in g.runs:
                targets.add((1, start))
                targets.add((2, start + c * w - 1))
                for i in {0, 1, g.bits - 1}:
                    targets.add((0, start + mark(p, i)))
                    targets.add((0, start + (c - 1) * w + mark(p, i)))
            for h in {0, 1, d - 1, 1 << (g.bits - 2)}:
                for part, path in targets:
                    row = g.inverse(h, part, path)
                    e = g.source(h, row)
                    assert e[part] == path and all(0 <= x < n for x in e)
                    assert all(g.inverse(h, j, x) == row for j, x in enumerate(e))
                    checked += 1
                    if g.locate(e[0])[1] != g.locate(e[2])[1]:
                        crossings += 1
        # A single system below F is still an allowed summand.
        single = construct(d, m // ps[-1])
        assert single.length == 1
        assert all(
            single.inverse(d - 1, i, x) == 0
            for i, x in enumerate(single.source(d - 1, 0))
        )
    assert crossings
    print(checked, "requested paths;", crossings, "crossings between different sizes")


if __name__ == "__main__":
    sizes()
    tiny()
    small()
    seam_checks()
