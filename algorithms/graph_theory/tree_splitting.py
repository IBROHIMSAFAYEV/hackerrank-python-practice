# HackerRank: Tree Splitting

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    adj = [set() for _ in range(n + 1)]
    for i in range(1, 2 * n - 1, 2):
        u, v = data[i], data[i + 1]
        adj[u].add(v)
        adj[v].add(u)
    p = 2 * n - 1
    comp = [0] * (n + 1)
    size = [n]
    ans = 0
    out = []
    for x in data[p + 1:p + 1 + data[p]]:
        v = ans ^ x
        c = comp[v]
        ans = size[c]
        out.append(ans)
        parts = []
        for w in adj[v]:
            adj[w].discard(v)
            parts.append(([w], [v]))
        # Walk all parts in step until a single (largest) one is left; it
        # keeps the old label, the finished ones get new labels.
        rest = ans - 1
        i = 0
        while len(parts) > 1:
            going = []
            for part in parts:
                order, par = part
                u = order[i]
                pu = par[i]
                for w in adj[u]:
                    if w != pu:
                        order.append(w)
                        par.append(u)
                if len(order) > i + 1:
                    going.append(part)
                else:
                    done = order
                    if len(going) == 0 and part is parts[-1]:
                        # everything ended together: last one keeps label
                        continue
                    label = len(size)
                    size.append(len(done))
                    rest -= len(done)
                    for u in done:
                        comp[u] = label
            parts = going
            i += 1
        size[c] = rest
    print('\n'.join(map(str, out)))


main()
