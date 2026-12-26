# HackerRank: Kitty's Calculations on a Tree

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 10**9 + 7
    n, q = data[0], data[1]
    adj = [[] for _ in range(n + 1)]
    p = 2
    for _ in range(n - 1):
        u, v = data[p], data[p + 1]
        p += 2
        adj[u].append(v)
        adj[v].append(u)
    # preorder numbering
    tin = [0] * (n + 1)
    dep = [0] * (n + 1)
    par = [0] * (n + 1)
    order = []
    stack = [1]
    while stack:
        u = stack.pop()
        tin[u] = len(order)
        order.append(u)
        d = dep[u] + 1
        for v in adj[u]:
            if v != par[u]:
                par[v] = u
                dep[v] = d
                stack.append(v)
    # depth of lca(u,v), tin u < tin v, is min(depth-1) over (tin u, tin v]
    table = [[dep[u] - 1 for u in order]]
    j = 1
    while 2 * j <= n:
        t = table[-1]
        table.append([x if x < y else y for x, y in zip(t, t[j:])])
        j *= 2
    out = []
    for _ in range(q):
        k = data[p]
        p += 1
        nodes = data[p:p + k]
        p += k
        if k < 2:
            out.append(0)
            continue
        nodes.sort(key=tin.__getitem__)
        total = sum(nodes)
        res = 0
        for v in nodes:
            res += v * dep[v] * (total - v)
        h = []
        for i in range(k - 1):
            a = tin[nodes[i]] + 1
            b = tin[nodes[i + 1]] + 1
            g = (b - a).bit_length() - 1
            tb = table[g]
            h.append(min(tb[a], tb[b - (1 << g)]))
        st = []
        cur = 0  # sum over i<j of v_i * min(h[i..j-1])
        s = 0
        for i in range(k - 1):
            x = h[i]
            w = nodes[i]
            while st and st[-1][0] >= x:
                y, z = st.pop()
                cur -= y * z
                w += z
            st.append((x, w))
            cur += x * w
            s += cur * nodes[i + 1]
        out.append((res - 2 * s) % MOD)
    print("\n".join(map(str, out)))

main()
