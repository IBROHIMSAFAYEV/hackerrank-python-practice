# HackerRank: Stack Exchange Question Classifier
# https://www.hackerrank.com/challenges/stack-exchange-question-classifier/problem

import sys, math, random, re, json

# averaged multiclass passive-aggressive linear classifier on normalised tf-idf vectors
def train_predict(docs, labels, tests, epochs):
    df = {}
    for t in docs:
        for w in set(t):
            df[w] = df.get(w, 0) + 1
    ids = {}
    idf = []
    for w, c in df.items():
        if c > 1:
            ids[w] = len(idf)
            idf.append(math.log(1.0 + len(docs) / c))
    def vec(t):
        cnt = {}
        for w in t:
            i = ids.get(w)
            if i is not None:
                cnt[i] = cnt.get(i, 0) + 1
        v = [(i, (1.0 + math.log(c)) * idf[i]) for i, c in cnt.items()]
        n = math.sqrt(sum(x * x for _, x in v)) or 1.0
        return [(i, x / n) for i, x in v]
    cl = sorted(set(labels))
    K = len(cl)
    W = [[0.0] * len(idf) for _ in cl]
    U = [[0.0] * len(idf) for _ in cl]
    data = [(vec(t), cl.index(y)) for t, y in zip(docs, labels)]
    rnd = random.Random(7)
    step = 1
    for _ in range(epochs):
        rnd.shuffle(data)
        for v, y in data:
            step += 1
            sc = [sum([w[i] * x for i, x in v]) for w in W]
            r = -1
            for c in range(K):
                if c != y and (r < 0 or sc[c] > sc[r]):
                    r = c
            loss = 1.0 - sc[y] + sc[r]
            if loss > 0:
                tau = min(0.3, loss / 2.0)
                wy, wr, uy, ur = W[y], W[r], U[y], U[r]
                for i, x in v:
                    a = tau * x
                    wy[i] += a
                    wr[i] -= a
                    uy[i] += step * a
                    ur[i] -= step * a
    for c in range(K):
        w, u = W[c], U[c]
        for i in range(len(w)):
            w[i] -= u[i] / step
    res = []
    for t in tests:
        v = vec(t)
        sc = [sum([w[i] * x for i, x in v]) for w in W]
        res.append((cl, sc))
    return res

rx = re.compile(r"[a-z][a-z0-9+#\-']*|\\[a-z]+|\$")
def toks(o):
    q = rx.findall(o.get("question", "").lower())
    e = rx.findall(o.get("excerpt", "").lower())
    return q + e + ["q:" + w for w in q] + [a + "_" + b for a, b in zip(q, q[1:])]

docs, labels = [], []
with open("training.json", encoding="utf-8", errors="replace") as fh:
    fh.readline()
    for l in fh:
        l = l.strip()
        if l:
            o = json.loads(l)
            docs.append(toks(o))
            labels.append(o["topic"])
L = [l for l in sys.stdin.buffer.read().decode("utf-8", "replace").split("\n")[1:] if l.strip()]
tests = [toks(json.loads(l)) for l in L]
print("\n".join(cl[sc.index(max(sc))] for cl, sc in train_predict(docs, labels, tests, 4)))
