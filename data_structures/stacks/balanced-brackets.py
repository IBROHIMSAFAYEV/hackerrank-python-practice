# HackerRank: Balanced Brackets
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = sys.stdin.read().split()
res = []
pairs = {')': '(', ']': '[', '}': '{'}
for s in data[1:]:
    st = []
    ok = True
    for c in s:
        if c in pairs:
            if not st or st.pop() != pairs[c]:
                ok = False
                break
        else:
            st.append(c)
    res.append('YES' if ok and not st else 'NO')
print(*res, sep=chr(10), file=F)
F.flush()
