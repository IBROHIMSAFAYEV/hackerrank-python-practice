# HackerRank: Maximum Perimeter Triangle

import os 
n = int(input())
a = sorted(map(int, input().split()))
tri = [t for t in zip(a, a[1:], a[2:]) if t[0] + t[1] > t[2]]
res = (tri[-1] if tri else (-1,))
print(*res, file=open(os.environ['OUTPUT_PATH'], 'w'))
