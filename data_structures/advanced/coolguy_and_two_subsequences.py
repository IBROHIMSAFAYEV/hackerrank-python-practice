# HackerRank: Coolguy and Two Subsequences

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    a = data[1:n + 1]
    ln = [0] * (n + 2)       # component length stored at both ends
    S1 = S2 = same = 0
    prev = 0
    ans = 0
    for i in sorted(range(n), key=lambda k: -a[k]):
        i += 1
        x = ln[i - 1]
        y = ln[i + 1]
        z = x + y + 1
        for s, sg in ((x, -1), (y, -1), (z, 1)):
            if s:
                t = s * (s + 1) // 2
                S1 += sg * t
                S2 += sg * t * t
                same += sg * ((s + 2) * (s + 1) * s * (s - 1) // 24)
        ln[i - x] = ln[i + y] = z
        if x and y:
            pass
        F = same + (S1 * S1 - S2) // 2
        ans += a[i - 1] * (F - prev)
        prev = F
    emit(str(ans % (10 ** 9 + 7)))
main()
