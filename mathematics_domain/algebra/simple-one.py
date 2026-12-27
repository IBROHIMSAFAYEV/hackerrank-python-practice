# HackerRank: Simple One
# https://www.hackerrank.com/challenges/simple-one/problem

M = 10**9 + 7
for _ in range(int(input())):
    p, q, n = map(int, input().split())
    # (q + i p)^n = re + i im, tan(n a) = im / re
    x, y = q % M, p % M
    a, b = 1, 0
    while n:
        if n & 1:
            a, b = (a * x - b * y) % M, (a * y + b * x) % M
        x, y = (x * x - y * y) % M, 2 * x * y % M
        n >>= 1
    print(b * pow(a, M - 2, M) % M)
