# HackerRank: Matching Book Names and Descriptions
# https://www.hackerrank.com/challenges/matching-book-names-and-descriptions/problem

import sys, re, math
from collections import Counter
SINGLE = 0.5
STOP = set("the a an of and in to is was for on as by with at from that it his her he she its be are were which or this had has have not but also their they who one been after first into when other during would new".split())
def toks(s, stem):
    r = []
    for w in re.findall(r"[^\W_]+", s.lower()):
        if w in STOP or (len(w) == 1 and not w.isdigit()):
            continue
        if stem and len(w) > 3:
            if w.endswith('ies'): w = w[:-3] + 'y'
            elif w.endswith('s') and not w.endswith('ss'): w = w[:-1]
            if len(w) > 6 and w.endswith('ing'): w = w[:-3]
            elif len(w) > 5 and w.endswith('ed'): w = w[:-2]
        r.append(w)
    return r
def vectors(docs, bigrams):
    T = []
    for d in docs:
        t = toks(d, True)
        c = Counter(t)
        if bigrams:
            c.update(a + ' ' + b for a, b in zip(t, t[1:]))
        T.append(c)
    df = Counter()
    for c in T:
        df.update(c.keys())
    n = len(docs)
    V = []
    for c in T:
        v = {}
        for w, k in c.items():
            if df[w] > 1:
                v[w] = (1 + math.log(k)) * math.log((n + 1.0) / df[w])
            else:
                v[w] = (1 + math.log(k)) * math.log(n + 1.0) * SINGLE
        nr = math.sqrt(sum(x * x for x in v.values())) or 1.0
        V.append({w: x / nr for w, x in v.items()})
    return V
def assign(A, B):
    """one-to-one matching of rows in A to rows in B, greedy + swap improvement"""
    n = len(A)
    inv = {}
    for j, v in enumerate(B):
        for w, x in v.items():
            inv.setdefault(w, []).append((j, x))
    S = []
    for v in A:
        s = [0.0] * n
        for w, x in v.items():
            for j, y in inv.get(w, ()):
                s[j] += x * y
        S.append(s)
    pairs = sorted(((S[i][j], i, j) for i in range(n) for j in range(n) if S[i][j] > 0), key=lambda t: (-t[0], t[1], t[2]))
    ma = [-1] * n
    used = [False] * n
    for s, i, j in pairs:
        if ma[i] < 0 and not used[j]:
            ma[i] = j
            used[j] = True
    free = [j for j in range(n) if not used[j]]
    for i in range(n):
        if ma[i] < 0:
            ma[i] = free.pop()
    for _ in range(4):
        ch = False
        for i in range(n):
            Si = S[i]; 
            for k in range(i + 1, n):
                a, b = ma[i], ma[k]
                if Si[b] + S[k][a] > Si[a] + S[k][b] + 1e-9:
                    ma[i], ma[k] = b, a
                    ch = True
        if not ch:
            break
    return ma
lines = [l.strip() for l in sys.stdin.read().split('\n')]
n = int(lines[0])
sep = next(i for i, l in enumerate(lines) if i and re.match(r'^\*{3,}$', l))
A = [l for l in lines[1:sep] if l]
B = [l for l in lines[sep + 1:] if l]
A = (A + [''] * n)[:n]
B = (B + [''] * n)[:n]
def clean(s):
    s = re.sub(r'\((paperback|hardcover|hardback|with cd|english|board book|box set)[^)]*\)', ' ', s, flags=re.I)
    return re.sub(r'\b\d+(st|nd|rd|th)?\s+edition\b', ' ', s, flags=re.I)
V = vectors([clean(a) for a in A] + B, True)
for j in assign(V[n:], V[:n]):
    print(j + 1)
