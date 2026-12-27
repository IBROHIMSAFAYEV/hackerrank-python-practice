# HackerRank: Farmer
# https://www.hackerrank.com/challenges/demidenko-farmer/problem

import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    s = "".join(data[2:])
    W = m + 2
    cnt = [0] * ((n + 2) * W)
    h = [0] * (m + 1)
    for i in range(n):
        o = i * m
        for j in range(m):
            if s[o+j] == '1':
                h[j] += 1
            else:
                h[j] = 0
        sh = [0]
        sp = [0]
        for j in range(m + 1):
            x = h[j]
            st = j
            while sh[-1] > x:
                y = sh.pop()
                st = sp.pop()
                p = sh[-1]
                if x > p:
                    p = x
                w = j - st
                cnt[y*W + w] += 1
                cnt[p*W + w] -= 1
            if x > sh[-1]:
                sh.append(x)
                sp.append(st)
    for i in range(n - 1, 0, -1):
        for j in range(i*W, i*W + W):
            cnt[j] += cnt[j+W]
    out = []
    for i in range(1, n + 1):
        a = b = 0
        r = [0] * m
        for j in range(m, 0, -1):
            a += cnt[i*W + j]
            b += a
            r[j-1] = b
        out.append(" ".join(map(str, r)))
    print("\n".join(out))

main()
