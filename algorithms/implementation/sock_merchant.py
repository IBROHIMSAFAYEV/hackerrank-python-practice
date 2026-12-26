# HackerRank: Sales by Match

input()
A = list(map(int,input().split()))
print(sum(A.count(x)//2 for x in set(A)))
