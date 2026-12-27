# HackerRank: Bear And Dancing
# https://www.hackerrank.com/challenges/bear-and-dancing/problem

a, b, r = input().split()
n = int(a); m = int(b); r = float(r)
T = n * m
# value = A + B * V0 ; state (i boys, j girls, e distinct pairs)
A = {}
B = {}
def main():
    for i in range(n, 0, -1):
        for j in range(m, 0, -1):
            if i == n and j == m:
                continue
            s1 = (n - i) * j
            s2 = i * (m - j)
            s3 = (n - i) * (m - j)
            Aij = [0.0] * (i * j + 2)
            Bij = [0.0] * (i * j + 2)
            z = [0.0] * (T + 3)
            A1 = A.get((i + 1, j), z); B1 = B.get((i + 1, j), z)
            A2 = A.get((i, j + 1), z); B2 = B.get((i, j + 1), z)
            A3 = A.get((i + 1, j + 1), z); B3 = B.get((i + 1, j + 1), z)
            for e in range(i * j, 0, -1):
                s0 = i * j - e
                x = T - e + e * (1 - r)
                y = e * r
                if s0:
                    x += s0 * Aij[e + 1]; y += s0 * Bij[e + 1]
                if s1:
                    x += s1 * A1[e + 1]; y += s1 * B1[e + 1]
                if s2:
                    x += s2 * A2[e + 1]; y += s2 * B2[e + 1]
                if s3:
                    x += s3 * A3[e + 1]; y += s3 * B3[e + 1]
                den = T - e * (1 - r)
                Aij[e] = x / den
                Bij[e] = y / den
            A[i, j] = Aij
            B[i, j] = Bij
    if T == 1:
        print("1.0000000000")
    else:
        print("%.10f" % ((1 + A[1, 1][1]) / (1 - B[1, 1][1])))
main()
