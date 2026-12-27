# HackerRank: Language Detection
# https://www.hackerrank.com/challenges/language-detection/problem

import re, io
t = io.open(0, encoding='utf-8', errors='ignore').read().lower()
W = {
 'English': "the of and to in is was that for it with as his on be at by he this had not are but from or have an they which you were her she would there their been has when who will more if no out so said what up its about into than them can only other some could time these two may then do first any my now such like our over me even most made after also did many before must through years where much your way well should because each just those people how too little good world very still own see men work long here between both life being under never day same another know while last might us great old year off come since against go came right used take three".split(),
 'French': "le la les de des du et est un une en dans que qui pour pas sur au aux avec ce cette ces son sa ses il elle ils elles nous vous je ne se sont plus par mais ou comme tout \u00e9t\u00e9 fait \u00eatre avoir sans leur leurs lui \u00e9tait m\u00eame aussi bien o\u00f9 deux tr\u00e8s entre apr\u00e8s avait ont peut si on dont d l qu n s c j encore fut quand sous".split(),
 'German': "der die das und ist in den von zu mit sich des auf f\u00fcr nicht ein eine einen einem einer als auch es an werden aus er hat dass da\u00df sie nach wird bei um am sind noch wie \u00fcber so zum war haben nur oder aber vor zur bis mehr durch man sein wurde sei ich wir ihr ihre seine seiner kann wenn dem im unter gegen vom schon hatte waren diese dieser".split(),
 'Spanish': "el la los las de del que y en un una es por con no para se su al lo como m\u00e1s o pero sus le ha me si sin sobre este ya entre cuando todo esta ser son dos tambi\u00e9n fue hab\u00eda era muy a\u00f1os hasta desde est\u00e1 mi porque qu\u00e9 s\u00f3lo han yo hay vez puede todos as\u00ed nos ni parte tiene \u00e9l uno donde bien tiempo mismo ese ahora cada vida otro despu\u00e9s".split(),
}
ws = re.findall(r"[^\W\d_]+", t)
S = {l: set(v) for l, v in W.items()}
sc = {}
for l in S:
    x = 0.0
    for w in ws:
        if w in S[l]:
            x += 1.0 / sum(w in S[k] for k in S) ** 1.5
    sc[l] = x
G = {
 'English': r"(?:ing|ed|ly|tion|ness|ght|ick|ow|y|th)$|^(?:wh|th|kn|sh)|oo|ee",
 'French': r"(?:eux|eur|ique|ment|aient|ait|ais|tion|elle|esse|ez|oir)$|eau|oi|ou",
 'German': r"(?:ung|keit|heit|lich|isch|en|ern|chen|te|ten)$|sch|ei|ck|tz|^ge",
 'Spanish': r"(?:ado|ada|ando|iendo|dad|os|as|mente|ia|io|ar|er|ir)$|ue|ci[o\u00f3]n",
}
for l, g in G.items():
    sc[l] += 0.25 * sum(1 for w in ws if len(w) > 3 and re.search(g, w))
n = len(ws) * 0.02 + 1
for l, chars in (('French', '\u00ea\u00e8\u00e0\u00f9\u00e7\u0153\u00ee\u00fb\u00f4'), ('German', '\u00e4\u00f6\u00fc\u00df'), ('Spanish', '\u00f1\u00bf\u00a1\u00ed\u00f3\u00fa\u00e1')):
    sc[l] += min(2 * n, sum(t.count(c) for c in chars))
print(max(sc, key=lambda l: sc[l]))
