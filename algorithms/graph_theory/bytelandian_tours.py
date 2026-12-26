# HackerRank: ByteLandian Tours

import sys

MOD = 10 ** 9 + 7


def main():
    data = list(map(int, sys.stdin.read().split()))
    fact = [1] * 10001
    for i in range(1, 10001):
        fact[i] = fact[i - 1] * i % MOD
    p = 1
    for _ in range(data[0]):
        n = data[p]
        p += 1
        adj = [[] for _ in range(n)]
        for _ in range(n - 1):
            a, b = data[p], data[p + 1]
            p += 2
            adj[a].append(b)
            adj[b].append(a)
        inner = [v for v in range(n) if len(adj[v]) > 1]
        if n <= 2:
            print(1)
        elif len(inner) == 1:
            print(fact[n - 1])
        else:
            # a tour exists only when the tree is a caterpillar
            ans = 2
            for v in inner:
                k = sum(len(adj[w]) > 1 for w in adj[v])
                if k > 2:
                    ans = 0
                    break
                ans = ans * fact[len(adj[v]) - k] % MOD
            print(ans)


main()
