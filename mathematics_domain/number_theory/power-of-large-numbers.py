# HackerRank: Power of large numbers
# https://www.hackerrank.com/challenges/power-of-large-numbers/problem

M = 10 ** 9 + 7
def md(s, m):
    r = 0
    for i in range(0, len(s), 1000):
        t = s[i:i + 1000]
        r = (r * pow(10, len(t), m) + int(t)) % m
    return r
for _ in range(int(input())):
    a, b = input().split()
    print(pow(md(a, M), md(b, M - 1), M))
