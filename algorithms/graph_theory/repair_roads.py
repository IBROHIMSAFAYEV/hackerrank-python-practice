# HackerRank: Repair Roads

import sys


def combine(a, b):
    # best number of links among a edges with one free end and b with two
    return b + a // 2 if a else max(b - 1, 0)


def solve(n, edges):
    if n == 1:
        return 0
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    parent = [-1] * n
    order = [0]
    for u in order:
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    # state (a, b): a in {0, 1, 2} keeps zero/odd/even>0, b in {0, 1}
    states = [{(0, 0): 0} for _ in range(n)]
    result = 0
    for v in reversed(order):
        st = states[v]

        def finish(da, db):
            # stored value already counts b + a // 2 for merged children
            best = 0
            for (a, b), val in st.items():
                gain = combine(a + da, b + db) - (b + a // 2)
                best = max(best, val + gain)
            return best

        if parent[v] < 0:
            result = finish(0, 0)
            break
        # links in the subtree when the parent edge keeps s free ends
        f = (finish(0, 1), finish(1, 0), finish(0, 0))
        p = parent[v]
        new = {}
        for (a, b), val in states[p].items():
            for s, key, add in ((0, (a, b), 0),
                                (1, (a + 1 if a < 2 else 1, b), a & 1),
                                (2, (a, 1), 1)):
                t = val + f[s] + add
                if new.get(key, -1) < t:
                    new[key] = t
        states[p] = new
    return n - 1 - result


def main():
    data = list(map(int, sys.stdin.read().split()))
    p = 1
    for _ in range(data[0]):
        n = data[p]
        p += 1
        e = data[p:p + 2 * (n - 1)]
        p += 2 * (n - 1)
        print(solve(n, list(zip(e[::2], e[1::2]))))


main()
