# HackerRank: Xor and Sum

a = input().strip()[::-1]
b = input().strip()[::-1]
M = 10**9 + 7
N = 314160
la = len(a)
lb = len(b)
cur = 0
p = 1
res = 0
for j in range(max(la, lb + N) + 1):
    if j < lb and b[j] == '1':
        cur += 1
    k = j - N
    if 0 <= k < lb and b[k] == '1':
        cur -= 1
    if j < la and a[j] == '1':
        res += (N - cur) * p
    else:
        res += cur * p
    res %= M
    p = p * 2 % M
print(res)
