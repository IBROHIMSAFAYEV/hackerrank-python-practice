# HackerRank: The Captcha Cracker
# https://www.hackerrank.com/challenges/the-captcha-cracker/problem

import sys
T = {w[0]: int(w[1:], 16) for w in """0183c66c3c3c3c3663c18 11838781818181818187e 23c66c303060c183060ff 37cc603061c060303c67c 460e1e3666c6ff060606 5fec0c0dce60303c3663c 63c66c2c0dce6c3c3663c 7ff0303060c183060c0c0 83c66c3663c66c3c3663c 93c66c3c3673b0343663c A183c66c3c3c3ffc3c3c3 Bfcc6c3c6fcc6c3c3c6fc C3e63c1c0c0c0c0c1633e Dfcc6c3c3c3c3c3c3c6fc Efec0c0c0fcc0c0c0c0fe Fffc0c0c0fcc0c0c0c0c0 G3e63c0c0c0c7c3c3633e Hc3c3c3c3ffc3c3c3c3c3 I7e18181818181818187e J1e060606060606466c38 Kc3c6ccd8f0f0d8ccc6c3 Lc0c0c0c0c0c0c0c0c0fe Mc3e7ffdbdbdbc3c3c3c3 Nc3e3f3f3dbdbcfc7c7c3 O3c66c3c3c3c3c3c3663c Pfec3c3c3fec0c0c0c0c0 Q3c66c3c3c3c3dbcf663d Rfec3c3c3fef8ccc6c3c3 S7ec3c0c07e030303c37e Tff181818181818181818 Uc3c3c3c3c3c3c3c3663c Vc3c3c36666663c3c1818 Wc3c3c3c3dbdbdbffe7c3 Xc3c3663c18183c66c3c3 Yc3c3663c181818181818 Zfe06060c183060c0c0fe""".split()}
def main():
    lines = [l.split() for l in sys.stdin.read().split("\n")[1:] if l.strip()]
    g = [[1 if sum(map(int, p.split(","))) < 288 else 0 for p in l] for l in lines]
    ans = ""
    for k in range(5):
        v = 0
        for r in range(11, 21):
            for c in range(8):
                v = v * 2 + g[r][5 + 9 * k + c]
        ans += min(T, key=lambda ch: bin(T[ch] ^ v).count("1"))
    print(ans)
main()
