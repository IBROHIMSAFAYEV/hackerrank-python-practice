# HackerRank: Dota 2 Game Prediction
# https://www.hackerrank.com/challenges/dota2prediction/problem
import sys
import numpy as np
from sklearn.linear_model import LogisticRegression

# 1) a match whose exact line-ups are in the training records keeps its recorded winner
# 2) any other match: logistic regression on hero presence (+1 team 1, -1 team 2)
rows = [[x.strip() for x in l.strip().split(',')] for l in open('trainingdata.txt') if l.count(',') == 10]
seen = {}
for r in rows:
    seen[(frozenset(r[:5]), frozenset(r[5:10]))] = r[10]
heroes = sorted({h for r in rows for h in r[:10]})
ix = {h: i for i, h in enumerate(heroes)}

def encode(rs):
    X = np.zeros((len(rs), len(heroes)))
    for i, r in enumerate(rs):
        for j, h in enumerate(r[:10]):
            if h in ix:
                X[i, ix[h]] += 1 if j < 5 else -1
    return X

model = LogisticRegression(C=0.05, max_iter=300)
model.fit(encode(rows), [r[10] for r in rows])
L = sys.stdin.read().split('\n')
k = int(L[0])
q = [[x.strip() for x in l.split(',')] for l in L[1:k + 1]]
for r, p in zip(q, model.predict(encode(q))):
    print(seen.get((frozenset(r[:5]), frozenset(r[5:10])), p))
