# HackerRank: Zurikela's Graph

import sys, os
def main():
    d = sys.stdin.read().split()
    Q = int(d[0])
    w = [0]
    adj = [[]]
    dead = [False]
    def best(r):
        order = []
        st = [(r, 0)]
        dead[r] = True
        while st:
            u, p = st.pop()
            order.append((u, p))
            for v in adj[u]:
                if not dead[v]:
                    dead[v] = True
                    st.append((v, u))
        inc = {}
        exc = {}
        for u, p in order:
            inc[u] = w[u]
            exc[u] = 0
        for u, p in reversed(order):
            if p:
                inc[p] += exc[u]
                exc[p] += max(inc[u], exc[u])
        return max(inc[r], exc[r])
    p = 1
    for _ in range(Q):
        t = d[p]
        if t == 'A':
            w.append(int(d[p + 1])); adj.append([]); dead.append(False)
            p += 2
        elif t == 'B':
            x, y = int(d[p + 1]), int(d[p + 2])
            adj[x].append(y)
            adj[y].append(x)
            p += 3
        else:
            x = int(d[p + 1])
            v = 0 if dead[x] else best(x)
            w.append(v); adj.append([]); dead.append(False)
            p += 2
    return sum(best(i) for i in range(1, len(w)) if not dead[i])
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
