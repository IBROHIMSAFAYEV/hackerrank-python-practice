# HackerRank: itertools.combinations()

# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import combinations
s, k = input().split()
s = sorted(s)
for r in range(1, int(k) + 1):
    for c in combinations(s, r): print(''.join(c))
