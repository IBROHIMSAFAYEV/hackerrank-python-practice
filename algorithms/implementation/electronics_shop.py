# HackerRank: Electronics Shop

b,n,m = map(int,input().split())
K = set(map(int,input().split()))
D = set(map(int,input().split()))
print(max((x+y for x in K for y in D if x+y<=b), default=-1))
