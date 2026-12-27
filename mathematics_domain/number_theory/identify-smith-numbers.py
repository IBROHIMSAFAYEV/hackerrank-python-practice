# HackerRank: Identify Smith Numbers
# https://www.hackerrank.com/challenges/identify-smith-numbers/problem

n = int(input())
ds = lambda v: sum(map(int, str(v)))
m = n
s = 0
d = 2
while d * d <= m:
    while m % d == 0:
        s += ds(d)
        m //= d
    d += 1
if m == n:
    print(0)
else:
    if m > 1:
        s += ds(m)
    print(1 if s == ds(n) else 0)
