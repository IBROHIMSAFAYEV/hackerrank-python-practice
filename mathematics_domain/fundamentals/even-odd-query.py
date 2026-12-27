# HackerRank: Even Odd Query
# https://www.hackerrank.com/challenges/even-odd-query/problem

import sys
D=list(map(int,sys.stdin.read().split()))
n=D[0]
A=D[1:n+1]+[1]
q=D[n+1]
out=[]
for i in range(n+2,n+2+2*q,2):
    x=D[i]
    y=D[i+1]
    odd=A[x-1]%2 or (x<y and A[x]==0)
    out.append("Odd" if odd else "Even")
print("\n".join(out))
