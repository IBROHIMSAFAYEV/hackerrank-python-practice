# HackerRank: Red John is Back

from itertools import accumulate
d = [1] * 4
while len(d) < 41:
    d.append(d[-1] + d[-4])
N = d[40] + 1
p = [1] * N
p[0] = p[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if p[i]:
        for j in range(i * i, N, i):
            p[j] = 0
c = list(accumulate(p))
for _ in range(int(input())):
    print(c[d[int(input())]])
