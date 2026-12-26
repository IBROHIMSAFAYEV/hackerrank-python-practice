# HackerRank: Jim and the Skyscrapers

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
d = list(map(int, sys.stdin.buffer.read().split()))
st = []
total = 0
for h in d[1:d[0]+1]:
    while st and st[-1][0] < h:
        st.pop()
    if st and st[-1][0] == h:
        total += st[-1][1]
        st[-1][1] += 1
    else:
        st.append([h, 1])
OUT(2 * total)
