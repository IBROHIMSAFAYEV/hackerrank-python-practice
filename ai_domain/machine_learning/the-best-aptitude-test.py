# HackerRank: The Best Aptitude Test
# https://www.hackerrank.com/challenges/the-best-aptitude-test/problem

import sys
d = sys.stdin.read().split()
p = 1
def rank(a):
    s = sorted(range(len(a)), key=lambda i: a[i])
    r = [0.0] * len(a)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and a[s[j + 1]] == a[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2
        i = j + 1
    return r
def corr(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    a = sum((u - mx) * (v - my) for u, v in zip(x, y))
    b = (sum((u - mx) ** 2 for u in x) * sum((v - my) ** 2 for v in y)) ** 0.5
    return a / b if b else 0.0
for _ in range(int(d[0])):
    n = int(d[p]); p += 1
    rows = []
    for _ in range(6):
        rows.append(rank([float(v) for v in d[p:p + n]]))
        p += n
    print(1 + max(range(5), key=lambda i: corr(rows[0], rows[i + 1])))
