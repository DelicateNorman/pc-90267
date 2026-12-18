"""Given a path and a label, recover its row without using the forward map."""

from math import prod


def go_back(site, length, bit, label, shift=None):
    # Low bit encodes parity, remaining bits read the padded label.
    active = (bin(label).count("1") if bit == 0 else label >> (bit - 1)) % 2
    if not active:
        return site
    if shift is not None:
        return (site - shift) % length
    a = 2 + bit
    shift = next(
        (1 + i * length) // a for i in range(1, a) if (1 + i * length) % a == 0
    )
    return (site - shift) % length


def side_data(factors, index):
    rest = list(factors[1:])
    pos = index % len(rest)
    p = rest.pop(pos)
    q = rest.pop(pos % len(rest))
    return tuple(rest), p, q


def recover(factors, label, part, path, strong=False):
    assert part in (0, 1, 2) and 0 <= path < prod(factors)
    scale = (len(factors) - 1) // 3
    if scale == 0:
        assert label == 0
        return path
    length, layer_size = factors[0], prod(factors[1:])
    e = label >> (scale - 1)
    h = label - (e << (scale - 1))
    dest, local = divmod(path, layer_size)
    y = (dest + e * (part == 1)) % length
    child, p, q = side_data(factors, y)
    cell, offset = divmod(local, prod(child))

    if part == 0:
        start = e * scale
        if offset == 0 and start <= cell < start + scale:
            y = go_back(y, length, cell - start, h, 2 if strong else None)
            child, p, q = side_data(factors, y)
        child_part = 1
    elif part == 1:
        if scale == 1:
            port = offset
        else:
            block, rem = divmod(offset, prod(child[3:]))
            port = block - 2 * (scale - 1) if not rem else -1
        if 0 <= port < scale:
            cell = go_back(cell, p * q, port, h, 1 if strong else None)
        child_part = 0
    else:
        residue, idx = divmod(cell, q)
        cell = ((residue + e) % p) * q + idx
        child_part = 2
    inner = recover(child, h, child_part, offset, strong)
    return y * layer_size + cell * prod(child) + inner
