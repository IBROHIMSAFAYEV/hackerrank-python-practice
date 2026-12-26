# HackerRank: Waiter
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
n, q = data[:2]
A = data[2:2 + n]
primes = []
x = 2
while len(primes) < q:
    if all(x % p for p in primes if p * p <= x):
        primes.append(x)
    x += 1
res = []
for p in primes:
    A.reverse()
    B = [y for y in A if y % p == 0]
    A = [y for y in A if y % p]
    res.extend(reversed(B))
res.extend(reversed(A))
print(*res, sep=chr(10), file=F)
F.flush()
