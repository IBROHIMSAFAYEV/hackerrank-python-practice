# HackerRank: Maximizing XOR

import os 
def maximizingXor(l, r):
    x = (l ^ r)
    return (1 << x.bit_length()) - 1
l = int(input())
r = int(input())
print(maximizingXor(l, r), file=open(os.environ['OUTPUT_PATH'], 'w'))
