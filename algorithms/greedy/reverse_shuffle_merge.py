# HackerRank: Reverse Shuffle Merge

import os 
from collections import Counter 
s = input().strip()
need = {c: v // 2 for c, v in Counter(s).items()}
skip = dict(need)
st = []
for c in reversed(s):
    if need[c] == 0: skip[c] -= 1; continue;
    while st and st[-1] > c and skip[st[-1]] > 0: d = st.pop(); need[d] += 1; skip[d] -= 1
    st.append(c); need[c] -= 1
print(''.join(st), file=open(os.environ['OUTPUT_PATH'], 'w'))
