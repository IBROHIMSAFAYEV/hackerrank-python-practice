# HackerRank: Repetitive K-Sums

import sys
from collections import defaultdict

def main():
    data = sys.stdin.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        n = int(data[p]); k = int(data[p + 1]); p += 2
        size = 1
        for i in range(1, n):
            size = size * (k + i) // i
        s = sorted(map(int, data[p:p + size]))
        p += size
        base = s[0] // k
        res = [base]
        low = base * k
        gone = defaultdict(int)
        T = [(0, 0)]
        q = 1
        while len(res) < n:
            v = s[q] - low
            q += 1
            if gone[v] > 0:
                gone[v] -= 1
                continue
            res.append(base + v)
            if len(res) == n:
                break
            new = []
            for t, c in T:
                for c2 in range(c + 1, k + 1):
                    t += v
                    gone[t] += 1
                    if c2 < k:
                        new.append((t, c2))
            gone[v] -= 1
            T += new
        out.append(' '.join(map(str, res)))
    print('\n'.join(out))

main()
