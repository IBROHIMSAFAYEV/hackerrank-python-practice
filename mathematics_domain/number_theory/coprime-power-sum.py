# HackerRank: Coprime Power Sum
# https://www.hackerrank.com/challenges/coprime-power-sum/problem

import sys
def main():
    M = 10 ** 9 + 7
    data = list(map(int, sys.stdin.read().split()))
    pos = 1
    for _ in range(data[0]):
        n, k, m = data[pos:pos + 3]
        s = sorted(x for x in data[pos + 3:pos + 3 + n] if x <= m)
        pos += 3 + n
        if s and s[0] == 1:
            print(0)
            continue
        # coefficients of the power sum polynomial through points 0..k+1
        ys = [0]
        for i in range(1, k + 2):
            ys.append((ys[-1] + i ** k) % M)
        co = [0] * (k + 2)
        for i in range(k + 2):
            num = [1]
            den = 1
            for j in range(k + 2):
                if j != i:
                    den = den * (i - j) % M
                    new = [0] * (len(num) + 1)
                    for t, c in enumerate(num):
                        new[t + 1] = (new[t + 1] + c) % M
                        new[t] = (new[t] - c * j) % M
                    num = new
            w = ys[i] * pow(den, M - 2, M) % M
            for t, c in enumerate(num):
                co[t] = (co[t] + c * w) % M
        co.reverse()
        LIM = min(m, 1000000)
        pre = [0] * (LIM + 1)
        for i in range(1, LIM + 1):
            pre[i] = (pre[i - 1] + pow(i, k, M)) % M
        pk = [pow(x % M, k, M) for x in s]
        L = len(s)
        def rec(st, x, coef):
            if x <= LIM:
                r = pre[x]
            else:
                y = x % M
                r = 0
                for c in co:
                    r = (r * y + c) % M
            tot = coef * r % M
            for i in range(st, L):
                if s[i] > x:
                    break
                tot += rec(i + 1, x // s[i], (M - coef) * pk[i] % M)
            return tot % M
        print(rec(0, m, 1))
main()
