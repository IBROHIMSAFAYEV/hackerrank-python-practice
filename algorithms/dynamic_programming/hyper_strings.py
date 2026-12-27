# HackerRank: Hyper Strings

import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    H = set(data[2:2 + n])
    MOD = 10 ** 9 + 7
    ways = {}
    for mask in range(1, 1024):
        s = ''.join(['abcdefghij'[i] for i in range(10) if mask >> i & 1])
        ok = [True] + [False] * len(s)
        for e in range(1, len(s) + 1):
            for b in range(e):
                if ok[b] and s[b:e] in H:
                    ok[e] = True
                    break
        if ok[-1]:
            key = (ord(s[0]) - 97, ord(s[-1]) - 97, len(s))
            ways[key] = ways.get(key, 0) + 1
    cnt = [[0] * 10 for _ in range(m + 1)]
    tot = 1
    for L in range(1, m + 1):
        for (f, e, ln), c in ways.items():
            if ln < L:
                cnt[L][e] += c * sum(cnt[L - ln][f:])
            elif ln == L:
                cnt[L][e] += c
        cnt[L] = [v % MOD for v in cnt[L]]
        tot += sum(cnt[L])
    print(tot % MOD)

main()
