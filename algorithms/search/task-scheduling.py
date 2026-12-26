# HackerRank: Task Scheduling

import sys
data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
size = 1
while size <= max(data[1:2 * t + 1:2]):
    size *= 2
INF = 10 ** 18
total = [0] * (2 * size)
best = [-INF] * (2 * size)
out = []
for i in range(1, 2 * t + 1, 2):
    d, m = data[i], data[i + 1]
    p = size + d
    total[p] += m
    best[p] = total[p] - d
    p >>= 1
    while p:
        left = 2 * p
        total[p] += m
        x = best[left]
        y = total[left] + best[left + 1]
        best[p] = x if x > y else y
        p >>= 1
    out.append(max(0, best[1]))
print(*out, sep=chr(10))
