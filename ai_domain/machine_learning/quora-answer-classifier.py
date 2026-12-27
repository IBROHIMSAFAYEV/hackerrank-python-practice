# HackerRank: Quora Answer Classifier
# https://www.hackerrank.com/challenges/quora-answer-classifier/problem
import os, sys
os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier

# soft vote of gradient boosting and a random forest
L = sys.stdin.read().split('\n')
n, m = map(int, L[0].split()[:2])
q = int(L[n + 1])

def feats(tokens):
    return [float(t.split(':')[1]) for t in tokens]

train = [l.split() for l in L[1:n + 1]]
test = [l.split() for l in L[n + 2:n + 2 + q]]
X = np.array([feats(t[2:]) for t in train])
y = np.array([1 if int(t[1]) > 0 else 0 for t in train])
Q = np.array([feats(t[1:]) for t in test])

def extend(X):
    return np.column_stack([X, X[:, 3] - X[:, 4], np.log1p(X[:, 0]), X[:, 20] - X[:, 4]])

p = np.zeros(len(Q))
for seed in range(2):
    g = HistGradientBoostingClassifier(max_iter=90, max_depth=4, learning_rate=0.07, min_samples_leaf=20, l2_regularization=5, max_features=0.3, random_state=seed)
    p += g.fit(extend(X), y).predict_proba(extend(Q))[:, 1] / 2
f = RandomForestClassifier(40, min_samples_leaf=3, max_samples=min(4000, n), random_state=0)
p += f.fit(X, y).predict_proba(Q)[:, 1]
print('\n'.join(t[0] + (' +1' if s > 1 else ' -1') for t, s in zip(test, p)))
