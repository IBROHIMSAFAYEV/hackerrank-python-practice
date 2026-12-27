# HackerRank: Goodland Electricity

import os 
n, k = map(int, input().split())
a = list(map(int, input().split()))
i = cnt = 0
while i < n:
    j = min(n - 1, i + k - 1)
    low = max(i - k, -1)
    while j > low and a[j] == 0: j -= 1
    if j <= low: cnt = -1; break;
    cnt += 1; i = (j + k)
print(cnt, file=open(os.environ['OUTPUT_PATH'], 'w'))
