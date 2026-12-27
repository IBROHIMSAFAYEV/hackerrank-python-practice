# HackerRank: Akhil and GF
# https://www.hackerrank.com/challenges/akhil-and-gf/problem

for _ in range(int(input())):
    n, m = map(int, input().split())
    print((pow(10, n, 9 * m) - 1) % (9 * m) // 9)
