# HackerRank: Queries with Fixed Length
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
n, q = data[:2]
a = data[2:2 + n]
INF = float('inf')
# ans[k]: smallest element that is the maximum of some segment of length >= k
ans = [INF] * (n + 2)
st = [-1]
for i in range(n + 1):
    x = a[i] if i < n else INF
    while len(st) > 1 and a[st[-1]] <= x:
        v = a[st.pop()]
        span = i - st[-1] - 1
        if v < ans[span]:
            ans[span] = v
    st.append(i)
for k in range(n - 1, 0, -1):
    ans[k] = min(ans[k], ans[k + 1])
print(*[ans[d] for d in data[2 + n:2 + n + q]], sep=chr(10), file=F)
F.flush()
