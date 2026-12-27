# HackerRank: Ants
# https://www.hackerrank.com/challenges/ants/problem

n = int(input())
V = set(map(int, input().split()))
n = len(V)
m = 0
for v in V:
    if (v - 1) % 1000 not in V:
        l = 0
        while (v + l) % 1000 in V:
            l += 1
        m += l // 2
print(2 * ((n // 2) * (n - n // 2) * 200000 + m))
