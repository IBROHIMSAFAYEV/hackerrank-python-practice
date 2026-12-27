# HackerRank: Eugene and Big Number
# https://www.hackerrank.com/challenges/eugene-and-big-number/problem

for _ in range(int(input())):
    a, n, m = map(int, input().split())
    b = 10 ** len(str(a))
    print(a * ((pow(b, n, m * (b - 1)) - 1) // (b - 1)) % m)
