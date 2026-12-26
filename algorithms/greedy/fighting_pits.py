# HackerRank: Fighting Pits

import os, sys
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k, q = data[:3]
    A = [[] for _ in range(k + 1)]
    R = [[] for _ in range(k + 1)]
    def add(p, s):
        v = A[p]
        r = R[p]
        r.append(r[-1] if v and v[-1] == s else len(v))
        v.append(s)
    f = sorted(zip(data[3:3 + 2 * n:2], data[4:4 + 2 * n:2]))
    for s, p in f:
        add(p, s)
    memo = {}
    out = []
    P = 3 + 2 * n
    for z in range(P, P + 3 * q, 3):
        x, y = data[z + 1], data[z + 2]
        if data[z] == 1:
            add(y, x)
            continue
        a, b, ra, rb = A[x], A[y], R[x], R[y]
        i, j = len(a), len(b)
        key = (x, y, i, j)
        w = memo.get(key)
        if w is None:
            while True:
                s = a[i - 1]
                t = b[j - 1]
                u = j - 1 - rb[j - 1]
                if u >= s:
                    e = i - 1 - ra[i - 1]
                    if e >= t:
                        m = min(u // s, e // t)
                        j -= m * s
                        i -= m * t
                j -= s
                if j <= 0:
                    w = x
                    break
                i -= b[j - 1]
                if i <= 0:
                    w = y
                    break
            memo[key] = w
        out.append(w)
    print('\n'.join(map(str, out)), file=open(os.environ['OUTPUT_PATH'], 'w'))
main()
