# HackerRank: Beautiful Triplets

from collections import Counter
n,d = map(int,input().split())
C = Counter(map(int,input().split()))
print(sum(C[x]*C[x+d]*C[x+2*d] for x in list(C)))
