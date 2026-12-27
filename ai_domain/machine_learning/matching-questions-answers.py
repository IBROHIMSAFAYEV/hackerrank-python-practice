# HackerRank: Matching Questions with their Answers
# https://www.hackerrank.com/challenges/matching-questions-answers/problem

import sys, re, math
from itertools import permutations
L = [l.strip() for l in sys.stdin.buffer.read().decode("utf-8", "replace").split("\n")]
L = [l for l in L if l]
text, qs, ans = L[0], L[1:6], [a.strip() for a in L[6].split(";")]
STOP = set("the a an of to in is are was were be been do does did which what who whom whose when where why how many much and or for by with on at from as it its their they that this these those some has have had there into than".split())
def stem(w):
    for s in ("ingly", "edly", "ing", "ies", "ed", "es", "ly", "s", "e"):
        if w.endswith(s) and len(w) - len(s) >= 3:
            return w[:len(w) - len(s)]
    return w
def words(s):
    return [stem(w) for w in re.findall(r"\w+", s.lower().replace("'s", "")) if w not in STOP]
sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
df = {}
for s in sents:
    for w in set(words(s)):
        df[w] = df.get(w, 0) + 1
def idf(w):
    return math.log(1 + (len(sents) + 1.0) / df[w]) if w in df else 0.0
NUM = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|billion|half|dozen)\b", re.I)
def typ(q, a):
    l = q.lower()
    num = bool(NUM.search(a))
    s = 0.0
    if re.search(r"\bhow (many|much|long|old|far|tall|high|large|big|fast)\b", l):
        s += 3 if num else -2
    elif re.search(r"\bwhen\b|\b(what|which) (year|date|century|time|period)\b", l):
        s += 3 if re.search(r"\d{3,4}|century|\b\d+", a) else -2
    elif re.search(r"\bwho(m|se)?\b", l):
        s += 1.5 if re.search(r"[A-Z]", a) else -0.5
        if re.search(r"\d", a): s -= 1
    elif re.search(r"\bwhere\b", l):
        s += 1 if re.search(r"[A-Z]| in | on ", a) else 0
    elif re.match(r"why", l):
        s += 1 if len(a.split()) > 4 else -0.5
    elif re.match(r"\d[\d,. ]*$", a):
        s -= 1
    if re.search(r"\b(are|were)\b.*\b\w+s\b", l) and re.search(r",| and ", a):
        s += 0.7
    return s
def score(q, a):
    qw = set(words(q))
    best = 0.0
    low = text.lower()
    p = low.find(a.lower())
    first = True
    aw = set(words(a))
    while p >= 0:
        c = 0
        for i, s in enumerate(sents):
            e = c + len(s) + 1
            if c <= p < e:
                sw = set(words(s))
                v = sum(idf(w) for w in qw & sw)
                near = set(words(text[max(c, p - 60):p])) | set(words(text[p + len(a):min(e, p + len(a) + 60)]))
                v += 0.6 * sum(idf(w) for w in qw & near)
                if i:
                    v += 0.2 * sum(idf(w) for w in qw & set(words(sents[i - 1])))
                best = max(best, v)
                break
            c = e
        p = low.find(a.lower(), p + 1)
    # words of the question repeated inside the answer are only weak evidence
    best -= 0.4 * sum(idf(w) for w in qw & aw) if len(aw) <= 4 else 0
    return best + typ(q, a)
S = [[score(q, a) for a in ans] for q in qs]
b = max(permutations(range(len(ans)), len(qs)), key=lambda p: sum(S[i][j] for i, j in enumerate(p)))
sys.stdout.reconfigure(encoding="utf-8")
for j in b:
    print(ans[j])
