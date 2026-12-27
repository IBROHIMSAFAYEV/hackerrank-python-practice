# HackerRank: Flip
# https://www.hackerrank.com/challenges/flip/problem

import sys
def main():
    data = list(map(int, sys.stdin.read().split()))
    n, d = data[0], data[1]
    g = data[2:]
    m = n * n
    rows = []
    for i in range(m):
        x, y = divmod(i, n)
        r = 0
        for u in range(n):
            for v in range(n):
                if abs(u - x) + abs(v - y) <= d:
                    r |= 1 << (u * n + v)
        rows.append(r | (g[i] << m))
    where = []
    k = 0
    for c in range(m):
        b = 1 << c
        p = -1
        for i in range(k, m):
            if rows[i] & b:
                p = i
                break
        if p < 0:
            continue
        rows[k], rows[p] = rows[p], rows[k]
        t = rows[k]
        for i in range(m):
            if i != k and rows[i] & b:
                rows[i] ^= t
        where.append(c)
        k += 1
    for i in range(k, m):
        if rows[i]:
            print("Impossible")
            return
    res = [where[i] for i in range(k) if rows[i] >> m & 1]
    print("Possible")
    print(len(res))
    for c in res:
        print(c // n, c % n)
main()
