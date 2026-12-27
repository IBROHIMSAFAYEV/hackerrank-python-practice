# HackerRank: Predict the Missing Grade
# https://www.hackerrank.com/challenges/predict-missing-grade/problem

import sys, json
# smoothed histogram of maths grades per (subjects, grades); pick the g with most mass in g-1..g+1
def key(o):
    it = sorted((k, int(v)) for k, v in o.items() if k not in ("SerialNumber", "serial", "Mathematics"))
    return tuple(k for k, _ in it), tuple(v for _, v in it)
H = {}
with open("training.json", encoding="utf-8") as fh:
    fh.readline()
    for l in fh:
        l = l.strip()
        if l:
            o = json.loads(l)
            s, g = key(o)
            H.setdefault(s, {}).setdefault(g, [0] * 10)[int(o["Mathematics"])] += 1
def near(g):
    r = [((), 1.0)]
    for v in g:
        r = [(a + (v + e,), w * (1.0 if e == 0 else 0.15)) for a, w in r for e in (-1, 0, 1)]
    return r
memo = {}
def pred(s, g):
    T = H.get(s, {})
    h = [0.0] * 10
    for q, w in near(g):
        t = T.get(q)
        if t:
            for i in range(1, 9):
                h[i] += w * t[i]
    if sum(h) == 0:
        return max(2, min(7, int(round(sum(g) / len(g)))))
    return max(range(2, 8), key=lambda i: h[i - 1] + h[i] + h[i + 1])
out = []
L = sys.stdin.read().split("\n")
for l in L[1:]:
    if l.strip():
        k = key(json.loads(l))
        if k not in memo:
            memo[k] = pred(*k)
        out.append(memo[k])
print("\n".join(map(str, out)))
