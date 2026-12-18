"""Finite diagnostics. Only the standard library is needed."""

from itertools import combinations, product
from math import gcd, prod
from random import Random

from recover import recover
from sharing import edge, factors


def orders(n, t):
    # Walk the cycles directly with 0 fixed by translation.
    paths = []
    for a in range(2, t + 2):
        s = next(j for j in range(1, n) if j * a % n == 1)
        paths.append([s * i % n for i in range(n)])
    total = 0
    for v in range(1, n):
        masks = [sum(1 << j for j in row[1 : row.index(v)]) for row in paths]
        for r in range(1 if v in (1, n - 1) else 3, t + 1, 2):
            for group in combinations(masks, r):
                mask = 0
                for m in group:
                    mask ^= m
                if mask.bit_count() in (0, n - 2):
                    return v, total
                total += 1
    return None, total


def profiles(length, moduli):
    m = prod(moduli)
    # A bit represents a possible count at the start of the cycle.
    divisible = {p: ((1 << (m + p)) - 1) // ((1 << p) - 1) for p in moduli}
    results = set()
    for part, hole, double in product("ABC", range(length), range(length)):
        valid = (1 << (m + 2)) - 1
        drift = total = 0
        for y in range(length):
            change = (double == y) - (hole == y)
            maximum = m + change * (part == "C")
            mask = (1 << (maximum + 1)) - 1
            if part == "B" or y not in (hole, double):
                mask &= divisible[moduli[y % len(moduli)]]
            valid &= mask >> drift if drift >= 0 else mask << (-drift)
            total += drift
            drift += change * ((part == "B") - (part == "C"))
        assert drift == 0
        while valid:
            low = valid & -valid
            k = (low.bit_length() - 1) * length + total
            if k <= m * length:
                results.add((part, k))
            valid -= low
    expected = set(product("ABC", (0, m * length))) | {("C", 1), ("C", m * length - 1)}
    assert results == expected
    print(length, moduli, 3 * length**2 * (m + 2), "count profiles:", sorted(results))


def invert(d):
    pf = factors(d)
    t = (d - 1).bit_length()
    n = prod(pf)
    assert len(pf) == 3 * t + 1 and len(set(pf)) == len(pf)
    assert n <= (2 * (t + 3) ** 3) ** (6 * t + 2)
    rng = Random(d)
    labels = {0, d - 1, d // 2}
    if t:
        labels.update((1, 2 ** (t - 1) - 1, 2 ** (t - 1)))
    total = 0
    samples = {(part, j) for j in (0, 1, n - 1, n // 2) for part in range(3)}
    for _ in range(18):
        samples.add((rng.randrange(3), rng.randrange(n)))
    if t:
        m = prod(pf[1:])
        for y in (0, 1, len(pf) - 2, pf[0] - 1):
            tail = list(pf[1:])
            idx = y % len(tail)
            tail.pop(idx)
            tail.pop(idx % len(tail))
            s = prod(tail)
            for i in range(2 * t + 1):
                samples.add((0, y * m + i * s))
            for i in range(t):
                b = (2 * t - 2 + i) * prod(tail[3:]) if t > 1 else i
                samples.add((1, y * m + b))
                samples.add((1, y * m + (m - s) + b))
            samples.add((2, (y + 1) * m - 1))
    for h in labels:
        for part, path in samples:
            row = recover(pf, h, part, path)
            e = edge(pf, h, row)
            assert e[part] == path
            assert all(recover(pf, h, p, x) == row for p, x in enumerate(e))
            total += 1
    return total


if __name__ == "__main__":
    count = 0
    for t in range(1, 9):
        a = t + 1
        n = a * sum(range(2, a + 1)) + 1
        for _ in range(4):
            while any(gcd(n, x) > 1 for x in range(2, a + 1)):
                n += 1
            bad, cases = orders(n, t)
            assert bad is None
            count += cases
            n += 1
    assert orders(7, 3)[0] == 3
    print(count, "interval checks; short cycle of length 7 rejected")
    profiles(37, (7, 11, 13))
    profiles(29, (5, 7, 11, 13, 17, 19))
    print(
        sum(
            invert(d)
            for d in (1, 2, 3, 4, 5, 7, 8, 9, 16, 17, 33, 37, 65, 128, 129, 257, 1025)
        ),
        "inverse checks through 1025 labels",
    )
