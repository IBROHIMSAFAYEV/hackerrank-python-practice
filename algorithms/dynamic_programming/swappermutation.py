# HackerRank: Swap Permutation

import sys, os
from itertools import accumulate
def main():
    M = 10 ** 9 + 7
    n, k = map(int, sys.stdin.read().split())
    a = [1] + [0] * k      # permutations by inversions
    b = [1] + [0] * k      # permutations by n - (number of cycles)
    for i in range(2, n + 1):
        p = list(accumulate(a))
        a = [x % M for x in p[:i]] + [(x - y) % M for x, y in zip(p[i:], p)]
        b = [1] + [(x + y * (i - 1)) % M for x, y in zip(b[1:], b)]
    return '%d %d' % (sum(a[k % 2::2]) % M, sum(b) % M)
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
