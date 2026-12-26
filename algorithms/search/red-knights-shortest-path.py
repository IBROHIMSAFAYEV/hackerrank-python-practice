# HackerRank: Red Knight's Shortest Path

n = int(input())
r, c, er, ec = map(int, input().split())
moves = [('UL', -2, -1), ('UR', -2, 1), ('R', 0, 2), ('LR', 2, 1), ('LL', 2, -1), ('L', 0, -2)]
dist = {(er, ec): 0}
queue = [(er, ec)]
for x, y in queue:
    for _, dx, dy in moves:
        p = (x + dx, y + dy)
        if 0 <= p[0] < n and 0 <= p[1] < n and p not in dist:
            dist[p] = dist[(x, y)] + 1
            queue.append(p)
if (r, c) not in dist:
    print('Impossible')
else:
    path = []
    while (r, c) != (er, ec):
        for name, dx, dy in moves:
            p = (r + dx, c + dy)
            if dist.get(p, -1) == dist[(r, c)] - 1:
                path.append(name)
                r, c = p
                break
    print(len(path))
    print(*path)
