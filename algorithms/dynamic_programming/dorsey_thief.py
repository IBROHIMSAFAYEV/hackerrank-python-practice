# HackerRank: Dorsey Thief

import sys, os
from itertools import accumulate
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, X = d[0], d[1]
    by = {}
    for v, a in zip(d[2:2 + 2 * n:2], d[3:2 + 2 * n:2]):
        if a <= X:
            if a in by:
                by[a].append(v)
            else:
                by[a] = [v]
    NEG = -1 << 60
    dp = [NEG] * (X + 1)
    dp[0] = 0
    low = X + 1
    for a in sorted(by, reverse=True):
        it = by[a]
        it.sort(reverse=True)
        c = X // a
        del it[c:]
        if len(it) <= 20:
            # heavier weights came first, so every filled state is 0 or at least `low`
            for v in it:
                if v > dp[a]:
                    one = v
                else:
                    one = dp[a]
                b = a + low
                if b <= X:
                    dp[b:] = [p if p > q + v else q + v for p, q in zip(dp[b:], dp[low:])]
                dp[a] = one
                if a < low:
                    low = a
            continue
            for v in it:
                dp[a:] = [p if p > q + v else q + v for p, q in zip(dp[a:], dp)]
            continue
        low = min(low, a)
        P = [0] + list(accumulate(it))
        m = len(it)
        for r in range(a):
            f = dp[r::a]
            L = len(f)
            g = f[:]
            # g[j] = max f[i] + P[j-i], 0 <= j-i <= m; best i is monotone in j
            idx = [i for i in range(L) if f[i] >= 0]
            if not idx:
                continue
            f0 = idx[0]
            # deque-free divide and conquer over j
            st = [(f0, L - 1, f0, L - 1)]
            while st:
                lo, hi, a1, b1 = st.pop()
                mid = (lo + hi) >> 1
                s = mid - m if mid - m > a1 else a1
                e = mid if mid < b1 else b1
                best = NEG
                at = s
                for i in range(s, e + 1):
                    z = f[i] + P[mid - i]
                    if z > best:
                        best = z
                        at = i
                g[mid] = best
                if lo < mid:
                    st.append((lo, mid - 1, a1, at))
                if mid < hi:
                    st.append((mid + 1, hi, at, b1))
            dp[r::a] = g
    return dp[X] if dp[X] >= 0 else 'Got caught!'
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
