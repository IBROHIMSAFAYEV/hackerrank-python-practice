# HackerRank: Ones and Twos

import sys, os
from itertools import accumulate
from bisect import bisect_right
def main():
    M = 10 ** 9 + 7
    d = list(map(int, sys.stdin.buffer.read().split()))
    T = d[0]
    mb = max(d[2:2 * T + 1:2])
    HUGE = 1 << 40
    acc = {}
    # Reachable values are x + i, 0 <= i <= A, where x is even and the bit positions of x sum to <= B.
    # D[x] = partitions of x into distinct parts all > j
    D = [1] + [0] * mb
    for j in range(mb, 0, -1):
        # gap(j,b) = 2^j - (largest value below 2^j with cost <= b), b = j..mb
        full = j * (j - 1) // 2
        cs = None
        b = j
        while b <= mb:
            if b >= full:
                g = 2
                e = mb + 1
            else:
                rem = b
                t = j - 1
                while t and rem >= t:
                    rem -= t
                    t -= 1
                s = t + 1
                if s > 31:
                    e = min(mb + 1, sum(range(31, j)))
                    g = HUGE
                else:
                    g = (1 << s) - ((1 << rem) if rem else 0)
                    e = b + 1
            r = acc.get(g)
            if r is None:
                r = acc[g] = [0] * (mb + 1)
            if e == b + 1:
                r[b:] = [p + q for p, q in zip(r[b:], D)]
            else:
                if cs is None:
                    cs = [0] + list(accumulate(D))
                w = e - b
                for x in range(b, mb + 1):
                    y = x - b + 1
                    r[x] += cs[y] - (cs[y - w] if y > w else 0)
            b = e
        D = D[:j] + [(p + q) % M for p, q in zip(D[j:], D)]
    gs = sorted(acc)
    P1 = [[0] * (mb + 1)]
    P2 = [[0] * (mb + 1)]
    for g in gs:
        r = acc[g]
        P1.append([(p + q * g) % M for p, q in zip(P1[-1], r)])
        P2.append([(p + q) % M for p, q in zip(P2[-1], r)])
    out = []
    for t in range(T):
        A = d[1 + 2 * t]
        B = d[2 + 2 * t]
        i = bisect_right(gs, A + 1)
        out.append((P1[i][B] + (A + 1) * (P2[-1][B] - P2[i][B]) + A) % M)
    return '\n'.join(map(str, out))
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
