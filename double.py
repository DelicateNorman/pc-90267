"""Double the label count at each step. See the three-page addendum."""

from math import isqrt
from itertools import count
from build import Step, Seed


class Double:
    def __init__(self, left, right, p, q, length, reserve):
        assert left.d == right.d
        self.t = 1 + (left.d - 1).bit_length()
        self.base = Step(left, right, p, q, length, reserve + self.t)
        self.n = self.base.n
        self.d = 2 * left.d
        self.ports = self.base.ports[self.t :]

    def edge(self, label, j):
        assert 0 <= label < self.d
        family, h = divmod(label, self.d // 2)
        a, b, c = self.base.edge(h, j)
        if not family:
            return a, b, c
        m = self.base.m
        k = (a // m) % 2
        width = self.t * self.base.sides[k].n
        if a % m < 2 * width:
            a += width if a % m < width else -width
        y, offset = divmod(c, m)
        shift = self.base.widths[y % 2]
        return a, (b - m) % self.n, y * m + (offset - shift) % m


def construct(d):
    """Use labels 0 through d-1 of the resulting system."""
    assert d >= 1
    D = 1 << (d - 1).bit_length()
    pool = (n for n in count(8 * D + 10) if all(n % k for k in range(2, isqrt(n) + 1)))

    def make(labels, r):
        if labels == 1:
            return Seed(next(pool))
        half = labels // 2
        t = half.bit_length()
        left, right = make(half, t), make(half, t)
        return Double(left, right, next(pool), next(pool), next(pool), r)

    result = make(D, 0)
    assert result.n <= 1 << ((2 * (D.bit_length() - 1) + 8) * (4 * D - 3))
    return result


def small():
    return Double(Seed(5, 2), Seed(3, 2), 5, 7, 9, 1)


if __name__ == "__main__":
    import sys

    d = int(sys.argv[1])
    node = construct(d)
    print("part size:", node.n)
    for h in range(d):
        print(h, node.edge(h, int(sys.argv[2])))
