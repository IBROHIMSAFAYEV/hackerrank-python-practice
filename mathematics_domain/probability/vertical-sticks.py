# HackerRank: Vertical Sticks
# https://www.hackerrank.com/challenges/vertical-sticks/problem

for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    print("%.2f" % sum((n + 1) / (1 + sum(1 for w in a if w >= v)) for v in a))
