# HackerRank: Beautiful Pairs

import os 
from collections import Counter 
n = int(input())
a = Counter(input().split())
b = Counter(input().split())
common = sum((a & b).values())
res = (common + 1 if common < n else n - 1)
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
