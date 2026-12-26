# HackerRank: Two Two

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    data = sys.stdin.read().split()
    T = int(data[0])
    go = [0] * 10
    cnt = [0]
    for x in range(801):
        v = 0
        for ch in str(1 << x):
            k = v * 10 + ord(ch) - 48
            if not go[k]:
                go[k] = len(cnt)
                cnt.append(0)
                go.extend([0] * 10)
            v = go[k]
        cnt[v] += 1
    fail = [0] * len(cnt)
    q = [0]
    for v in q:
        f = fail[v]
        cnt[v] += cnt[f] if v else 0
        for c in range(10):
            w = go[v * 10 + c]
            if w:
                fail[w] = go[f * 10 + c] if v else 0
                q.append(w)
            elif v:
                go[v * 10 + c] = go[f * 10 + c]
    out = []
    for t in range(1, T + 1):
        v = 0
        ans = 0
        for ch in data[t]:
            v = go[v * 10 + ord(ch) - 48]
            ans += cnt[v]
        out.append(str(ans))
    emit('\n'.join(out))
main()
