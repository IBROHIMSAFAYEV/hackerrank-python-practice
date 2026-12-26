# HackerRank: The Great XOR

import os, sys 
q, *a = map(int, sys.stdin.read().split())
res = [str((1 << x.bit_length()) - 1 - x) for x in a]
print('\n'.join(res), file=open(os.environ['OUTPUT_PATH'], 'w'))
