# HackerRank: Choosing White Balls

from array import array
n, k = map(int, input().split())
s = input().strip()
end = n - k
memo = array('d', [-1.0]) * (1 << min(n + 1, 24))
big = {}

def go(m, l):
    # best expected number of white balls from row m of l balls
    if l == end:
        return 0.0
    key = m | 1 << l
    if key < len(memo):
        if memo[key] >= 0:
            return memo[key]
    elif key in big:
        return big[key]
    g = [0.0] * l
    p = -1
    val = 0.0
    for i in range(l):
        b = m >> i & 1
        if b != p:  # removing any ball of one run gives the same row
            val = go((m >> (i + 1) << i) | (m & ((1 << i) - 1)), l - 1) + b
            p = b
        g[i] = val
    r = 0.0
    for i in range(l):
        x = g[i]
        y = g[l - 1 - i]
        r += x if x > y else y
    r /= l
    if key < len(memo):
        memo[key] = r
    else:
        big[key] = r
    return r

print('%.10f' % go(int(s.replace('W', '1').replace('B', '0'), 2), n))
