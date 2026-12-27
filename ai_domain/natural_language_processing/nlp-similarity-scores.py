# HackerRank: NLP: Similarity Scores
# https://www.hackerrank.com/challenges/nlp-similarity-scores/problem

import re, math
docs = ["I'd like an apple.", "An apple a day keeps the doctor away.",
        "Never compare an apple to an orange.", "I prefer scikit-learn to orange."]
T = [re.findall(r'\b\w\w+\b', d.lower()) for d in docs]
def idf(w):
    return math.log(5.0 / (1 + sum(w in t for t in T))) + 1
V = []
for t in T:
    v = {w: t.count(w) * idf(w) for w in t}
    n = math.sqrt(sum(x * x for x in v.values()))
    V.append({w: x / n for w, x in v.items()})
s = [sum(V[0].get(w, 0) * x for w, x in v.items()) for v in V]
print(max(range(1, 4), key=lambda i: s[i]) + 1)
