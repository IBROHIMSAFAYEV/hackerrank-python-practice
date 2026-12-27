# HackerRank: Fairy Chess

import sys
from array import array

M = 10 ** 9 + 7


def solve(n, m, s, board):
    s = min(s, 2 * n)
    ok = [c != 'P' for row in board for c in row]
    if s >= 2 * n - 2:
        return pow(sum(ok), m, M)
    # The board is one big integer, one 64-bit lane per cell; the lanes hold
    # exact sums which are reduced every few steps.
    w = n + s                   # no diamond wraps around into the board
    W = 64
    reach = min(2 * s * s + 2 * s + 1, n * n)
    lanes = n * w
    keep = 0
    line = [int(''.join('FFFFFFFFFFFFFFFF' if c != 'P' else '0' * 16
                        for c in reversed(row)), 16) for row in board]
    keep = int.from_bytes(b''.join(x.to_bytes(8 * w, 'little') for x in line), 'little')
    start = ''.join(board).index('L')
    x = 1 << (W * (start // n * w + start % n))

    def run(v, count, step):
        """sum of v << (step * i) for 0 <= i < count"""
        res = 0
        at = 0
        while count:
            if count & 1:
                res += v << (step * at)
                at += block_at[0]
            count >>= 1
            if count:
                v += v << (step * block_at[0])
                block_at[0] *= 2
        block_at[0] = 1
        return res
    block_at = [1]

    down_right = W * (w + 1)
    down_left = W * (w - 1)
    limit = 1
    cap = 1 << W
    drop = W * w * s
    for _ in range(m):
        if limit * reach >= cap:
            a = array('Q', x.to_bytes(8 * lanes, 'little'))
            x = int.from_bytes(array('Q', [v % M for v in a]).tobytes(), 'little')
            limit = M
        # diamond = (s+1) x (s+1) and s x s squares of the two diagonal grids
        big = run(run(x, s + 1, down_right), s + 1, down_left)
        if s:
            small = run(run(x, s, down_right), s, down_left)
            big += small << (W * w)
        x = big >> drop & keep
        limit *= reach
    a = array('Q', x.to_bytes(8 * lanes, 'little'))
    return sum(a) % M


def main():
    data = sys.stdin.read().split()
    p = 1
    for _ in range(int(data[0])):
        n, m, s = map(int, data[p:p + 3])
        p += 3
        print(solve(n, m, s, data[p:p + n]))
        p += n


main()
