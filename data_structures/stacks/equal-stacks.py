# HackerRank: Equal Stacks
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
pos = 3
common = None
for k in data[:3]:
    s = 0
    heights = {0}
    for x in reversed(data[pos:pos + k]):
        s += x
        heights.add(s)
    pos += k
    common = heights if common is None else common & heights
print(max(common), file=F)
F.flush()
