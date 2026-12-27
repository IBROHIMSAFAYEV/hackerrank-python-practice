# HackerRank: T9 Predictions
# https://www.hackerrank.com/challenges/t9-predictions/problem

import re, io, sys
from collections import Counter
R = r"[a-zA-Z](?:[a-zA-Z'-]*[a-zA-Z])?"
d = io.open('t9Dictionary', encoding='utf-8', errors='ignore').read().split()[1:]
D = Counter(set(w.lower() for w in d))
txt = io.open('t9TextCorpus', encoding='utf-8', errors='ignore').read().split('END-OF-CORPUS')[0]
for w in re.findall(R, txt):
    w = w.lower()
    if w in D:
        D[w] += 1
K = {}
for k, s in zip('23456789', 'abc def ghi jkl mno pqrs tuv wxyz'.split()):
    for ch in s:
        K[ch] = k
E_ = [(''.join(K.get(ch, '*') for ch in w), w) for w in D]
q = sys.stdin.read().split()
for s in q[1:int(q[0]) + 1]:
    c = sorted((w for k, w in E_ if k.startswith(s)), key=lambda w: (-D[w], w))[:5]
    print(';'.join(c) if c else 'No Suggestions')
