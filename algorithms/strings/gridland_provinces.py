# HackerRank: Gridland Provinces
import os, sys, random
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
P = (1 << 61) - 1
def main():
    data = sys.stdin.read().split()
    B = random.randrange(10 ** 9, P)
    pw = [1] * 1300
    for i in range(1, 1300):
        pw[i] = pw[i - 1] * B % P
    out = []
    for t in range(int(data[0])):
        rows = [data[2 + 3 * t], data[3 + 3 * t]]
        n = len(rows[0])
        seen = set()
        # hash of a tour = sum of char at position k times B^k
        for flip in range(2):
            if flip:
                rows = [x[::-1] for x in rows]
            v = [[ord(ch) for ch in x] for x in rows]
            # left[r][i]: from (r,i) to column 0 and back on the other row
            left = [[0] * n, [0] * n]
            # right[r][j]: from (r,j) to the last column and back, at positions 2j..2n-1
            right = [[0] * (n + 1), [0] * (n + 1)]
            for r in range(2):
                x = v[r]
                y = v[1 - r]
                h = 0
                for i in range(n):
                    h = (x[i] + h * B + y[i] * pw[2 * i + 1]) % P
                    left[r][i] = h
                h = 0
                for j in range(n - 1, -1, -1):
                    h = (h * B + x[j] + y[j] * pw[2 * (n - j) - 1]) % P
                    right[r][j] = h
            for k in range(2):
                # zigzag visiting row (c+k)&1 first in column c
                S = [0] * (n + 1)
                for c in range(n):
                    q = (c + k) & 1
                    S[c + 1] = (S[c] + v[q][c] * pw[2 * c] + v[1 - q][c] * pw[2 * c + 1]) % P
                V = [(S[j] + right[(j + k) & 1][j] * pw[2 * j]) % P for j in range(n + 1)]
                for i in range(n):
                    r = 1 - ((i + 1 + k) & 1)
                    u = left[r][i] - S[i + 1]
                    seen.update([(u + z) % P for z in V[i + 1:]])
        out.append(str(len(seen)))
    emit('\n'.join(out))
main()
