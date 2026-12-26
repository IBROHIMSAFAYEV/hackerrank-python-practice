# HackerRank: Queue using Two Stacks
import os, sys
F = sys.stdout
inbox, outbox = [], []
for _ in range(int(sys.stdin.readline())):
    op = sys.stdin.readline().split()
    if op[0] == '1':
        inbox.append(op[1])
        continue
    if not outbox:
        while inbox:
            outbox.append(inbox.pop())
    if op[0] == '2':
        outbox.pop()
    else:
        print(outbox[-1], file=F)
F.flush()
