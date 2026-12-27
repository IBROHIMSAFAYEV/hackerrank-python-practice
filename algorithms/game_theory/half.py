# HackerRank: A stones game

import sys

# a pile of x stones has grundy value x.bit_length(), so the total
# depends only on the bit length of n and its parity
def half(L, odd):
    x = 1
    if L > 1 and not odd:
        x ^= L
    if not x:
        return 0
    best = None
    for b in range(1, L + 1):
        t = b ^ x
        if t < b:
            p = 2 ** (b - 1)
            r = p - min(p // 2, 2 ** t - 1)
            if best is None or r < best:
                best = r
    return best

table = [[str(half(L, odd)) for odd in (0, 1)] for L in range(1, 70)]
table.insert(0, ['0', '0'])
d = sys.stdin.buffer.read().split()
print('\n'.join([table[v.bit_length()][v & 1] for v in map(int, d[1:int(d[0]) + 1])]))
