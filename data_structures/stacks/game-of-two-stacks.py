# HackerRank: Game of Two Stacks
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
p = 1
for _ in range(data[0]):
    n, m, lim = data[p:p + 3]
    p += 3
    a = data[p:p + n]
    p += n
    b = data[p:p + m]
    p += m
    s = i = 0
    while i < n and s + a[i] <= lim:
        s += a[i]
        i += 1
    best = i
    j = 0
    while j < m:
        s += b[j]
        j += 1
        while s > lim and i > 0:
            i -= 1
            s -= a[i]
        if s > lim:
            break
        best = max(best, i + j)
    print(best, file=F)
F.flush()
