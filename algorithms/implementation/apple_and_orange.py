# HackerRank: Apple and Orange

s,t = map(int,input().split())
a,b = map(int,input().split())
input()
A = list(map(int,input().split()))
B = list(map(int,input().split()))
print(sum(s<=a+x<=t for x in A))
print(sum(s<=b+x<=t for x in B))
