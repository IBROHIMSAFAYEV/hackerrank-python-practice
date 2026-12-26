# HackerRank: AND xor OR
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
a = list(map(int, sys.stdin.read().split()))[1:]
# The bitwise expression simplifies to x ^ y
st = []
best = 0
for x in a:
    while st:
        best = max(best, st[-1] ^ x)
        if st[-1] > x:
            st.pop()
        else:
            break
    st.append(x)
print(best, file=F)
F.flush()
