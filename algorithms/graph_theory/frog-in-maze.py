# HackerRank: Frog in Maze
import sys

def main():
    data = sys.stdin.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    grid = data[3:3 + n]
    dest = list(range(n * m))
    p = 3 + n
    for _ in range(k):
        a, b, c, d = (int(x) - 1 for x in data[p:p + 4])
        p += 4
        dest[a * m + b] = c * m + d
        dest[c * m + d] = a * m + b
    cells = ''.join(grid)
    start = cells.index('A')

    # moves[x] = cells where the frog ends up after one jump from x
    moves = {}
    stack = [start]
    seen = {start}
    while stack:
        x = stack.pop()
        if cells[x] in '*%':
            moves[x] = []
            continue
        r, c = divmod(x, m)
        out = []
        for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= rr < n and 0 <= cc < m and grid[rr][cc] != '#':
                y = dest[rr * m + cc]
                out.append(y)
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        moves[x] = out

    # keep only the cells from which an exit can be reached
    back = {x: [] for x in moves}
    for x, out in moves.items():
        for y in out:
            back[y].append(x)
    good = {x for x in moves if cells[x] == '%'}
    stack = list(good)
    while stack:
        for x in back[stack.pop()]:
            if x not in good:
                good.add(x)
                stack.append(x)
    if start not in good:
        print(0)
        return

    order = sorted(x for x in good if cells[x] != '%')
    rows = {}
    for x in order:
        row = {x: 1.0}
        rhs = 0.0
        share = 1.0 / len(moves[x])
        for y in moves[x]:
            if y in good:
                if cells[y] == '%':
                    rhs += share
                else:
                    row[y] = row.get(y, 0.0) - share
        rows[x] = [row, rhs]
    users = {x: set() for x in order}
    for x in order:
        for y in rows[x][0]:
            users[y].add(x)
    # sparse elimination, the start cell last
    left = set(order)
    left.discard(start)
    while left:
        x = min(left, key=lambda z: len(users[z]))
        left.discard(x)
        row, rhs = rows.pop(x)
        piv = row.pop(x)
        for y in row:
            users[y].discard(x)
        users[x].discard(x)
        for u in users[x]:
            target = rows[u]
            tr = target[0]
            f = tr.pop(x) / piv
            for y, v in row.items():
                if y in tr:
                    tr[y] -= f * v
                else:
                    tr[y] = -f * v
                    users[y].add(u)
            target[1] -= f * rhs
    row, rhs = rows[start]
    print(rhs / row[start])

main()
