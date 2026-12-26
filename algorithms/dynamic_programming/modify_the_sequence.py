# HackerRank: Modify The Sequence

from bisect import bisect_right
n = int(input())
a = list(map(int, input().split()))
t = []
for i, v in enumerate(a):
    v -= i + 1
    if v < 0:
        continue
    p = bisect_right(t, v)
    if p == len(t):
        t.append(v)
    else:
        t[p] = v
print(len(a) - len(t))
