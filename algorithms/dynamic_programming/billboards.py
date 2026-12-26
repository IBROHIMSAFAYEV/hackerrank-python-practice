# HackerRank: Billboards

import sys
from collections import deque
def main():
    d = list(map(int, sys.stdin.read().split()))
    n, k, r = d[0], d[1], d[2:]
    dp = [0]
    q = deque([0])
    for i in range(1, n + 2):
        v = dp[q[0]] + (r[i - 1] if i <= n else 0)
        while q and dp[q[-1]] >= v: q.pop()
        q.append(i)
        dp.append(v)
        while q[0] < i - k: q.popleft()
    print(sum(r[:n]) - dp[n + 1])
main()
