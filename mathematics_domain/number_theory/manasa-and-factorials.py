# HackerRank: Manasa and Factorials
# https://www.hackerrank.com/challenges/manasa-and-factorials/problem

def z(m):
    r = 0
    while m:
        m //= 5
        r += m
    return r
for _ in range(int(input())):
    n = int(input())
    lo, hi = 1, n
    while lo < hi:
        c = (lo + hi) // 2
        if z(5 * c) >= n:
            hi = c
        else:
            lo = c + 1
    print(5 * lo)
