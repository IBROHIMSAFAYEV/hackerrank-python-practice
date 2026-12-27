# HackerRank: Basic Spell Checker
# https://www.hackerrank.com/challenges/basic-spell-checker/problem

import re, io, sys
from collections import Counter
txt = io.open('corpus.txt', encoding='utf-8', errors='ignore').read().split('END-OF-CORPUS')[0].lower()
D = Counter(re.findall(r"[a-z]+(?:['-][a-z]+)*", txt))
L = 'abcdefghijklmnopqrstuvwxyz'
def fix(w):
    if w in D:
        return w
    sp = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    c = set(a + b[1:] for a, b in sp if b)
    c |= set(a + b[1] + b[0] + b[2:] for a, b in sp if len(b) > 1)
    c |= set(a + x + b[1:] for a, b in sp if b for x in L)
    c |= set(a + x + b for a, b in sp for x in L)
    c = [x for x in c if x in D]
    return min(c, key=lambda x: (-D[x], x)) if c else w
q = [l.strip() for l in sys.stdin.read().split('\n')]
for w in q[1:int(q[0]) + 1]:
    print(fix(w.lower()))
