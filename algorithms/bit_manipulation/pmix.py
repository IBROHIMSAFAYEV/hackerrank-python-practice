# HackerRank: Mixing proteins

import os
n, k = map(int, input().split())
s = input().strip()
x = int(s.translate(str.maketrans('ABCD', '0123')), 16)
mask = (1 << 4 * n) - 1
b = 0
while k >> b:
    if k >> b & 1:
        d = pow(2, b, n)
        x ^= (x << 4 * d | x >> 4 * (n - d)) & mask
    b += 1
res = ('%x' % x).zfill(n).translate(str.maketrans('0123', 'ABCD'))
print(res, file=open(os.environ['OUTPUT_PATH'], 'w'))
