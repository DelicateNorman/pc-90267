"""Generate a single source without enumerating the network. See sharing.pdf."""

from math import isqrt, prod
from itertools import count, islice


def factors(d):
    if d < 1:
        raise ValueError("positive number of labels required")
    k = (d - 1).bit_length()
    H = (k + 3) ** 3
    pool = (p for p in count(H + 1) if all(p % a for a in range(2, isqrt(p) + 1)))
    return tuple(islice(pool, 3 * k + 1))


def split(primes, layer):
    mid = primes[1:]
    i = layer % len(mid)
    j = (i + 1) % len(mid)
    child = tuple(p for h, p in enumerate(mid) if h not in (i, j))
    return child, mid[i], mid[j]


def mark(primes, index):
    # Reserved ports are all in layer 0.
    if len(primes) == 1:
        return index
    return (2 * (len(primes) // 3) + index) * prod(primes[3:])


def advance(pos, index, word, length, step=None):
    if word >> index & 1:
        return (pos + (step or pow(index + 2, -1, length))) % length
    return pos


def edge(primes, label, row, strong=False):
    """Use labels 0,...,d-1 from the padded construction. Zero-based row."""
    t = len(primes) // 3
    assert 0 <= row < prod(primes) and 0 <= label < 2**t
    if not t:
        return row, row, row
    family, h = divmod(label, 2 ** (t - 1))
    word = 2 * h + h.bit_count() % 2
    m = prod(primes[1:])
    y, within = divmod(row, m)
    child, p, q = split(primes, y)
    s = prod(child)
    cell, inner = divmod(within, s)
    # The designated part of the child becomes B.
    b, a, c = edge(child, h, inner, strong)

    bc = cell
    for i in range(t):
        if b == mark(child, i):
            bc = advance(cell, i, word, p * q, 1 if strong else None)
            break
    B = ((y - family) % primes[0]) * m + bc * s + b

    # C moves by one entire residue class of q cells for family one.
    C = y * m + ((cell - family * q) % (p * q)) * s + c
    A = y * m + cell * s + a
    i = cell - family * t
    if a == 0 and 0 <= i < t:
        dest = advance(y, i, word, primes[0], 2 if strong else None)
        target, _, _ = split(primes, dest)
        A = dest * m + cell * prod(target)
    return A, B, C


if __name__ == "__main__":
    import sys

    d, label, row = map(int, sys.argv[1:])
    pf = factors(d)
    if not (0 <= label < d and 0 <= row < prod(pf)):
        raise ValueError("label or row out of range")
    print("vertices per part:", prod(pf))
    print("source:", edge(pf, label, row))
