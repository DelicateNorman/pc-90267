"""Exact small two-label check by cuts of the source incidence graph."""

from sharing import edge
from math import prod


def signatures(rows):
    n = len(rows[0])
    # For each path, find the two sources incident to it.
    graph = [[] for _ in range(2 * n)]
    for part in range(3):
        left, right = [[0] * n for _ in range(2)]
        for label, table in enumerate((left, right)):
            assert sorted(e[part] for e in rows[label]) == list(range(n))
            for j, e in enumerate(rows[label]):
                table[e[part]] = label * n + j
        for i, (u, v) in enumerate(zip(left, right)):
            graph[u].append((v, part * n + i))
            graph[v].append((u, part * n + i))
    # Build a spanning tree and a bit for each fundamental cycle.
    order = [0]
    parent = {0: (-1, -1)}
    for u in order:
        for v, i in graph[u]:
            if v not in parent:
                parent[v] = (u, i)
                order.append(v)
    if len(order) != 2 * n:
        return False
    tree = {i for _, i in parent.values()}
    current = [0] * (2 * n)
    signature = [0] * (3 * n)
    bit = 1
    for u in range(n):
        for v, i in graph[u]:
            if i not in tree:
                signature[i] = bit
                current[u] ^= bit
                current[v] ^= bit
                bit <<= 1
    for v in reversed(order[1:]):
        u, i = parent[v]
        signature[i] = current[v]
        current[u] ^= current[v]
    assert current[0] == 0
    return 0 not in signature and len(set(signature)) == 3 * n


if __name__ == "__main__":
    pf = (17, 5, 7, 11)
    n = prod(pf)
    good = [[edge(pf, h, j) for j in range(n)] for h in range(2)]
    assert signatures(good)
    print(n, "per part:", 3 * n, "nonzero, distinct cycle signatures")
    # Delete the test for modulus 11 by cycling only 5 and 7.
    broken = []
    for a, b, c in good[1]:
        y, x = divmod(a, 385)
        broken.append((a, b, y * 385 + (x - 385 // (5 if y % 2 == 0 else 7)) % 385))
    assert not signatures([good[0], broken])
    bad = [broken[j] if j % 11 == 0 else good[0][j] for j in range(n)]
    assert bad != broken and bad != good[0]
    assert all(len(set(v)) == n for v in zip(*bad))
    print("missing modulus: mixed perfect matching verified")
