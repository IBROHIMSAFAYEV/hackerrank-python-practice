# HackerRank: To be What?
# https://www.hackerrank.com/challenges/to-be-what/problem

import io, re, sys, math
from collections import Counter, defaultdict
F = ['am', 'are', 'were', 'was', 'is', 'been', 'being', 'be']
MODAL = set("will would can could shall should may might must to can't cannot won't wouldn't couldn't shouldn't don't didn't doesn't let".split())
ADV = set("not also never always often now still only soon probably already then even just ever once generally usually long recently since".split())
PREP = set("of in from for with on at by about between among under over through near during as like against into".split())
PL = set("they we you these those many most some few several both people men women children all others police".split())
SG = set("he she it this that each every one everything nothing who what".split())
PASTV = set("had did went came began became took made said told found held led left built won wrote gave sent thought knew lost ran saw grew brought met kept fell drove spoke felt stood sold turned knocked".split())
IRR = set("built made known seen taken given held born sold sent won found told written led left done kept lost put set brought drawn driven shot called thought worn exposed".split())
try:
    corp = io.open('corpus.txt', encoding='utf-8', errors='ignore').read().lower()
except Exception:
    corp = ''
def tk(s):
    return re.findall(r"----|[a-z]+(?:['-][a-z]+)*|\d[\d,.:]*|[.;:!?,()\"]", s)
P1, N1, P2 = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter)
T = tk(corp)
FS = set(F)
tot = Counter()
for i in range(2, len(T) - 1):
    if T[i] in FS:
        f = T[i]
        tot[f] += 1
        P1[T[i - 1]][f] += 1
        N1[T[i + 1]][f] += 1
        P2[T[i - 2], T[i - 1]][f] += 1
del T
def ratio(c, f, k):
    p = (tot[f] + 1.0) / (sum(tot.values()) + 8.0)
    return (c[f] + k * p) / (sum(c.values()) + k) / p
def tense(seg):
    a = b = 0
    for w in seg:
        if w in ('said', 'told'): a += 0.5
        elif w in ('was', 'were') or w in PASTV or (w.endswith('ed') and len(w) > 4): a += 1
        elif w in ('is', 'are', 'has', 'have', 'will', 'am', 'does', 'do', 'can', 'may', "don't", 'today', 'now', 'currently'): b += 1
        elif re.match(r'^1\d\d\d$|^bc$|^ago$', w): a += 1.5
    return a, b
def plural(w):
    return w in PL or (w.endswith('s') and not w.endswith(('ss', 'us', 'is', "'s")) and len(w) > 3)
raw = sys.stdin.read()
n = int(raw.split('\n', 1)[0])
t = tk(raw.split('\n', 1)[1].replace('\u2019', "'").lower())
pa, pb = tense(t)
ans = []
for i, w in enumerate(t):
    if w != '----':
        continue
    p = t[i - 1] if i else '.'
    j = i - 1
    while j > 0 and t[j] in ADV:
        j -= 1
    h = t[j] if j >= 0 else '.'
    nx = t[i + 1] if i + 1 < len(t) else '.'
    if h in MODAL:
        ans.append('be'); continue
    if h in ('has', 'have', 'had', "hasn't", "haven't", "hadn't", 'having') or h.endswith("'ve"):
        ans.append('been'); continue
    if h in ('is', 'are', 'was', 'were', 'am') or h in PREP:
        ans.append('being'); continue
    s0 = i
    while s0 > 0 and t[s0 - 1] not in '.;!?:':
        s0 -= 1
    s1 = i
    while s1 < len(t) and t[s1] not in '.;!?:':
        s1 += 1
    sent = t[s0:s1]
    a, b = tense(sent)
    past = 2.0 * (a - b) + 2.0 * (pa - pb) / max(1.0, pa + pb)
    if ans and p in ('and', 'but', 'or', ',') and ans[-1] in ('was', 'were', 'is', 'are') and '----' in t[s0:i]:
        ans.append(ans[-1]); continue
    if h == 'i':
        ans.append('was' if past > 3 and "don't" not in sent else 'am'); continue
    seg = t[s0:i]
    cut = 0
    for q in range(len(seg) - 1):
        if seg[q] in ('if', 'when', 'while', 'because', 'although', 'though', 'since', 'where', 'said', 'whether', 'but', 'what', 'how'):
            cut = q + 1
        elif seg[q] in ('that', 'which', 'who') and len(seg) - q < 9:
            cut = q + 1
        elif seg[q] == 'and' and seg[q + 1] in ('the', 'it', 'he', 'she', 'they', 'his', 'their', 'this') and any(x in ('is', 'was', 'are', 'were', '----') or x in PASTV or x.endswith('ed') for x in seg[:q]):
            cut = q + 1
    z = [x for x in seg[cut:] if x not in ADV]
    # auxiliary with the subject in between: "will the match ----"
    if h in ('that', 'which', 'who'):
        q = j - 1
        while q > 0 and t[q] == ',':
            q -= 1
        pl = plural(t[q])
    elif h == 'there': pl = plural(nx)
    elif h in SG: pl = False
    elif h in PL: pl = True
    else:
        if z and z[0] in PREP and ',' in z:
            z = z[z.index(',') + 1:]
        while z and z[-1] == ',':
            z.pop()
        q = next((q for q in range(1, len(z)) if z[q] in PREP or z[q] in (',', '(', 'such', 'that', 'which')), None)
        head = z[q - 1] if q else (z[-1] if z else h)
        pl = plural(head) or any(x in PL for x in z[:2])
        if 'and' in z and (q is None or z.index('and') < q): pl = True
    sc = {}
    for f in F[1:]:
        s = 0.0
        if f in ('been', 'being', 'be'): s -= 4
        else:
            s += 3 if (f in ('are', 'were')) == bool(pl) else 0
            s += max(-3, min(3, past)) * (0.7 if f in ('was', 'were') else -0.7)
        if corp:
            s += 0.5 * math.log(ratio(N1[nx], f, 8)) + 0.4 * math.log(ratio(P1[p], f, 8)) + 0.3 * math.log(ratio(P2[t[i - 2] if i > 1 else '.', p], f, 4))
        sc[f] = s
    ans.append(max(F[1:], key=lambda f: sc[f]))
print('\n'.join(ans[:n]))
