# HackerRank: Lena Sort
import sys

def solve(n, c):
    mx = n * (n - 1) // 2
    if c > mx:
        return '-1'
    cnt = [1] * n
    need = mx - c
    deep = n - 1
    s = 1
    while need > 0:
        while s < deep and cnt[s] == 2 * cnt[s - 1]:
            s += 1
        if s >= deep:
            return '-1'
        t = max(s, deep - need)
        cnt[deep] -= 1
        cnt[t] += 1
        need -= deep - t
        if cnt[deep] == 0:
            deep -= 1
    size = [1] * (n + 1)
    starts = [0]
    for d in range(deep + 1):
        starts.append(starts[-1] + cnt[d])
    for d in range(deep, 0, -1):
        a = starts[d]
        p = starts[d - 1]
        for i in range(cnt[d]):
            size[p + (i >> 1)] += size[a + i]
    lo = [1] * n
    pos = [0] * n
    res = [0] * n
    for d in range(deep + 1):
        a = starts[d]
        b = starts[d + 1]
        k = cnt[d + 1] if d < deep else 0
        for i in range(cnt[d]):
            u = a + i
            l = 2 * i
            ls = 0
            if l < k:
                ls = size[b + l]
                lo[b + l] = lo[u]
                pos[b + l] = pos[u] + 1
                if l + 1 < k:
                    lo[b + l + 1] = lo[u] + ls + 1
                    pos[b + l + 1] = pos[u] + 1 + ls
            res[pos[u]] = lo[u] + ls
    return ' '.join(map(str, res))

data = sys.stdin.read().split()
out = []
for i in range(int(data[0])):
    out.append(solve(int(data[1 + 2 * i]), int(data[2 + 2 * i])))
print('\n'.join(out))
