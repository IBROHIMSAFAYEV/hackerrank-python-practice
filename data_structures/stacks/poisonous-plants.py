# HackerRank: Poisonous Plants
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
plants = list(map(int, sys.stdin.read().split()))[1:]
st = []
best = 0
for x in plants:
    d = 0
    while st and st[-1][0] >= x:
        d = max(d, st.pop()[1])
    d = d + 1 if st else 0
    best = max(best, d)
    st.append((x, d))
print(best, file=F)
F.flush()
