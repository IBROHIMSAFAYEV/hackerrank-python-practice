# HackerRank: Journey to Mars
# https://www.hackerrank.com/challenges/ajourney/problem

from decimal import Decimal, getcontext
getcontext().prec = 60
L = Decimal(2).log10()
for _ in range(int(input())):
    n, k = map(int, input().split())
    n -= 1
    if n <= 300:
        s = str(2**n)
        print(int(s[:k]) + int(s[-k:]))
    else:
        x = L*n
        x -= int(x)
        print(int(Decimal(10)**(x + k - 1)) + pow(2, n, 10**k))
