# HackerRank: Number Game on a Tree

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from random import getrandbits
def main():
    d = sys.stdin.buffer.read().split()
    p = 1
    out = []
    H = {}
    for _ in range(int(d[0])):
        n = int(d[p]); p += 1
        g = [[] for _ in range(n + 1)]
        for _ in range(n - 1):
            u = int(d[p]); v = int(d[p+1]); w = d[p+2]
            p += 3
            if w not in H:
                H[w] = getrandbits(61)
            h = H[w]
            g[u].append((v, h)); g[v].append((u, h))
        # the first player loses exactly when every number occurs an even number of times
        X = [-1] * (n + 1)
        X[1] = 0
        st = [1]
        cnt = {}
        while st:
            v = st.pop()
            x = X[v]
            cnt[x] = cnt.get(x, 0) + 1
            for u, h in g[v]:
                if X[u] < 0:
                    X[u] = x ^ h
                    st.append(u)
        out.append(n * (n - 1) // 2 - sum(c * (c - 1) // 2 for c in cnt.values()))
    OUT(chr(10).join(map(str, out)))
main()
