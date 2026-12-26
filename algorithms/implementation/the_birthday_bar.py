# HackerRank: Subarray Division
n = int(input())
A = list(map(int,input().split()))
d,m = map(int,input().split())
print(sum(sum(A[i:i+m])==d for i in range(n-m+1)))
