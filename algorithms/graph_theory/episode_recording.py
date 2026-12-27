# HackerRank: Recording Episodes

import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    p = 1
    for _ in range(data[0]):
        n = data[p]
        p += 1
        times = []
        for i in range(p, p + 4 * n, 2):
            times.append((data[i], data[i + 1]))
        p += 4 * n
        # literal 2i = live airing, 2i+1 = repeat airing of episode i
        size = 2 * n
        implied = [0] * size
        for x in range(size):
            s, e = times[x]
            for y in range(size):
                if x // 2 != y // 2 and times[y][0] <= e and s <= times[y][1]:
                    implied[x] |= 1 << (y ^ 1)
        even = sum(1 << (2 * i) for i in range(n))

        def closure(x, window):
            chosen = todo = 1 << x
            while todo:
                low = todo & -todo
                todo ^= low
                new = implied[low.bit_length() - 1] & window & ~chosen
                chosen |= new
                todo |= new
            if chosen & even & (chosen >> 1):
                return 0
            return chosen

        def possible(l, r):
            # 2-SAT with limited backtracking
            window = (1 << (2 * r + 2)) - (1 << (2 * l))
            assigned = 0
            for i in range(l, r + 1):
                if not assigned >> (2 * i) & 3:
                    c = closure(2 * i, window) or closure(2 * i + 1, window)
                    if not c:
                        return False
                    assigned |= c
            return True

        best = (0, 0)
        l = 0
        for r in range(n):
            while not possible(l, r):
                l += 1
            if r - l > best[1] - best[0]:
                best = (l, r)
        print(best[0] + 1, best[1] + 1)


main()
