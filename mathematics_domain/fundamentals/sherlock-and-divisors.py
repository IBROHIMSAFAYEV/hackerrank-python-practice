# HackerRank: Sherlock and Divisors
# https://www.hackerrank.com/challenges/sherlock-and-divisors/problem

def cnt(n):
    c=0
    i=1
    while i*i<=n:
        if n%i==0:
            c+=1 if i*i==n else 2
        i+=1
    return c
for _ in range(int(input())):
    n=int(input())
    print(0 if n%2 else cnt(n//2))
