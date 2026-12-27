# HackerRank: The Trigram
# https://www.hackerrank.com/challenges/the-trigram/problem

import sys
c = {}
for s in ' '.join(sys.stdin.read().lower().split()).split('.'):
    w = s.split()
    for i in range(len(w) - 2):
        t = ' '.join(w[i:i + 3])
        c[t] = c.get(t, 0) + 1
best = None
for t in c:
    if best is None or c[t] > c[best]:
        best = t
print(best)
