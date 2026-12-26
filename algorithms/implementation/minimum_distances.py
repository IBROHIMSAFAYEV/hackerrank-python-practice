# HackerRank: Minimum Distances

input()
last = {}
best = -1
for i,x in enumerate(input().split()):
    if x in last and (best < 0 or i-last[x] < best):
        best = i-last[x]
    last[x] = i
print(best)
