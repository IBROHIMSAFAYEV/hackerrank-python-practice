# HackerRank: Guess the Flipkart Query
# https://www.hackerrank.com/challenges/guess-the-flipkart-query/problem

import io, re, math
from collections import Counter
def toks(s):
    return re.findall(r'c\+\+|[a-z]+|\d+', s.lower().replace('cyber-shot', 'cybershot').replace('c ++', 'c++'))
cl, wc = Counter(), {}
try:
    for l in io.open('training.txt', encoding='utf-8', errors='ignore').read().split('\n')[1:]:
        if '\t' in l:
            a, b = l.rstrip().rsplit('\t', 1)
            cl[b] += 1
            wc.setdefault(b, Counter()).update(set(toks(a)))
except Exception:
    pass
R = [
 (r'calvin|\bck\b', 'calvin klein'), (r'chromebook', 'chromebook'), (r'\baxe\b', 'axe deo'), (r'\bnike\b', 'nike-deodrant'),
 (r'\btimex\b', 'timex watch'), (r'\btitan\b', 'titan watch'), (r'\btommy\b|hilfiger', 'tommy watch'),
 (r'camcorder|handycam|\bhdr-|\bhc-v|\bsdr-', 'camcorder'), (r'canon eos|\bd?slr\b', 'dslr canon'),
 (r'cyber-?\s?shot', 'sony cybershot'), (r'\bdell\b|laptop|inspiron|vostro', 'dell laptops'),
 (r'camera|point (?:&|and) shoot|coolpix|\blens\b|tripod|powershot', 'camera'),
 (r'data structure|algorithm', 'data structures algorithms'), (r'written', 'written english'),
 (r'spoken|speaking|speak ', 'spoken english'), (r'c\s?\+\+|\bc\b(?!\.)|programming|\bansi\b|pointers', 'c programming'),
]
S = [
 (r'chemi|organic|molecul|reaction|spectroscop|polymer|periodic', 'chemistry'),
 (r'physic|quantum|mechanics|thermodynam|electro|optics|relativity|universe|nuclear|gravit', 'physics'),
 (r'math|algebra|calculus|geometry|trigonometr|arithmetic|number|statistic|equations|vedic', 'mathematics'),
 (r'\bibps\b|\bbank\b|clerk|\bessay|writing|descriptive|\bexam\b', 'written english'),
 (r'grammar|english|conversation|pronunciation|fluent|vocabulary|communicat', 'spoken english'),
]
def guess(s):
    l = s.lower()
    for r, q in R:
        if re.search(r, l):
            return q
    hit = [(m.start(), q) for m, q in ((re.search(r, l), q) for r, q in S) if m]
    if hit:
        return min(hit)[1]
    t = set(toks(l)) - set('paperback the a of and for edition in to with'.split())
    best = ('best-seller books', 1.5)
    for q in wc:
        x = sum(math.log((wc[q][w] + 0.05) / (cl[q] + 1.0) / 0.03) for w in t if wc[q][w])
        if x > best[1] + 4:
            best = (q, x)
    return best[0]
L = io.open(0, encoding='utf-8', errors='ignore').read().split('\n')
for l in L[1:int(L[0]) + 1]:
    print(guess(l))
