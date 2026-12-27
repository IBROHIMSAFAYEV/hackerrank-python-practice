# HackerRank: The Blacklist

import sys

def main():
    data = list(map(int, sys.stdin.read().split()))
    n, k = data[0], data[1]
    a = [data[2 + i * n:2 + i * n + n] for i in range(k)]
    INF = 10 ** 9
    size = 1 << k
    dp = [[INF] * k for _ in range(size)]
    for i in range(k):
        dp[1 << i][i] = a[i][0]
    for j in range(1, n):
        nd = [[INF] * k for _ in range(size)]
        for mask in range(1, size):
            row = dp[mask]
            m = min(row)
            if m >= INF:
                continue
            tgt = nd[mask]
            for i in range(k):
                c = a[i][j]
                if mask >> i & 1:
                    if row[i] + c < tgt[i]:
                        tgt[i] = row[i] + c
                else:
                    t = nd[mask | 1 << i]
                    if m + c < t[i]:
                        t[i] = m + c
        dp = nd
    print(min(map(min, dp)))

main()
