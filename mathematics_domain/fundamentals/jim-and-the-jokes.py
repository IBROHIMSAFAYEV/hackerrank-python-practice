# HackerRank: Jim and the Jokes
# https://www.hackerrank.com/challenges/jim-and-the-jokes/problem

from collections import Counter
C=Counter()
for _ in range(int(input())):
    m,d=input().split()
    m=int(m)
    d=str(int(d))
    if m>1 and all(int(c)<m for c in d):
        C[int(d,m)]+=1
print(sum(v*(v-1)//2 for v in C.values()))
