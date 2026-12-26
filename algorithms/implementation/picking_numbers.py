# HackerRank: Picking Numbers
input()
A = list(map(int,input().split()))
print(max(A.count(x)+A.count(x+1) for x in set(A)))
