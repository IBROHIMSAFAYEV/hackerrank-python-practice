# HackerRank: Sum vs XOR

import os 
n = int(input())
zeros = n.bit_length() - bin(n).count('1')
print(1 << zeros, file=open(os.environ['OUTPUT_PATH'], 'w'))
