# HackerRank: Road Maintenance

import os, sys
F = open(os.environ['OUTPUT_PATH'], 'w')
MOD = 10 ** 9 + 7
D = 6  # k in 0..5; only states with waiting + finished <= 5 matter

def build_merge():
    # g[j][k]: j arms wait at v for a later partner, k paths are finished
    st = [(j, k) for j in range(D) for k in range(D - j)]
    terms = {s: [] for s in st}
    for j, k in st:
        for t in range(D):
            for key, mul in (((j, k + t), 'a%d' % t),
                             ((j, k + t + 1), 'b%d' % t),
                             ((j + 1, k + t), 'b%d' % t),
                             ((j - 1, k + t + 1), 'b%d*%d' % (t, j))):
                if key in terms and (key[0] >= j or j):
                    terms[key].append('g%d%d*%s' % (j, k, mul))
    names = ','.join('g%d%d' % s for s in st)
    src = 'def merge(g,c):\n %s=g\n a0,a1,a2,a3,a4,a5,b0,b1,b2,b3,b4,b5=c\n return (%s)\n' % (
        names, ','.join('(%s)%%%d' % ('+'.join(terms[s]), MOD) for s in st))
    env = {}
    exec(src, env)
    return env['merge'], st

def main():
    data = list(map(int, sys.stdin.read().split()))
    n, m = data[:2]
    adj = [[] for _ in range(n + 1)]
    for i in range(2, 2 * n, 2):
        adj[data[i]].append(data[i + 1])
        adj[data[i + 1]].append(data[i])
    merge, st = build_merge()
    init = (1,) + (0,) * (len(st) - 1)
    parent = [0] * (n + 1)
    order = [1]
    for v in order:
        for u in adj[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    g = [init] * (n + 1)
    for v in reversed(order):
        x = g[v]
        if v == 1:
            print(x[m] % MOD, file=F)
            break
        # edge to parent unused, or used by a path starting at v / coming through v
        c = x[:6] + (x[0] + x[6], x[1] + x[7], x[2] + x[8], x[3] + x[9], x[4] + x[10], x[5])
        p = parent[v]
        g[p] = merge(g[p], c)

main()
F.flush()
