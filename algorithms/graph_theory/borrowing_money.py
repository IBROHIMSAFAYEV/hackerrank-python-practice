# HackerRank: Demanding Money

import sys
from functools import lru_cache


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, m = data[0], data[1]
    c = data[2:2 + n]
    nb = [1 << i for i in range(n)]
    for i in range(2 + n, 2 + n + 2 * m, 2):
        a, b = data[i] - 1, data[i + 1] - 1
        nb[a] |= 1 << b
        nb[b] |= 1 << a

    @lru_cache(None)
    def go(mask):
        if not mask:
            return 0, 1
        i = mask.bit_length() - 1
        if nb[i] & mask == 1 << i:
            s, w = go(mask ^ (1 << i))
            return (s + c[i], w) if c[i] else (s, 2 * w)
        s1, w1 = go(mask ^ (1 << i))
        s2, w2 = go(mask & ~nb[i])
        s2 += c[i]
        if s1 == s2:
            return s1, w1 + w2
        return (s1, w1) if s1 > s2 else (s2, w2)

    print(*go((1 << n) - 1))


main()
