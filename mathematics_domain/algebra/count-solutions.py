# HackerRank: Count Solutions
# https://www.hackerrank.com/challenges/count-solutions/problem

from math import isqrt
for _ in range(int(input())):
    a, b, c, d = map(int, input().split())
    cnt = 0
    bb = b * b
    for x in range(1, c + 1):
        disc = bb - 4 * x * (x - a)
        if disc < 0:
            if x > a:
                break
            continue
        r = isqrt(disc)
        if r * r != disc:
            continue
        # r and b always share parity
        if 1 <= (b + r) // 2 <= d:
            cnt += 1
        if r and 1 <= (b - r) // 2 <= d:
            cnt += 1
    print(cnt)
