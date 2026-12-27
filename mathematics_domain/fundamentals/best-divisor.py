# HackerRank: Best Divisor
# https://www.hackerrank.com/challenges/best-divisor/problem

n=int(input())
print(min((d for d in range(1,n+1) if n%d==0),key=lambda d:(-sum(map(int,str(d))),d)))
