"""Random access to the inductive construction. All coordinates are zero-based."""

from itertools import count
from math import gcd, isqrt


def bits(label):
    return 2 * label + label.bit_count() % 2


def move(y, i, label, length):
    if (bits(label) >> i) & 1:
        return (y + pow(2, -i - 1, length)) % length
    return y


class Seed:
    """A single matching; optional two-shift seed for a shorter test."""

    def __init__(self, size, labels=1):
        assert size >= 1 and labels in (1, 2)
        if labels == 2:
            assert size in (3, 5)
        self.n, self.d = size, labels
        self.ports = list(range(size if labels == 1 else 2))

    def edge(self, label, j):
        return j, (j + label) % self.n, (j - label) % self.n


class Step:
    def __init__(self, left, right, p, q, length, reserve):
        assert left.d == right.d
        self.d = left.d + 1
        self.t = t = 1 + (left.d - 1).bit_length()
        self.sides = (left, right)
        self.lookup = []
        a, b = left.n * p, right.n * q
        self.m = a * b
        self.widths = (a, b)
        self.length = length
        self.n = self.m * length
        assert gcd(a, b) == 1 and min(a, b) >= 2
        assert min(p, q) >= t + reserve and reserve >= 0
        assert length >= 9
        for size in (p * b, q * a, length):
            assert size % 2 and size > 2 ** (t + 1)
        for child in self.sides:
            assert len(child.ports) >= t
            self.lookup.append({x: i for i, x in enumerate(child.ports[:t])})
        self.ports = [(t + i) * left.n for i in range(reserve)]

    def edge(self, label, j):
        assert 0 <= label < self.d and 0 <= j < self.n
        y, offset = divmod(j, self.m)
        side = y % 2
        if label == self.d - 1:
            a = y * self.m + (offset + self.widths[side]) % self.m
            return a, (j - self.m) % self.n, j

        # Inner stack: child's original A becomes B, its B becomes A.
        child = self.sides[side]
        cell, row = divmod(offset, child.n)
        b, a, c = child.edge(label, row)
        bc = cell
        if b in self.lookup[side]:
            i = self.lookup[side][b]
            bc = move(cell, i, label, self.m // child.n)
        B = y * self.m + bc * child.n + b
        C = y * self.m + cell * child.n + c

        # Outer stack: move the first A vertex in each of the first t cells.
        ay = y
        if cell < self.t and a == 0:
            ay = move(y, cell, label, self.length)
        A = ay * self.m + cell * self.sides[ay % 2].n + a
        return A, B, C


def construct(d, reserve=0):
    """Allocate distinct primes to disjoint subtrees."""
    used = set()

    def fresh(lower):
        for n in count(max(3, lower)):
            if n not in used and all(n % k for k in range(2, isqrt(n) + 1)):
                used.add(n)
                return n

    def make(labels, r):
        if labels == 1:
            return Seed(fresh(r))
        t = 1 + (labels - 2).bit_length()
        u, v = make(labels - 1, t), make(labels - 1, t)
        bound = 1 + max(2 ** (t + 1), r + t)
        return Step(u, v, fresh(bound), fresh(bound), fresh(max(9, bound)), r)

    assert d >= 1 and reserve >= 0
    return make(d, reserve)


def example(d):
    if d == 2:
        return Step(Seed(1), Seed(1), 5, 7, 9, 2)
    assert d == 3
    return Step(Seed(3, 2), Seed(5, 2), 3, 5, 9, 1)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("labels", type=int)
    parser.add_argument("--example", action="store_true")
    parser.add_argument("--row", type=int, default=0)
    args = parser.parse_args()
    node = example(args.labels) if args.example else construct(args.labels)
    print("vertices per part:", node.n)
    for label in range(node.d):
        print(label, node.edge(label, args.row))
