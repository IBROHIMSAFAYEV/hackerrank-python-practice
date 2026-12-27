# HackerRank: Punctuation Corrector: Its vs It is
# https://www.hackerrank.com/challenges/punctuation-corrector-its/problem

import io, re, math
from collections import Counter
try:
    corp = io.open('corpus.txt', encoding='utf-8', errors='ignore').read().lower().replace('\u2019', "'")
except Exception:
    corp = ''
IS, POS = Counter(), Counter()
ISW = ("is", "was", "it's", "he's", "she's", "that's")
for a, b in re.findall(r"\b(is|was|it's|he's|she's|that's|its|his|their|my|our|your)\s+(?=([a-z']+))", corp):
    if a in ISW:
        IS[b] += 3 if a == "it's" else 1
    else:
        POS[b] += 3 if a == "its" else 1
ni, np_ = sum(IS.values()) + 1.0, sum(POS.values()) + 1.0
CON = set('''a an the not been too very so also just really only no about like all always never still already almost quite rather pretty
time going getting becoming being lying starting coming raining snowing sharing doing making taking trying looking working using
nice easy hard difficult possible impossible likely unlikely clear true important necessary better best worth because what how why where when if that this
one something nothing everything someone up in on at to for from as become got had made largely mostly probably perhaps maybe my your his her their our
me you he she they we good great bad cold hot warm late early over here there now usually often sometimes extremely simply certainly
said known called considered believed expected estimated required funny sad amazing fun okay ok fine fair unclear obvious more less another
dark cool wrong right crazy interesting unfortunate evident essential hardly'''.split())
OWN = set('''own way name shape size color colour head tail mouth eyes legs body appeal decision emphasis momentum location former origin origins users members
day end cave bin prey neighbors neighbours meaning stomach contents forearms pants kind first second last current new original main
population economy history people capital government customers employees products value power ability role place use nature'''.split())
FUNC = set("to that for if when because how what the a an in on and or but of at from with who why as than , . ! ? you i we he she they".split())
AFTERP = set('of with from by in on at to for into through under over around near against its lost has have had reached chases uses stop guess within during upon about between toward towards'.split())
START = set("when because if think thinks know says said say but that what where typically now so hope believe whether since why while sure although though until , how mean".split())
AMB = set('best one more right good great time cold fun first last likely important hot dark early late'.split())
def score(prev, w, w2):
    if not w or w in '.,;!?':
        return -5 if prev else 0
    s = math.log((IS[w] + 0.5) / ni) - math.log((POS[w] + 0.5) / np_)
    if IS[w] + POS[w] < 3:
        s = 1.5 if w.endswith('ing') else 1.2 if w.endswith('ly') else 0.3 if w.endswith('ed') else -1.0
    s = max(-3.5, min(3.5, s))
    if w in CON: s += 2.5
    if w in OWN: s -= 2.5
    if w.endswith('ing') and w2 in FUNC: s += 0.7
    if w in AMB:
        s += 1.5 if w2 in FUNC or w2 in CON or not w2 else -2.0
    if prev in AFTERP: s -= 2.5
    if not prev or prev in START: s += 1.5
    return s
L = io.open(0, encoding='utf-8', errors='ignore').read().split('\n')
for l in L[1:int(L[0]) + 1]:
    parts = l.split('???')
    out = parts[0]
    for i in range(1, len(parts)):
        pv = re.findall(r"[a-z']+|[,.;:!?]", out.lower())
        nx = re.findall(r"[a-z'-]+|\d+|[,.;:!?]", parts[i].lower()) + ['', '']
        prev = pv[-1] if pv else ''
        if prev in '.;:!?': prev = ''
        r = "it's" if score(prev, nx[0], nx[1]) > 0 else 'its'
        if not out.strip() or out.rstrip()[-1:] in '.!?':
            r = r.capitalize()
        out += r + parts[i]
    print(out)
