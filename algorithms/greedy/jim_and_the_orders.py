# HackerRank: Jim and the Orders

import os 
n = int(input())
done = [sum(map(int, input().split())) for _ in range(n)]
res = sorted(range(1, n + 1), key=lambda i: (done[i-1], i))
print(*res, file=open(os.environ['OUTPUT_PATH'], 'w'))
