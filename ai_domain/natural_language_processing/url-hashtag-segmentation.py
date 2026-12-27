# HackerRank: URL and Hashtag Segmentation
# https://www.hackerrank.com/challenges/url-hashtag-segmentation/problem

import re, sys, io
W = set(io.open('words.txt', encoding='utf-8', errors='ignore').read().lower().split())
def seg(s):
    n = len(s)
    bad = set()
    def go(i):
        if i == n:
            return []
        if i in bad:
            return None
        for j in range(n, i, -1):
            t = s[i:j]
            if t in W or re.match(r'^\d+(\.\d+)?$', t):
                r = go(j)
                if r is not None:
                    return [t] + r
        bad.add(i)
        return None
    r = go(0)
    return ' '.join(r) if r else s
q = sys.stdin.read().split()
for s in q[1:int(q[0]) + 1]:
    s = s.lower()
    if s.startswith('#'):
        s = s[1:]
    else:
        s = re.sub(r'^(https?://)?(www\.)?', '', s).split('/')[0]
        s = re.sub(r'(\.[a-z]+)+$', '', s)
    print(seg(s))
