# HackerRank: Counting Special Sub-Cubes

for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    # c[x][y][z]: maximum of the k-cube whose lowest corner is (x, y, z)
    c = [[a[(x * n + y) * n:(x * n + y + 1) * n] for y in range(n)] for x in range(n)]
    res = []
    for k in range(1, n + 1):
        if k > 1:
            c = [[list(map(max, r, r[1:])) for r in p] for p in c]
            c = [[list(map(max, r, s)) for r, s in zip(p, p[1:])] for p in c]
            c = [[list(map(max, r, s)) for r, s in zip(p, q)] for p, q in zip(c, c[1:])]
        res.append(sum(r.count(k) for p in c for r in p))
    print(*res)
