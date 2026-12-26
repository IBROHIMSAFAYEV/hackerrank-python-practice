# HackerRank: AND Product

import os 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    a, b = map(int, input().split())
    k = (a ^ b).bit_length()
    print(a >> k << k, file=out)
    
