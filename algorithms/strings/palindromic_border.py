# HackerRank: Palindromic Border

import os, sys
from array import array
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    s = [ord(c) - 97 for c in sys.stdin.readline().strip()]
    n = len(s)
    # palindromic tree; node 0: length -1, node 1: length 0
    nxt = array('i', [0]) * (26 * (n + 3))
    ln = [0] * (n + 3)
    link = [0] * (n + 3)
    cnt = [0] * (n + 3)
    ln[0] = -1
    size = 2
    last = 1
    for i in range(n):
        c = s[i]
        while i - ln[last] - 1 < 0 or s[i - ln[last] - 1] != c:
            last = link[last]
        if not nxt[last * 26 + c]:
            v = size
            size += 1
            ln[v] = ln[last] + 2
            if ln[v] == 1:
                link[v] = 1
            else:
                p = link[last]
                while s[i - ln[p] - 1] != c:
                    p = link[p]
                link[v] = nxt[p * 26 + c]
            nxt[last * 26 + c] = v
        last = nxt[last * 26 + c]
        cnt[last] += 1
    ans = 0
    for v in range(size - 1, 1, -1):
        cnt[link[v]] += cnt[v]
        ans += cnt[v] * (cnt[v] - 1) // 2
    emit(str(ans % (10 ** 9 + 7)))
main()
