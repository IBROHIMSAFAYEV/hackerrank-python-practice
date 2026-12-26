# HackerRank: Grid Challenge

import os 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
        n = int(input())
        g = [sorted(input().strip()) for _ in range(n)]
        ok = all(list(c) == sorted(c) for c in zip(*g))
        print('YES' if ok else 'NO', file=out)
        
