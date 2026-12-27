# HackerRank: Cutting Boards

import os 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    m, n = map(int, input().split())
    cuts = [(int(c), t) for t in (0, 1) for c in input().split()]
    cuts.sort(reverse=True)
    seg = [1, 1]
    total = 0
    for c, t in cuts: total += c * seg[1-t]; seg[t] += 1
    print(total % (10**9 + 7), file=out)
    
