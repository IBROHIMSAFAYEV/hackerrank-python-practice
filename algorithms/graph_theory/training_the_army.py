# HackerRank: Training the army

import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, t = data[0], data[1]
    c = data[2:2 + n]
    p = 2 + n
    # nodes: skills 0..n-1, wizards n..n+t-1, source, sink
    source, sink = n + t, n + t + 1
    cap = [{} for _ in range(n + t + 2)]

    def edge(u, v, w):
        cap[u][v] = cap[u].get(v, 0) + w
        cap[v].setdefault(u, 0)

    for i in range(n):
        edge(source, i, c[i])
        edge(i, sink, 1)
    for w in range(t):
        for side in range(2):
            k = data[p]
            for x in data[p + 1:p + 1 + k]:
                if side == 0:
                    edge(x - 1, n + w, 1)
                else:
                    edge(n + w, x - 1, 1)
            p += k + 1
    flow = 0
    while True:
        prev = {source: source}
        queue = [source]
        for u in queue:
            if sink in prev:
                break
            for v, w in cap[u].items():
                if w > 0 and v not in prev:
                    prev[v] = u
                    queue.append(v)
        if sink not in prev:
            break
        v = sink
        while v != source:
            u = prev[v]
            cap[u][v] -= 1
            cap[v][u] += 1
            v = u
        flow += 1
    print(flow)


main()
