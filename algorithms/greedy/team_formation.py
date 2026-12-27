# HackerRank: Team Formation

import sys 
from heapq import heappush, heappop 
from collections import defaultdict 
for row in sys.stdin.read().split('\n')[1:]:
    if not row.strip(): continue;
    d = defaultdict(list)
    for x in sorted(map(int, row.split()[1:])): h = d[x-1]; heappush(d[x], heappop(h) + 1 if h else 1)
    print(min((h[0] for h in d.values() if h), default=0))
    
