# HackerRank: Sequence Equation

n = int(input())
pos = {int(v): i+1 for i,v in enumerate(input().split())}
for x in range(1,n+1):
    print(pos[pos[x]])
