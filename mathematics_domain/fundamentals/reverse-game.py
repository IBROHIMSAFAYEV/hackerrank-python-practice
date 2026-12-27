# HackerRank: Reverse Game
# https://www.hackerrank.com/challenges/reverse-game/problem

for _ in range(int(input())):
    n,k=map(int,input().split())
    print(2*k+1 if k<n//2 else 2*(n-1-k))
