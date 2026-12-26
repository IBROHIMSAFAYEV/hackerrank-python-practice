# HackerRank: Turn Off the Lights

n, k = map(int, input().split())
c = list(map(int, input().split()))
w = 2 * k + 1
# valid press sets repeat with period 2k + 1 and must reach both ends
best = None
for s in range(min(k + 1, n)):
    last = s + (n - 1 - s) // w * w
    if last + k >= n - 1:
        t = sum(c[s::w])
        if best is None or t < best:
            best = t
print(best)
