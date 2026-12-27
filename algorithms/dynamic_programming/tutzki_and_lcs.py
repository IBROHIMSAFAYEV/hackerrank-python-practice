# HackerRank: LCS Returns

from itertools import accumulate, compress
from operator import add

def rows(a, b):
    # bit-parallel LCS: bit j of rows[i] is set when lcs(a[:i], b[:j+1]) > lcs(a[:i], b[:j])
    m = len(b)
    full = (1 << m) - 1
    pos = {}
    for j, ch in enumerate(b):
        pos[ch] = pos.get(ch, 0) | 1 << j
    v = full
    res = [0]
    for ch in a:
        u = v & pos.get(ch, 0)
        v = ((v + u) | (v - u)) & full
        res.append(~v & full)
    return res

a = input().strip()
b = input().strip()
n = len(a)
m = len(b)
A = rows(a, b)
B = rows(a[::-1], b[::-1])
L = bin(A[n]).count('1')
hi = 1 << m
target = L + 48 * (m - 1)  # the digits are summed as character codes
br = b[::-1]
r = 0
for i in range(n + 1):
    d = bin(A[i] | hi)[:2:-1].encode()
    e = bin(B[n - i] | hi)[:2:-1].encode()
    P = list(accumulate(d[:m - 1], initial=0))
    S = list(accumulate(e[:m - 1], initial=0))
    S.reverse()
    r += len(set(compress(b, map(target.__eq__, map(add, P, S)))))
print(r)
