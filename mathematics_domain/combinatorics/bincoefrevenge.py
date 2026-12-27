# HackerRank: Binomial Coefficients Revenge
# https://www.hackerrank.com/challenges/bincoefrevenge/problem

def pairs(s, p):
    if s < 0 or s > 2*p - 2:
        return 0
    return s + 1 if s < p else 2*p - 1 - s

for _ in range(int(input())):
    n, p = map(int, input().split())
    a, b = [1], [0]      # polynomials in number of carries, by current carry
    while n:
        d = n % p
        n //= p
        w = [[pairs(d + p*o - c, p) for o in (0, 1)] for c in (0, 1)]
        x = [i*w[0][0] + j*w[1][0] for i, j in zip(a, b)] + [0]
        y = [0] + [i*w[0][1] + j*w[1][1] for i, j in zip(a, b)]
        a, b = x, y
    while a[-1] == 0:
        a.pop()
    print(*a)
