# HackerRank: Filling Jars
# https://www.hackerrank.com/challenges/filling-jars/problem

n,m=map(int,input().split())
s=0
for _ in range(m):
    a,b,k=map(int,input().split())
    s+=(b-a+1)*k
print(s//n)
