# HackerRank: Yet Another Minimax Problem

import os 
n = int(input())
a = sorted(set(map(int, input().split())))
d = max((a[0] ^ a[-1]).bit_length() - 1, 0)
hi = [x for x in a if x >> d == a[-1] >> d]
lo = [x for x in a if x >> d != a[-1] >> d]
res = min((x ^ y for x in hi for y in lo), default=0)
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
