# HackerRank: King and Four Sons

import sys, os
def main():
    M = 10 ** 9 + 7
    d = list(map(int, sys.stdin.read().split()))
    n, K = d[0], d[1]
    inv4 = pow(4, M - 2, M)
    def f(A):
        # sum of C(A,4j) = (2^A + 2*Re((1+i)^A)) / 4 for A >= 1
        h, r = divmod(A, 8)
        re = (1, 1, 0, -2, -4, -4, 0, 8)[r] * pow(16, h, M)
        return (pow(2, A, M) + 2 * re) * inv4 % M
    dp = [1] + [0] * K
    for A in d[2:2 + n]:
        v = f(A)
        dp = [1] + [(x + y * v) % M for x, y in zip(dp[1:], dp)]
    return dp[K]
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
