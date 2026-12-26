# HackerRank: ACM ICPC Team

from itertools import combinations
n,m = map(int,input().split())
A = [int(input().strip(),2) for _ in range(n)]
L = [bin(a|b).count('1') for a,b in combinations(A,2)]
print(max(L))
print(L.count(max(L)))
