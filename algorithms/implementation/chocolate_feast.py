# HackerRank: Chocolate Feast

for _ in range(int(input())):
    n,c,m = map(int,input().split())
    t = w = n//c
    while w >= m:
        g = w//m
        t += g
        w = w%m+g
    print(t)
