# HackerRank: Minimum Absolute Difference in an Array

import os 
n = int(input())
a = sorted(map(int, input().split()))
res = min(y - x for x, y in zip(a, a[1:]))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
