# HackerRank: Maximum Subarray Sum

def solve(a, m):
    pre = []
    s = 0
    for v in a:
        s = (s + v) % m
        pre.append(s)
    best = max(pre)
    order = sorted(range(len(pre)), key=lambda i: (pre[i], i))
    gap = m
    for lo, hi in zip(order, order[1:]):
        if hi < lo and pre[hi] > pre[lo]:
            gap = min(gap, pre[hi] - pre[lo])
    return max(best, m - gap)

for _ in range(int(input())):
    n, m = map(int, input().split())
    print(solve(list(map(int, input().split())), m))
