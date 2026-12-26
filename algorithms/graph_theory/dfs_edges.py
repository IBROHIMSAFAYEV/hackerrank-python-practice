# HackerRank: DFS Edges

def main():
    t, b, f, c = map(int, input().split())
    n = t + 1
    # depth = sum of node depths: back <= depth, forward <= depth - t,
    # cross <= n(n-1)/2 - depth
    depth = max(b, f + t)
    if n * (n - 1) // 2 - depth < c:
        print(-1)
        return
    # a chain of h nodes below the root, one node at depth extra + 1,
    # and leaves directly under the root
    h = 0
    while h < t and (h + 1) * (h + 2) // 2 + (t - h - 1) <= depth:
        h += 1
    extra = depth - h * (h + 1) // 2 - (t - h)
    up = [0] * (n + 1)
    for v in range(2, h + 2):
        up[v] = v - 1
    for v in range(h + 2, n + 1):
        up[v] = 1
    if extra:
        up[h + 2] = extra + 1
    tree = [[] for _ in range(n + 1)]
    more = [[] for _ in range(n + 1)]
    for v in range(2, n + 1):
        tree[up[v]].append(v)
    for v in range(2, n + 1):
        above = []
        u = up[v]
        while u and (b > 0 or f > 0 or v > h + 1):
            above.append(u)
            if b > 0:
                more[v].append(u)
                b -= 1
            if u != up[v] and f > 0:
                more[u].append(v)
                f -= 1
            u = up[u]
        if v > h + 1:
            above = set(above)
            for u in range(1, v):
                if c == 0:
                    break
                if u not in above:
                    more[v].append(u)
                    c -= 1
    print(n)
    for v in range(1, n + 1):
        row = tree[v] + more[v]
        print(len(row), *row)


main()
