# HackerRank: Help Mike
# https://www.hackerrank.com/challenges/help-mike/problem

for _ in range(int(input())):
    n, k = map(int, input().split())
    q, r = divmod(n, k)
    s = q * (q - 1) // 2
    for i in range(1, (k - 1) // 2 + 1):
        s += (q + (i <= r)) * (q + (k - i <= r))
    if k % 2 == 0:
        c = q + (k // 2 <= r)
        s += c * (c - 1) // 2
    print(s)
