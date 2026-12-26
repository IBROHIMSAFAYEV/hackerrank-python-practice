# HackerRank: Fraudulent Activity Notifications

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, d = data[0], data[1]
    e = data[2:2 + n]
    tree = [0] * 257

    def add(v, x):
        i = v + 1
        while i <= 256:
            tree[i] += x
            i += i & -i

    def kth(k):
        pos = 0
        for step in (128, 64, 32, 16, 8, 4, 2, 1):
            t = tree[pos + step]
            if t < k:
                pos += step
                k -= t
        return pos

    for v in e[:d]:
        add(v, 1)
    k1, k2 = (d + 1) // 2, d // 2 + 1
    alerts = 0
    for i in range(d, n):
        m = kth(k1)
        twice = 2 * m if k1 == k2 else m + kth(k2)
        if e[i] >= twice:
            alerts += 1
        if e[i] != e[i - d]:
            add(e[i], 1)
            add(e[i - d], -1)
    print(alerts)

main()
