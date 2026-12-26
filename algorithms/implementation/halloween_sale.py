# HackerRank: Halloween Sale

p,d,m,s = map(int,input().split())
c = 0
while s >= p:
    s -= p
    c += 1
    p = max(p-d, m)
print(c)
