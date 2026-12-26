# HackerRank: Taum and B'day
for _ in range(int(input())):
    b,w = map(int,input().split())
    x,y,z = map(int,input().split())
    print(b*min(x,y+z)+w*min(y,x+z))
