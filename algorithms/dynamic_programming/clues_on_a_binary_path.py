# HackerRank: Clues on a Binary Path

import sys
from collections import Counter

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, d = data[:3]
    to = [[0] * n for _ in range(2)]
    for i in range(3, 3 + 3 * m, 3):
        u, v, c = data[i] - 1, data[i + 1] - 1, data[i + 2]
        to[c][u] |= 1 << v
        to[c][v] |= 1 << u

    def step(S, nb):
        r = 0
        while S:
            low = S & -S
            r |= nb[low.bit_length() - 1]
            S ^= low
        return r

    def spread(start, length):
        # vertex set reached by every binary string, with multiplicity
        cur = Counter({start: 1})
        for _ in range(length):
            nxt = Counter()
            for S, k in cur.items():
                for nb in to:
                    R = step(S, nb)
                    if R:
                        nxt[R] += k
            cur = nxt
        return cur

    # meet in the middle: roads are bidirectional, so the second half
    # is walked backwards from any final house
    first = spread(1, d // 2)
    second = list(spread((1 << n) - 1, d - d // 2).items())
    total = 0
    for S, k in first.items():
        total += k * sum([w for R, w in second if R & S])
    print(total)

main()
