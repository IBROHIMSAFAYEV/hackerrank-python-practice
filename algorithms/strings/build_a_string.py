# HackerRank: Build a String

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def solve(n, A, B, s):
    nxt = [{}]
    link = [-1]
    ln = [0]
    last = 0
    dp = [0] * (n + 1)
    j = 0      # the automaton holds s[:j]; s[j:i] is the current match
    cur = 0
    for i in range(n):
        c = s[i]
        while True:
            if c in nxt[cur]:
                cur = nxt[cur][c]
                break
            if j > i:
                break
            # extend the automaton with s[j]
            ch = s[j]
            j += 1
            v = len(nxt)
            nxt.append({})
            link.append(0)
            ln.append(ln[last] + 1)
            p = last
            while p != -1 and ch not in nxt[p]:
                nxt[p][ch] = v
                p = link[p]
            if p != -1:
                q = nxt[p][ch]
                if ln[q] == ln[p] + 1:
                    link[v] = q
                else:
                    cl = len(nxt)
                    nxt.append(dict(nxt[q]))
                    link.append(link[q])
                    ln.append(ln[p] + 1)
                    link[q] = cl
                    link[v] = cl
                    while p != -1 and nxt[p].get(ch) == q:
                        nxt[p][ch] = cl
                        p = link[p]
            last = v
            L = i - j
            if L < 0:
                L = 0
            while cur and L <= ln[link[cur]]:
                cur = link[cur]
            if j > i:
                cur = 0
                break
        dp[i + 1] = dp[i] + A
        if j <= i and dp[j] + B < dp[i + 1]:
            dp[i + 1] = dp[j] + B
    return dp[n]
def main():
    data = sys.stdin.read().split()
    out = []
    for t in range(int(data[0])):
        n, a, b, s = data[1 + 4 * t:5 + 4 * t]
        out.append(str(solve(len(s), int(a), int(b), s)))
    emit('\n'.join(out))
main()
