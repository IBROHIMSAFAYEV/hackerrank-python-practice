# HackerRank: Xoring Ninja

import os 
from operator import or_ 
from functools import reduce 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    n = int(input())
    tot = reduce(or_, map(int, input().split()))
    print(tot * pow(2, n - 1, 10**9 + 7) % (10**9 + 7), file=out)
    
