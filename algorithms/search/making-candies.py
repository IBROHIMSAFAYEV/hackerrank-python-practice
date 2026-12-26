# HackerRank: Making Candies

m, w, p, n = map(int, input().split())

def ceil_div(a, b):
    return max(0, -(-a // b))

days = candies = 0
best = ceil_div(n, m * w)
while days < best:
    if candies < p:
        need = ceil_div(p - candies, m * w)
        days += need
        candies += need * m * w
    buy, candies = divmod(candies, p)
    if m > w:
        m, w = w, m
    up = min(w - m, buy)
    m += up
    buy -= up
    m += buy // 2
    w += buy - buy // 2
    days += 1
    candies += m * w
    best = min(best, days + ceil_div(n - candies, m * w))
print(best)
