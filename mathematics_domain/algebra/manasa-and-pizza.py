# HackerRank: Manasa and Pizza
# https://www.hackerrank.com/challenges/manasa-and-pizza/problem

import sys
P = 10**9 + 7
d = sys.stdin.read().split()
r = pow(2, (P+1)//4, P)
u = (3 + 2*r) % P
v = (3 - 2*r) % P
ans = 1
for s in d[1:1+int(d[0])]:
    a = int(s)
    ans = ans * (pow(u, a, P) + pow(v, a, P)) % P
print(ans)
