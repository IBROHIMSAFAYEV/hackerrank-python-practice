# HackerRank: Baby Step, Giant Step
# https://www.hackerrank.com/challenges/baby-step-giant-step/problem

import sys
d = list(map(int, sys.stdin.read().split()))
out = []
for i in range(1, 3*d[0]+1, 3):
    a, b, x = d[i:i+3]
    if x == 0:
        out.append(0)
    elif x == a or x == b:
        out.append(1)
    elif x < b:
        out.append(2)
    else:
        out.append((x+b-1)//b)
print("\n".join(map(str, out)))
