# HackerRank: Priyanka and Toys

import os 
n = int(input())
groups = []
for w in sorted(map(int, input().split())): groups += ([w] if not groups or w > groups[-1] + 4 else [])
print(len(groups), file=open(os.environ['OUTPUT_PATH'], 'w'))
