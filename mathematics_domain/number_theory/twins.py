# HackerRank: Twins
# https://www.hackerrank.com/challenges/twins/problem

n, m = map(int, input().split())
R = int(m ** 0.5) + 2
b = bytearray([1]) * (R + 1)
s = bytearray([1]) * (m - n + 1)
for i in range(2, R + 1):
    if b[i]:
        b[i * i::i] = bytes(len(range(i * i, R + 1, i)))
        st = max(i * i, (n + i - 1) // i * i)
        if st <= m:
            s[st - n::i] = bytes(len(range(st - n, m - n + 1, i)))
if n == 1:
    s[0] = 0
print(sum(1 for i in range(m - n - 1) if s[i] and s[i + 2]))
