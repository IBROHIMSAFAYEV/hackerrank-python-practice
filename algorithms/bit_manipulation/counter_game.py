# HackerRank: Counter game

import os 
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())): print(['Richard', 'Louise'][bin(int(input()) - 1).count('1') % 2], file=out)
