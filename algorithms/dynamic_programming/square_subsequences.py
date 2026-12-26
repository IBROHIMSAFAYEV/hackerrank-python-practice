# HackerRank: Square Subsequences

from itertools import accumulate
def main():
    M = 10**9 + 7
    for _ in range(int(input())):
        s = input().strip()
        n, r = len(s), 0
        pos = {}
        for k, ch in enumerate(s):
            if ch in pos:
                g = [0] * k
                for i in pos[ch]: g[i] = 1
                for c in s[k + 1:]:
                    if c in pos:
                        p = list(accumulate(g, initial=0))
                        for i in pos[c]: g[i] = (g[i] + p[i]) % M
                r += sum(g)
            pos.setdefault(ch, []).append(k)
        print(r % M)
main()
