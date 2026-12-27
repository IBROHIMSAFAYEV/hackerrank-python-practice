# HackerRank: Winning Lottery Ticket

import os, sys 
from collections import Counter 
tickets = sys.stdin.read().split()[1:]
cnt = Counter(sum(1 << int(ch) for ch in set(t)) for t in tickets)
total = sum(p * q for x, p in cnt.items() for y, q in cnt.items() if x | y == 1023)
print((total - cnt[1023]) // 2, file=open(os.environ['OUTPUT_PATH'], 'w'))
