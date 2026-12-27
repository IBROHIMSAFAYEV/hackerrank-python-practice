# HackerRank: Problem solving

import sys

sys.setrecursionlimit(10000)


def main():
    data = list(map(int, sys.stdin.read().split()))
    p = 1
    for _ in range(data[0]):
        n, k = data[p], data[p + 1]
        v = data[p + 2:p + 2 + n]
        p += 2 + n
        nxt = [0] * n  # bitmask of problems that may follow i
        for i in range(n):
            for j in range(i + 1, n):
                if abs(v[i] - v[j]) >= k:
                    nxt[i] |= 1 << j
        match = [-1] * n
        free = 0

        def augment(i):
            nonlocal free
            while True:
                c = nxt[i] & free
                if not c:
                    return False
                low = c & -c
                free ^= low
                j = low.bit_length() - 1
                if match[j] < 0 or augment(match[j]):
                    match[j] = i
                    return True

        days = n
        for i in range(n):
            free = (1 << n) - 1
            if augment(i):
                days -= 1
        print(days)


main()
