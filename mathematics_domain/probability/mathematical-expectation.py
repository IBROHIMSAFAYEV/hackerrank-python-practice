# HackerRank: Mathematical Expectation
# https://www.hackerrank.com/challenges/mathematical-expectation/problem

from fractions import Fraction
K, N = map(int, input().split())
def moments(limit):
    # T[k] = permutations of n elements with k monotone runs (k-1 turning points)
    T = [0, 2]
    f = 2
    res = {}
    for n in range(3, limit + 1):
        U = [0] * n
        for k in range(1, n):
            x = k * T[k] if k < len(T) else 0
            if k - 1 < len(T):
                x += 2 * T[k-1]
            if k >= 2:
                x += (n - k) * T[k-2]
            U[k] = x
        T = U
        f *= n
        res[n] = Fraction(sum(T[k] * (k - 1) ** K for k in range(1, n)), f)
    return res
M = moments(30)
xs = list(range(20, 20 + K + 1))
ans = Fraction(0)
for x in xs:
    t = M[x]
    for y in xs:
        if y != x:
            t *= Fraction(N - y, x - y)
    ans += t
print("%d / %d" % (ans.numerator, ans.denominator))
