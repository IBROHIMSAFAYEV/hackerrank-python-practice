# HackerRank: Basic Statistics Warmup
# https://www.hackerrank.com/challenges/stat-warmup/problem

from collections import Counter
n = int(input())
a = sorted(map(int, input().split()))
n = len(a)
m = sum(a) / n
med = a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2
c = Counter(a)
top = max(c.values())
mode = min(k for k in c if c[k] == top)
sd = (sum((x - m) ** 2 for x in a) / n) ** 0.5
e = 1.96 * sd / n ** 0.5
print("%.1f" % m)
print("%.1f" % med)
print(mode)
print("%.1f" % sd)
print("%.1f %.1f" % (m - e, m + e))
