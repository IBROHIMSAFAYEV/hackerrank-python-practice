# HackerRank: Divisible Sum Pairs

n,k = map(int,input().split())
A = list(map(int,input().split()))
print(sum((A[i]+A[j])%k==0 for i in range(n) for j in range(i+1,n)))
