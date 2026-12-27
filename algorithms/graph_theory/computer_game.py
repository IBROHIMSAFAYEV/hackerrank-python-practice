# HackerRank: Computer Game

import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    top = 31700
    sieve = bytearray([1]) * top
    primes = []
    for i in range(2, top):
        if sieve[i]:
            primes.append(i)
            sieve[i * i::i] = bytes(len(range(i * i, top, i)))
    # product tree over the primes; nodes are [product, left, right]
    nodes = [(p, None, None) for p in primes]
    while len(nodes) > 1:
        nodes = [(x[0] * y[0], x, y) for x, y in zip(nodes[::2], nodes[1::2])] \
            + ([nodes[-1]] if len(nodes) % 2 else [])
    root = nodes[0]

    def split(g, node, res):
        # g: product of distinct primes that all lie below this node
        while node[1]:
            left = gcd(node[1][0] % g, g) if g > 1 else 1
            if left == g:
                node = node[1]
            elif left == 1:
                node = node[2]
            else:
                split(left, node[1], res)
                g //= left
                node = node[2]
        res.append(node[0])

    everything = root[0]
    facs = []
    known = {}
    for x in data[1:1 + 2 * n]:
        f = []
        g = gcd(everything % x, x)
        rest = x
        if g > 1:
            c = g
            while c > 1:
                rest //= c
                c = gcd(rest, c)
            if g not in known:
                split(g, root, f)
                known[g] = tuple(f)
            f = known[g]
        facs.append(tuple(f) + (rest,) if rest > 1 else tuple(f))
    a, b = facs[:n], facs[n:]
    shared = {p for f in a for p in f} & {p for f in b for p in f}

    # Every A chooses one of its primes, every B one of its own; a prime
    # chosen x times and y times removes min(x, y) pairs.  Numbers with the
    # same prime set are merged, then it is a max flow.
    def groups(side):
        cnt = {}
        for f in side:
            f = tuple(sorted(p for p in f if p in shared))
            if f:
                cnt[f] = cnt.get(f, 0) + 1
        return cnt

    ga, gb = groups(a), groups(b)
    ids = {p: i for i, p in enumerate(sorted(shared))}
    k = len(ids)
    S, T = k, k + 1
    adj = [[] for _ in range(k + 2)]
    to, cap = [], []

    def edge(u, v, c):
        adj[u].append(len(to))
        adj[v].append(len(to) + 1)
        to.extend((v, u))
        cap.extend((c, 0))

    for f, c in ga.items():
        if len(f) == 1:
            edge(S, ids[f[0]], c)
        else:
            adj.append([])
            v = len(adj) - 1
            edge(S, v, c)
            for p in reversed(f):
                edge(v, ids[p], c)
    for f, c in gb.items():
        if len(f) == 1:
            edge(ids[f[0]], T, c)
        else:
            adj.append([])
            v = len(adj) - 1
            for p in reversed(f):
                edge(ids[p], v, c)
            edge(v, T, c)
    size = len(adj)
    flow = 0
    while True:
        level = [-1] * size
        level[S] = 0
        queue = [S]
        for u in queue:
            if u == T:
                break
            lu = level[u] + 1
            for e in adj[u]:
                if cap[e]:
                    v = to[e]
                    if level[v] < 0:
                        level[v] = lu
                        queue.append(v)
        if level[T] < 0:
            break
        it = [0] * size
        path = []
        u = S
        while True:
            if u == T:
                f = min([cap[e] for e in path])
                flow += f
                cut = 0
                for i in range(len(path) - 1, -1, -1):
                    e = path[i]
                    cap[e] -= f
                    cap[e ^ 1] += f
                    if cap[e] == 0:
                        cut = i
                u = to[path[cut] ^ 1]
                del path[cut:]
                continue
            row = adj[u]
            i = it[u]
            want = level[u] + 1
            end = len(row)
            while i < end:
                e = row[i]
                if cap[e] and level[to[e]] == want:
                    break
                i += 1
            it[u] = i
            if i < end:
                path.append(e)
                u = to[e]
            elif u == S:
                break
            else:
                u = to[path.pop() ^ 1]
                it[u] += 1
    print(flow)


main()
