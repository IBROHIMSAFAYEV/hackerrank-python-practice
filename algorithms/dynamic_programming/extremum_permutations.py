# HackerRank: Extremum Permutations

from itertools import accumulate
def main():
    M = 10**9 + 7
    n, k, l = map(int, input().split())
    a = set(map(int, input().split()))
    b = set(map(int, input().split()))
    up = [0] * (n + 1)
    for s, g in ((a, 1), (b, -1)):
        for p in s:
            for e, w in ((p - 1, -g), (p, g)):
                if up[e] == -w:
                    print(0)
                    return
                up[e] = w
    dp = [1]
    for i in range(1, n):
        if up[i] == 0: dp = [sum(dp) % M] * (i + 1)
        else:
            if up[i] < 0: dp.reverse()
            dp = [v % M for v in accumulate(dp, initial=0)]
            if up[i] < 0: dp.reverse()
    print(sum(dp) % M)
main()
