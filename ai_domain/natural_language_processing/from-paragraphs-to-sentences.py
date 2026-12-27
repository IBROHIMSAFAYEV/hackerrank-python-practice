# HackerRank: From Paragraphs to Sentences
# https://www.hackerrank.com/challenges/from-paragraphs-to-sentences/problem

import re, sys
text = ' '.join(sys.stdin.read().split())
ABBR = set("mr mrs ms dr prof sr jr st gen col capt lt sgt rev hon gov sen rep pres vs etc no vol fig al inc ltd co corp messrs mme mlle jan feb mar apr jun jul aug sep sept oct nov dec e.g i.e a.m p.m".split())
out = []
start = 0
for m in re.finditer(r'[.!?]+["\'\u201d\u2019)\]]*', text):
    e = m.end()
    if e <= start or e >= len(text):
        continue
    rest = text[e:]
    nxt = rest.lstrip()
    if not re.match(r'["\'\u201c\u2018(\[]*[A-Z0-9]', nxt):
        continue
    glued = not rest.startswith(' ')
    tok = m.group()
    if glued and nxt[0].isdigit():
        continue
    if tok == '.':
        w = re.search(r'([A-Za-z.]*)$', text[start:m.start()]).group(1)
        wl = w.lower().strip('.')
        if wl in ABBR and not glued:
            continue
        if len(w.split('.')[-1]) == 1 and w.split('.')[-1] != 'I' and w.split('.')[-1].isupper():
            continue
        if w == 'I' and not glued and re.match(r'[A-Z][a-z]+', nxt) and len(text[start:m.start()].split()) <= 1:
            continue
    out.append(text[start:e].strip())
    start = e
out.append(text[start:].strip())
print('\n'.join(x for x in out if x))
