# HackerRank: Scalar Products
# https://www.hackerrank.com/challenges/scalar-products/problem

def main():
    c, m, n = map(int, input().split())
    S = set()
    a, b = 0, c % m
    # b = c*F(1)
    for s in range(1, 2 * n):
        a = (a + b) % m
        b = (a + b) % m
        if s >= 3:
            S.add(b * c % m)
    print(len(S) % m)
main()
