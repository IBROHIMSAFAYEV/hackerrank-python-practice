# HackerRank: Super Kth LIS

import sys, os
from bisect import bisect_left
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, K = d[0], d[1]
    a = d[2:2 + n]
    CAP = 2 * 10 ** 18
    ln = [0] * n
    tails = []
    layers = []  # layers[t]: indices whose LIS starting there has length t+1 (decreasing index)
    for i in range(n - 1, -1, -1):
        x = -a[i]
        p = bisect_left(tails, x)
        if p == len(tails):
            tails.append(x)
            layers.append([i])
        else:
            tails[p] = x
            layers[p].append(i)
        ln[i] = p
    cnt = [1] * n
    for L in layers:
        L.reverse()  # increasing index, values non-increasing
    for t in range(1, len(layers)):
        low = layers[t - 1]
        m = len(low)
        pre = [0] * (m + 1)
        for q in range(m):
            pre[q + 1] = pre[q] + cnt[low[q]]
        s = e = 0
        for i in layers[t]:
            while s < m and low[s] < i:
                s += 1
            x = a[i]
            while e < m and a[low[e]] > x:
                e += 1
            c = pre[e] - pre[s]
            cnt[i] = c if c < CAP else CAP
    res = []
    prev = [(-1, 1)]
    pv = 0
    for t in range(len(layers) - 1, -1, -1):
        L = layers[t]
        ways = []
        q = 0
        w = 0
        for i in L:
            while q < len(prev) and prev[q][0] < i:
                w += prev[q][1]
                q += 1
            ways.append(w if w < CAP else CAP)
        # smallest value first: values non-increasing by index, so scan from the end
        p = len(L) - 1
        found = False
        while p >= 0:
            v = a[L[p]]
            s = p
            tot = 0
            while s >= 0 and a[L[s]] == v:
                tot += ways[s] * cnt[L[s]]
                s -= 1
            if v > pv:
                if K <= tot:
                    found = True
                    prev = [(L[z], ways[z]) for z in range(s + 1, p + 1) if ways[z]]
                    pv = v
                    res.append(v)
                    break
                K -= tot
            p = s
        if not found:
            return '-1'
    return ' '.join(map(str, res))
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
