# HackerRank: Tree Pruning

import sys, os
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[0], d[1]
    w = d[2:2 + n]
    adj = [[] for _ in range(n)]
    p = 2 + n
    for _ in range(n - 1):
        u, v = d[p] - 1, d[p + 1] - 1
        p += 2
        adj[u].append(v)
        adj[v].append(u)
    par = [-1] * n
    order = []
    st = [0]
    while st:
        u = st.pop()
        order.append(u)
        for v in adj[u]:
            if v != par[u]:
                par[v] = u
                st.append(v)
    size = [1] * n
    for u in reversed(order):
        if par[u] >= 0:
            size[par[u]] += size[u]
    # preorder with the heaviest child last keeps only O(log n) dp rows alive
    order = []
    st = [0]
    while st:
        u = st.pop()
        order.append(u)
        ch = [v for v in adj[u] if v != par[u]]
        if ch:
            h = max(ch, key=size.__getitem__)
            st.append(h)
            for v in ch:
                if v != h:
                    st.append(v)
    first = [n] * (n + 1)   # smallest preorder position whose subtree ends at e
    for i in range(n - 1, -1, -1):
        first[i + size[order[i]]] = i
    zero = [0] * (k + 1)
    rows = {n: zero}
    cur = zero
    for i in range(n - 1, -1, -1):
        u = order[i]
        x = w[u]
        e = i + size[u]
        q = rows[e]
        if x >= 0 or True:
            nc = [cur[0] + x]
            nc += [a + x if a + x > b else b for a, b in zip(cur[1:], q)]
        if first[e] == i and e != i + 1:
            del rows[e]
        elif first[e] == i:
            rows.pop(e, None)
        cur = nc
        if first[i] < i:
            rows[i] = cur
    return max(cur)
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
