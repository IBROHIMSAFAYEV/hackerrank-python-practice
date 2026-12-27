# HackerRank: Coprime Conundrum
# https://www.hackerrank.com/challenges/arthur-and-coprimes/problem

def main():
    n = int(input())
    R = int(n**.5) + 1
    while R * R > n:
        R -= 1
    mu = [1] * (R + 1)
    c = bytearray(R + 1)
    for p in range(2, R + 1):
        if not c[p]:
            for k in range(p, R + 1, p):
                c[k] = 1
                mu[k] = -mu[k]
            for k in range(p * p, R + 1, p * p):
                mu[k] = 0
    t = 0
    for d in range(1, R + 1):
        if mu[d]:
            for p in range(max(d, 2), R + 1, d):
                t += mu[d] * (n // p // d - p // d)
    print(t)
main()
