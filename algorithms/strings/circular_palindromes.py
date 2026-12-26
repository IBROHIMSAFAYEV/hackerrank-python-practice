# HackerRank: Circular Palindromes

import os, sys
from array import array
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    data = sys.stdin.read().split()
    s = data[1]
    n = len(s)
    t = s + s
    m = 2 * n
    ans = [1] * n
    lg = array('b', [0]) * (m + 2)
    for i in range(2, m + 2):
        lg[i] = lg[i >> 1] + 1
    for par in (1, 0):
        d = array('i', [0]) * m
        l = 0
        r = -1
        for i in range(m):
            if par:
                k = 1 if i > r else min(d[l + r - i], r - i + 1)
                while i - k >= 0 and i + k < m and t[i - k] == t[i + k]:
                    k += 1
                e = i - k + 1
            else:
                k = 0 if i > r else min(d[l + r - i + 1], r - i + 1)
                while i - k - 1 >= 0 and i + k < m and t[i - k - 1] == t[i + k]:
                    k += 1
                e = i - k
            d[i] = k
            if i + k - 1 > r:
                l = e
                r = i + k - 1
        sp = [d]
        j = 1
        while 2 * j <= n:
            q = sp[-1]
            w = array('i', [0]) * m
            for i in range(m - 2 * j + 1):
                x = q[i]
                y = q[i + j]
                w[i] = x if x > y else y
            sp.append(w)
            j *= 2
        # radius h: odd  -> length 2h-1, centre in [k+h-1, k+n-h]
        #           even -> length 2h,   centre in [k+h, k+n-h]
        h = 0
        for k in range(n):
            if k == 0:
                # initial: largest feasible h, found by binary search
                lo = par
                hi = (n + par) // 2
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    a = k + mid - par
                    b = k + n - mid
                    g = lg[b - a + 1]
                    q = sp[g]
                    if max(q[a], q[b - (1 << g) + 1]) >= mid:
                        lo = mid
                    else:
                        hi = mid - 1
                h = lo
            else:
                h += 1
                while h > par:
                    a = k + h - par
                    b = k + n - h
                    if a <= b:
                        g = lg[b - a + 1]
                        q = sp[g]
                        if q[a] >= h or q[b - (1 << g) + 1] >= h:
                            break
                    h -= 1
                if h < par:
                    h = par
            L = 2 * h - par
            if L > ans[k]:
                ans[k] = L
        sp = None
    emit('\n'.join(map(str, ans)))
main()
