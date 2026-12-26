# HackerRank: Tower Breakers

for _ in range(int(input())):
    n, m = map(int, input().split())
    print(2 if n % 2 == 0 or m == 1 else 1)
