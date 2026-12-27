# HackerRank: Divisible Numbers

def solve(n):
    full = (1 << n) - 1
    cap = 16
    while True:
        cur = {(1, 0): 1}
        p = 1 % n
        for i in range(1, cap + 1):
            nxt = {}
            for (P, X), bits in cur.items():
                for d in range(1, 10):
                    P2 = P * d
                    X2 = X + d - 1
                    if P2 - X2 > cap:
                        break
                    s = d * p % n
                    b = ((bits << s) | (bits >> (n - s))) & full if s else bits
                    k = (P2, X2)
                    if k in nxt:
                        nxt[k] |= b
                    else:
                        nxt[k] = b
            for (P, X), bits in nxt.items():
                if bits & 1 and P - X <= i:
                    return i
            cur = nxt
            p = p * 10 % n
        cap *= 2

print(solve(int(input())))
