# HackerRank: Flipping bits

import os, sys 
q, *a = map(int, sys.stdin.read().split())
res = [str(x ^ (2**32 - 1)) for x in a]
print('\n'.join(res), file=open(os.environ['OUTPUT_PATH'], 'w'))
