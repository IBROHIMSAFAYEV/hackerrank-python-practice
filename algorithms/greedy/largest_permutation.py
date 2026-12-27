# HackerRank: Largest Permutation

import os 
n, k = map(int, input().split())
a = list(map(int, input().split()))
pos = {v: i for i, v in enumerate(a)}
for i in range(n):
    want = (n - i)
    if k > 0 and a[i] != want: j = pos[want]; a[j] = a[i]; pos[a[i]] = j; a[i] = want; k -= 1
print(*a, file=open(os.environ['OUTPUT_PATH'], 'w'))
