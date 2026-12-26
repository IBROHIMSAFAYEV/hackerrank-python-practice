# HackerRank: Breaking the Records

input()
A = list(map(int,input().split()))
lo = hi = A[0]
p = q = 0
for x in A:
    if x > hi:
        hi = x
        p += 1
    if x < lo:
        lo = x
        q += 1
print(p, q)
