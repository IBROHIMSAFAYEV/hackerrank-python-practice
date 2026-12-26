# HackerRank: Down to Zero II
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')

def main():
    qs = list(map(int, sys.stdin.read().split()))[1:]
    N = max(qs)
    f = list(range(N + 1))
    for i in range(1, N + 1):
        t = f[i - 1] + 1
        if t < f[i]:
            f[i] = t
        t = f[i] + 1
        # i is the larger factor: j ranges over 2..i
        for k in range(2 * i, min(N, i * i) + 1, i):
            if f[k] > t:
                f[k] = t
    print(*[f[x] for x in qs], sep=chr(10), file=F)
    F.flush()

main()
