# HackerRank: Equalize the Array

n = int(input())
A = input().split()
print(n-max(A.count(x) for x in A))
