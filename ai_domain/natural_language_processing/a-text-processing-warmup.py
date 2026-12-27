# HackerRank: A Text-Processing Warmup
# https://www.hackerrank.com/challenges/a-text-processing-warmup/problem

import re, sys
lines = sys.stdin.read().split('\n')
t = int(lines[0])
P = [l for l in lines[1:] if l.strip()][:t]
MON = r'(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?'
DAY = r'(?:3[01]|[12]\d|0?[1-9])(?:\s?(?:st|nd|rd|th))?'
YR = r"(?:\d{4}|'?\d{2})"
pats = [
    r'\b' + DAY + r'\s*(?:of\s+)?[-/,]?\s*' + MON + r'\s*[-/,]?\s*(?:of\s+)?' + YR + r'\b',
    r'\b' + MON + r'\s*[-/]?\s*(?:the\s+)?' + DAY + r'\s*[-/,]?\s*(?:of\s+)?' + YR + r'\b',
    r'\b\d{1,2}([-/.])\d{1,2}\1(?:\d{4}|\d{2})\b',
    r'\b\d{4}([-/.])\d{1,2}\1\d{1,2}\b',
]
def dates(s):
    n = 0
    for p in pats:
        s, k = re.subn(p, ' # ', s, flags=re.I)
        n += k
    return n
for p in P:
    w = re.findall(r'\b(a|an|the)\b', p, flags=re.I)
    w = [x.lower() for x in w]
    print(w.count('a'))
    print(w.count('an'))
    print(w.count('the'))
    print(dates(p))
