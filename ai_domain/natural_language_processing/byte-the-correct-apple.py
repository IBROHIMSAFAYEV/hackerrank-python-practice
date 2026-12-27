# HackerRank: Byte The Correct Apple
# https://www.hackerrank.com/challenges/byte-the-correct-apple/problem

import sys, re, math, io
from collections import Counter
def rd(f):
    try:
        return io.open(f, encoding='utf-8', errors='ignore').read()
    except Exception:
        return ''
def tk(s):
    return re.findall(r"[a-z0-9]+", s.lower())
C = Counter(tk(rd('apple-computers.txt')))
F = Counter(tk(rd('apple-fruit.txt')))
COMP = set("""iphone iphones ipad ipads ipod mac macs macbook imac itunes ios osx jobs cook wozniak icahn ive company companies
stock stocks shares share market inc computer computers software hardware app apps store stores samsung google microsoft android nokia
smartphone smartphones tablet tablets phone phones device devices ceo event launch launched billion million cupertino patent patents
siri iwatch watch tv revenue profit quarter investors analysts analyst developers developer users user iwork icloud safari xcode retina
display laptop laptops desktop operating system processor chip chips product products unveil unveiled announced sales 5s 5c amazon
facebook twitter intel ibm mobile internet online web lawsuit court nasdaq aapl keynote designer tech technology macintosh wwdc""".split())
FRUIT = set("""fruit fruits tree trees orchard orchards cider pie pies juice sauce eat eating ate eaten fresh bake baked baking cinnamon sugar
butter recipe recipes varieties variety cultivar cultivars harvest harvested pick picking picked ripe crop crops grow growing grown
growers grower farm farms farmers garden gardens seeds seed peel peeled core cored slice slices sliced sweet tart crisp delicious
granny smith gala fuji honeycrisp mcintosh cortland braeburn vinegar flavor flavour taste tastes blossom blossoms bloom spring soil
prune pruning rootstock graft grafted pests pesticides scab moth vitamin fiber diet health healthy antioxidants doctor food cook cooking
oranges orange pears pear peaches bananas banana grapes cherries plums berries salad dessert cake oven teaspoon cup cups tablespoons
bushel bushels leaves branches chilling winter climate skin red green eve adam newton snow juicy nutrition calories pectin caramel""".split())
FRUIT.discard('cook')
nc = sum(C.values()) + 1.0
nf = sum(F.values()) + 1.0
V = len(set(C) | set(F)) + 1.0
STOP = set("the a an of and in to is was for on as by with at from that it his her he she its be are were which or this had has have not but also their they who one i you we if s t apple apples".split())
data = io.open(0, encoding='utf-8', errors='ignore').read().split('\n')
n = int(data[0])
for l in (data[1:] + [''] * n)[:n]:
    s = 0.0
    for w in set(tk(l)):
        if w in STOP:
            continue
        r = math.log((C[w] + 0.5) / (nc + V / 2)) - math.log((F[w] + 0.5) / (nf + V / 2))
        s += max(-2.0, min(2.0, r)) * 0.6
        if w in COMP: s += 2
        if w in FRUIT: s -= 2
    if re.search(r"\bapples\b", l, re.I): s -= 4
    if re.search(r"\bapple\b", l): s -= 3.5
    if re.search(r"\bApple's\b", l): s += 2.5
    if re.search(r"(?<=[a-z,] )Apple\b", l): s += 2
    if re.search(r"\b(an|the|an? \w+) apple\b", l): s -= 1
    print('computer-company' if s > 0 else 'fruit')
