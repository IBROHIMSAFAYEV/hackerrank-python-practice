# HackerRank: Matrix Tree
# https://www.hackerrank.com/challenges/matrix-tree/problem

import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    w = [0] + d[1:n + 1]
    adj = [[] for _ in range(n + 1)]
    for i in range(n - 1):
        a, b = d[n + 1 + 2 * i], d[n + 2 + 2 * i]
        adj[a].append(b)
        adj[b].append(a)
    M = 10**9 + 7
    r = w[1] % M
    seen = [False] * (n + 1)
    seen[1] = True
    st = [1]
    while st:
        u = st.pop()
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                r = r * (w[v] - w[u]) % M
                st.append(v)
    print(r % M)
main()
