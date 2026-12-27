# HackerRank: Degree of an algebraic number
# https://www.hackerrank.com/challenges/degree-of-an-algebraic-number/problem

import sys
def main():
    d = list(map(int, sys.stdin.read().split()))
    pr = [p for p in range(2, 3170) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    pos = 1
    out = []
    memo = {}
    for _ in range(d[0]):
        n = d[pos]
        idx = {}
        basis = {}
        rank = 0
        for a in d[pos + 1:pos + 1 + n]:
            if a in memo:
                ps = memo[a]
            else:
                ps = []
                x = a
                for p in pr:
                    if p * p > x:
                        break
                    e = 0
                    while x % p == 0:
                        x //= p
                        e ^= 1
                    if e:
                        ps.append(p)
                if x > 1:
                    ps.append(x)
                memo[a] = ps
            v = 0
            for p in ps:
                if p not in idx:
                    idx[p] = len(idx)
                v ^= 1 << idx[p]
            while v:
                h = v.bit_length()
                if h in basis:
                    v ^= basis[h]
                else:
                    basis[h] = v
                    rank += 1
                    break
        pos += n + 1
        out.append(1 << rank)
    print("\n".join(map(str, out)))
main()
