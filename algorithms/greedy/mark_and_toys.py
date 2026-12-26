# HackerRank: Mark and Toys

import os 
from itertools import accumulate 
n, k = map(int, input().split())
prices = sorted(map(int, input().split()))
res = sum(s <= k for s in accumulate(prices))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
