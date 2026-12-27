# HackerRank: Vim War

import sys
from operator import add

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    rows = data[2:2 + n]
    req = data[2 + n]
    MOD = 10 ** 9 + 7
    r = int(req, 2)
    pos = [i for i in range(m) if req[i] == '1']
    k = len(pos)
    size = 1 << k
    f = [0] * size
    memo = {}
    for s in rows:
        if s in memo:
            q = memo[s]
        else:
            q = -1
            if int(s, 2) | r == r:
                q = int('0' + ''.join([s[i] for i in pos]), 2)
            memo[s] = q
        if q >= 0:
            f[q] += 1
    sign = [1]
    for j in range(k):
        h = 1 << j
        if h <= size // (2 * h):
            for o in range(h):
                f[o + h::2 * h] = list(map(add, f[o::2 * h], f[o + h::2 * h]))
        else:
            for i in range(0, size, 2 * h):
                f[i + h:i + 2 * h] = list(map(add, f[i:i + h], f[i + h:i + 2 * h]))
        sign += [-v for v in sign]
    p = [1] * (n + 1)
    for i in range(n):
        p[i + 1] = p[i] * 2 % MOD
    t = sum([s * p[v] for s, v in zip(sign, f)])
    if k & 1:
        t = -t
    if r == 0:
        t -= 1
    print(t % MOD)

main()
