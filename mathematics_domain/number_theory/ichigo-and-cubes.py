# HackerRank: Ichigo and Cubes
# https://www.hackerrank.com/challenges/ichigo-and-cubes/problem

def f(a, b):
    return (a + 1) * (b + 1) // 2 - 1
for _ in range(int(input())):
    p, q, r = map(int, input().split())
    print((f(p, q) + f(q, r) + f(p, r) - p - q - r + 1) % (10**9 + 7))
