# HackerRank: Simple Text Editor
import os, sys
F = sys.stdout
q = int(sys.stdin.readline())
s = ''
hist = []
for _ in range(q):
    op = sys.stdin.readline().split()
    if op[0] == '1':
        hist.append(s)
        s += op[1]
    elif op[0] == '2':
        hist.append(s)
        s = s[:len(s) - int(op[1])]
    elif op[0] == '3':
        print(s[int(op[1]) - 1], file=F)
    else:
        s = hist.pop()
F.flush()
