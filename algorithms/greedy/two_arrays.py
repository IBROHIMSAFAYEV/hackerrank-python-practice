# HackerRank: Permuting Two Arrays

import os 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    n, k = map(int, input().split())
    a = sorted(map(int, input().split()))
    b = sorted(map(int, input().split()), reverse=True)
    print('YES' if all(x + y >= k for x, y in zip(a, b)) else 'NO', file=out)
    
