# HackerRank: Binomial Coefficients
# https://www.hackerrank.com/challenges/binomial-coefficients/problem

for _ in range(int(input())):
    n, p = map(int, input().split())
    r = 1
    x = n
    while x:
        x, d = divmod(x, p)
        r *= d + 1
    print(n + 1 - r)
