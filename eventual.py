"""Random-access triplets at every sufficiently large size. See eventual.pdf."""

from itertools import count, islice
from math import prod, isqrt

from sharing import edge, mark
from recover import recover


def pool(d):
    if d < 2:
        raise ValueError("use d >= 2; one label needs only the identity")
    k = (d - 1).bit_length()
    primes = (
        p for p in count(12 * k + 3) if all(p % a for a in range(2, isqrt(p) + 1))
    )
    return tuple(islice(primes, 3 * k + 2))


def gap(ps):
    m = prod(ps)
    return (len(ps) - 1) * m - sum(m // p for p in ps)


def decompose(ps, n):
    m = prod(ps)
    weights = [m // p for p in ps]
    counts = [(n * pow(w, -1, p)) % p for w, p in zip(weights, ps)]
    extra, rem = divmod(n - sum(a * w for a, w in zip(counts, weights)), m)
    assert not rem
    if extra < 0:
        raise ValueError("size not representable by this palette")
    counts[0] += extra * ps[0]
    return counts


class Stack:
    """Compressed list of consecutive runs of sheets, allowing unequal sizes."""

    def __init__(self, d, runs):
        self.d = d
        self.bits = 1 + (d - 1).bit_length()
        self.runs = []
        self.length = self.n = 0
        for p, copies in runs:
            if copies > 0:
                w = prod(p)
                self.runs.append((p, w, copies, self.length, self.n))
                self.length += copies
                self.n += copies * w
        if not self.length:
            raise ValueError("empty stack")

    def locate(self, x):
        if not 0 <= x < self.n:
            raise ValueError("coordinate outside the part")
        for p, w, copies, first, start in self.runs:
            if x < start + copies * w:
                offset, inside = divmod(x - start, w)
                return first + offset, p, x - inside, inside

    def move_port(self, h, x, delta):
        y, p, _, u = self.locate(x)
        for i in range(self.bits):
            if u == mark(p, i):
                bit = h.bit_count() % 2 if i == 0 else (h >> (i - 1)) & 1
                if bit:
                    target = (y + delta) % self.length
                    for dest, w, copies, first, start in self.runs:
                        if target < first + copies:
                            return start + (target - first) * w + mark(dest, i)
        return x

    def source(self, h, j):
        if not 0 <= h < self.d:
            raise ValueError("label out of range")
        _, p, start, u = self.locate(j)
        a, b, c = edge(p, h, u, strong=True)
        return self.move_port(h, a + start, 1), b + start, c + start

    def inverse(self, h, part, x):
        if not (0 <= h < self.d and 0 <= part < 3):
            raise ValueError("bad label or part")
        _, p, start, u = self.locate(self.move_port(h, x, -1) if part == 0 else x)
        return start + recover(p, h, part, u, strong=True)


def construct(d, n):
    ps = pool(d)
    counts = decompose(ps, n)
    obj = Stack(d, [(ps[:i] + ps[i + 1 :], c) for i, c in enumerate(counts)])
    assert obj.n == n
    return obj


if __name__ == "__main__":
    import sys

    d = int(sys.argv[1])
    f = gap(pool(d))
    print("sufficient first size:", f + 1)
    if len(sys.argv) > 2:
        n, label, row = map(int, sys.argv[2:])
        network = construct(d, n)
        print("sheets:", network.length)
        print("source:", network.source(label, row))
