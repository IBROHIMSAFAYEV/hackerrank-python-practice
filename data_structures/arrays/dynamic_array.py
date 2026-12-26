# HackerRank: Dynamic Array

n,q = map(int,input().split())
arr = [[] for _ in range(n)]
last = 0
for _ in range(q):
    t,x,y = map(int,input().split())
    s = arr[(x^last)%n]
    if t == 1:
        s.append(y)
    else:
        last = s[y%len(s)]
        print(last)
