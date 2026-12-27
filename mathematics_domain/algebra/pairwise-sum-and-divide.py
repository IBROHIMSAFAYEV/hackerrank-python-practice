# HackerRank: Pairwise Sum and Divide
# https://www.hackerrank.com/challenges/pairwise-sum-and-divide/problem

for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    c1 = a.count(1)
    c2 = a.count(2)
    print(c1 * (n - 1) + c2 * (c2 - 1) // 2)
