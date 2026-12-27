# HackerRank: Expand the Acronyms
# https://www.hackerrank.com/challenges/expand-the-acronyms/problem

import re, sys
lines = [l.strip() for l in sys.stdin.read().split('\n') if l.strip()]
n = int(lines[0])
S = lines[1:n + 1]
Q = lines[n + 1:]
STOP = set("of the and for in at on to a an de & la du".split())
def match(ws, ac):
    """min cost to spell ac from all words ws; None if impossible"""
    INF = 1e9
    memo = {}
    def go(i, k):
        if i == len(ws):
            return 0 if k == len(ac) else INF
        if (i, k) in memo:
            return memo[i, k]
        w = ws[i]
        wl = w.lower()
        best = INF
        if i and i < len(ws) - 1:
            best = go(i + 1, k) + (0.1 if wl in STOP else 3)
        if k < len(ac) and wl and wl[0] == ac[k]:
            base = 0 if w[0].isupper() else (0.5 if wl in STOP else 1.5)
            best = min(best, base + go(i + 1, k + 1))
            p = 0
            for t in range(k + 1, min(len(ac), k + 5)):
                p = wl.find(ac[t], p + 1)
                if p < 0:
                    break
                best = min(best, base + 1.2 * (t - k) + go(i + 1, t + 1))
        memo[i, k] = best
        return best
    return go(0, 0)
for q in Q:
    ac = re.sub(r'[^a-z]', '', q.lower())
    best = (1e8, None)
    for s in S:
        has = re.search(r'(?<![A-Za-z])' + re.escape(q) + r'(?![A-Za-z])', s)
        toks = [(m.group(), m.start(), m.end()) for m in re.finditer(r"&|[^\W\d_]+(?:['\u2019.][^\W\d_]+)*", s)]
        for i in range(len(toks)):
            if toks[i][0].lower() in STOP or toks[i][0].lower()[0] != ac[0]:
                continue
            for j in range(i + 1, min(len(toks), i + len(ac) + 6)):
                if toks[j][0].lower() in STOP:
                    continue
                if re.search(r'[.;:()]\s', s[toks[i][1]:toks[j][2]] + 'x'):
                    break
                c = match([re.sub(r"['\u2019.]", '', t[0]) for t in toks[i:j + 1]], ac)
                if c >= 1e8:
                    continue
                if not has: c += 4
                if re.match(r'\W{1,3}' + re.escape(q), s[toks[j][2]:]): c -= 2
                c += toks[i][1] * 1e-5
                if c < best[0]:
                    best = (c, s[toks[i][1]:toks[j][2]])
    if best[1] is None:
        for s in S:
            if q in s:
                m = re.search(r"([^()]*)\(\W*" + re.escape(q), s) or re.search(r'(.*)', s)
                r = re.findall(r"[A-Z][\w'&-]*(?:\s+(?:(?:of|the|and|for|in|&)\s+)*[A-Z][\w'&-]*)*", m.group(1))
                best = (0, re.sub(r'^The ', '', r[-1] if m.re.pattern.startswith('([^') and r else (r[0] if r else q)))
                break
    print(best[1] or q)
