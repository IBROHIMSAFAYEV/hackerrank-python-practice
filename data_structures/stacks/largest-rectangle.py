# HackerRank: Largest Rectangle
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
h = list(map(int, sys.stdin.read().split()))[1:]
st = []
best = 0
for i, x in enumerate(h + [0]):
    start = i
    while st and st[-1][1] >= x:
        start, y = st.pop()
        best = max(best, y * (i - start))
    st.append((start, x))
print(best, file=F)
F.flush()
