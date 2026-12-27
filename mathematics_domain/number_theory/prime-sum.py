# HackerRank: Prime Sum
# https://www.hackerrank.com/challenges/prime-sum/problem

def prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True
for _ in range(int(input())):
    n, k = map(int, input().split())
    if n < 2 * k:
        r = False
    elif k == 1:
        r = prime(n)
    elif k == 2:
        r = n % 2 == 0 or prime(n - 2)
    else:
        r = True
    print("Yes" if r else "No")
