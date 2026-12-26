# HackerRank: Connected Cells in a Grid

n = int(input())
m = int(input())
cells = set()
for i in range(n):
    for j, v in enumerate(input().split()):
        if v == '1':
            cells.add((i, j))
best = 0
while cells:
    stack = [cells.pop()]
    size = 0
    while stack:
        i, j = stack.pop()
        size += 1
        for u in range(i - 1, i + 2):
            for v in range(j - 1, j + 2):
                if (u, v) in cells:
                    cells.remove((u, v))
                    stack.append((u, v))
    best = max(best, size)
print(best)
