# HackerRank: Quadrant Queries

import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    # bit i of negx / negy: point i has a negative x / y coordinate
    negx = int(b''.join([b'1' if v[:1] == b'-' else b'0'
                         for v in data[2 * n - 1:0:-2]]), 2)
    negy = int(b''.join([b'1' if v[:1] == b'-' else b'0'
                         for v in data[2 * n:1:-2]]), 2)
    try:
        count = int.bit_count
    except AttributeError:
        def count(v):
            return bin(v).count('1')
    out = []
    p = 2 * n + 2
    full = (1 << n) - 1
    for kind, i, j in zip(data[p::3], data[p + 1::3], data[p + 2::3]):
        i = int(i) - 1
        size = int(j) - i
        mask = full >> (n - size)
        if kind == b'X':
            negy ^= mask << i
        elif kind == b'Y':
            negx ^= mask << i
        else:
            a = (negx >> i) & mask
            b = (negy >> i) & mask
            x, y, z = count(a), count(b), count(a & b)
            out.append('%d %d %d %d' % (size - x - y + z, x - z, z, y - z))
    print('\n'.join(out))


main()
