# HackerRank: Easy sum
# https://www.hackerrank.com/challenges/easy-sum/problem

for _ in range(int(input())):
    n, m = map(int, input().split())
    q, r = divmod(n, m)
    print(q * (m * (m - 1) // 2) + r * (r + 1) // 2)
