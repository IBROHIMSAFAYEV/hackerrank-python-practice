# HackerRank: Cipher

import os 
n, k = map(int, input().split())
s = [0] + list(map(int, input().strip()))
r = [0] * k 
for i in range(len(s) - k): r.append(s[i+1] ^ s[i] ^ r[i])
print(''.join(map(str, r[k:])), file=open(os.environ['OUTPUT_PATH'], 'w'))
