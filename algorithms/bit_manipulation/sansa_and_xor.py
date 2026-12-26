# HackerRank: Sansa and XOR

import os 
from operator import xor 
from functools import reduce 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    print(reduce(xor, a[::2]) if n % 2 else 0, file=out)
    
