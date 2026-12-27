# HackerRank: Strange Grid Again
# https://www.hackerrank.com/challenges/strange-grid/problem

r,c=map(int,input().split())
print((r-1)//2*10+(r-1)%2+2*(c-1))
