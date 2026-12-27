# HackerRank: Super Humble Matrix
# https://www.hackerrank.com/challenges/super-humble-matrix/problem

M = 10**9+7
n, m = sorted(map(int, input().split()))
f = r = 1
for i in range(1, n):
    f = f*i % M
    r = r*f % M
f = f*n % M
print(r*r % M*pow(f, m-n+1, M) % M)
