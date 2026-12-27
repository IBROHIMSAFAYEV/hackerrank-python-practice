# HackerRank: Matrix Tracing
# https://www.hackerrank.com/challenges/matrix-tracing/problem

P=10**9+7
N=2*10**6+5
F=[1]*N
for i in range(1,N):
    F[i]=F[i-1]*i%P
for _ in range(int(input())):
    n,m=map(int,input().split())
    print(F[n+m-2]*pow(F[n-1]*F[m-1],P-2,P)%P)
