# HackerRank: Brick Tiling

P = [((1, 0), (2, 0), (2, 1)), ((1, 0), (2, 0), (2, -1)), ((0, 1), (1, 0), (2, 0)), ((0, 1), (1, 1), (2, 1)),
     ((0, 1), (0, 2), (1, 0)), ((0, 1), (0, 2), (1, 2)), ((1, 0), (1, 1), (1, 2)), ((1, 0), (1, -1), (1, -2))]
for _ in range(int(input())):
    n, m = map(int, input().split())
    g = [input().strip() for _ in range(n)]
    # profile dp: bit t of the key says whether the t-th cell from here is covered
    d = {0: 1}
    for i in range(n):
        for j in range(m):
            e = {}
            ms = []
            blocked = g[i][j] == '#'
            if not blocked:
                for p in P:
                    k = 1
                    for a, b in p:
                        r = i + a
                        c = j + b
                        if r >= n or c < 0 or c >= m or g[r][c] != '.':
                            break
                        k |= 1 << (a * m + b)
                    else:
                        ms.append(k)
            for k, v in d.items():
                if blocked or k & 1:
                    k >>= 1
                    e[k] = e.get(k, 0) + v
                else:
                    for q in ms:
                        if not k & q:
                            x = (k | q) >> 1
                            e[x] = e.get(x, 0) + v
            d = e
    print(d.get(0, 0) % (10**9 + 7))
