# HackerRank: itertools.permutations()

# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import permutations
s, k = input().split()
for p in sorted(permutations(s, int(k))):
    print(''.join(p))
