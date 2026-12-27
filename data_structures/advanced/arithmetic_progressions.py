# HackerRank: Arithmetic Progressions

import sys
M = 1000003
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    # discrete logarithms base a primitive root
    ph = M - 1
    f = []
    x = ph
    q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        f.append(x)
    g = 2
    while any(pow(g, ph // q, M) == 1 for q in f):
        g += 1
    lg = [0] * M
    ex = [0] * ph
    x = 1
    for i in range(ph):
        lg[x] = i
        ex[i] = x
        x = x * g % M
    fact = [1] * M
    for i in range(1, M):
        fact[i] = fact[i - 1] * i % M
    W = [0] * (n + 1)
    P = [0] * (n + 1)
    Z = [0] * (n + 1)
    for i in range(1, n + 1):
        d = lg[data[3 * i - 1]]
        p = data[3 * i]
        W[i] = W[i - 1] + d
        P[i] = P[i - 1] + p
        Z[i] = Z[i - 1] + p * d
    b0 = [0] * (n + 2)       # deltas
    b1 = [0] * (n + 2)       # delta * (start - 1)
    b2 = [0] * (n + 2)       # delta * W[start - 1]
    p = 3 * n + 1
    q = data[p]
    p += 1
    out = []
    for _ in range(q):
        if data[p]:
            i, j, v = data[p + 1:p + 4]
            p += 4
            k = i
            u = v * (i - 1)
            w = v * W[i - 1]
            while k <= n:
                b0[k] += v
                b1[k] += u
                b2[k] += w
                k += k & -k
            k = j + 1
            u = v * j
            w = v * W[j]
            while k <= n:
                b0[k] -= v
                b1[k] -= u
                b2[k] -= w
                k += k & -k
        else:
            i = data[p + 1] - 1
            j = data[p + 2]
            p += 3
            x = y = z = 0
            k = j
            while k:
                x += b0[k]
                y += b1[k]
                z += b2[k]
                k &= k - 1
            K = P[j] + x * j - y
            V = Z[j] + x * W[j] - z
            x = y = z = 0
            k = i
            while k:
                x += b0[k]
                y += b1[k]
                z += b2[k]
                k &= k - 1
            K -= P[i] + x * i - y
            V -= Z[i] + x * W[i] - z
            out.append('%d %d' % (K, fact[K] * ex[V % ph] % M if K < M else 0))
    print('\n'.join(out))
main()
