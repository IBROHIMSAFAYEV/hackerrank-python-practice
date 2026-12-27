# HackerRank: Cloudy Day 

import os 
read = lambda: list(map(int, input().split()))
n = int(input())
p, x = read(), read()
m = int(input())
y, r = read(), read()
ev = [(a, 1, b) for a, b in zip(x, p)]
ev += [(y[i] - r[i], 0, i) for i in range(m)]
ev += [(y[i] + r[i], 2, i) for i in range(m)]
ev.sort()
gain = [0] * m 
cnt = ids = sunny = 0
for _, t, v in ev:
    if t != 1: cnt += 1 - t; ids += (1 - t) * v; continue;
    if cnt == 0: sunny += v; continue;
    if cnt == 1: gain[ids] += v;
print(sunny + max(gain), file=open(os.environ['OUTPUT_PATH'], 'w'))
