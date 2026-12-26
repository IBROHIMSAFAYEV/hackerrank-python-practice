# HackerRank: Re.start() & Re.end()

import re
s = input()
k = input()
pattern = re.compile(k)
r = pattern.search(s)
if not r:
    print((-1, -1))
else:
    pos = 0
    while r:
        print((r.start(), r.end() - 1))
        pos = r.start() + 1
        r = pattern.search(s, pos)
