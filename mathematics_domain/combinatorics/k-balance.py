# HackerRank: k-balance number
# https://www.hackerrank.com/challenges/k-balance/problem

M = 10**9 + 7
L, R, K = map(int, input().split())

def f(X):
    # sum of balanced integers in [1, X]
    if X <= 0:
        return 0
    s = str(X)
    res = 0
    for ln in range(1, len(s) + 1):
        lim = s if ln == len(s) else '9' * ln
        h = max(0, min(K, ln - K))
        st = {(0, True): (1, 0)}
        for i in range(ln):
            w = (1 if i < h else 0) - (1 if i >= ln - h else 0)
            nd = {}
            top = int(lim[i])
            for (df, tg), (c, v) in st.items():
                for x in range(1 if i == 0 else 0, (top if tg else 9) + 1):
                    k = (df + w*x, tg and x == top)
                    c0, v0 = nd.get(k, (0, 0))
                    nd[k] = (c0 + c, v0 + v*10 + c*x)
            st = nd
        for (df, tg), (c, v) in st.items():
            if df == 0:
                res += v
    return res

print((f(R) - f(L - 1)) % M)
