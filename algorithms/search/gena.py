# HackerRank: Gena Playing Hanoi

n = int(input())
loc = list(map(int, input().split()))
rods = [0] * 4
for i, r in enumerate(loc):
    rods[r - 1] |= 1 << i
goal = ((1 << n) - 1, 0, 0, 0)
start = (rods[0],) + tuple(sorted(rods[1:], reverse=True))

def solve():
    if start == goal:
        return 0
    seen = {start}
    level = [start]
    d = 0
    while level:
        d += 1
        nxt = []
        for st in level:
            for i in range(4):
                a = st[i]
                if not a:
                    continue
                low = a & -a
                for j in range(4):
                    b = st[j]
                    if i != j and (b == 0 or b & -b > low):
                        t = list(st)
                        t[i] = a ^ low
                        t[j] = b | low
                        x, y, z = t[1], t[2], t[3]
                        if x < y:
                            x, y = y, x
                        if y < z:
                            y, z = z, y
                        if x < y:
                            x, y = y, x
                        key = (t[0], x, y, z)
                        if key not in seen:
                            if key == goal:
                                return d
                            seen.add(key)
                            nxt.append(key)
        level = nxt

print(solve())
